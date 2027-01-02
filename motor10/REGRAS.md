# MOTOR 10 — O LIVRO DE REGRAS

Este é o livro de regras do Motor 10. É um só, por assunto, sem história: o que mudou e quando fica no `MUDANCAS.md`.
Os números moram todos nas páginas `tabelas*.py`. Nenhuma regra vale antes de passar no banco de provas (`python3 provas.py` e `python3 provas_mundo.py`).

**Estado:** estão escritos e provados os capítulos 1 a 4 (a pessoa, os itens, a luta, o banco de provas), o capítulo 5 (o tempo, o corpo, o estado e o turno: a etapa 1 do mundo), os capítulos 6 a 9 (os bichos, o ofício, o mercado, a caça e a coleta: a etapa 2, "viver de um ofício") os capítulos 10 a 16 (a etapa da magia: os dons e os talentos, a magia na luta, a alquimia e o encanto, as maldições, a magia no mundo, as criaturas, os covis e a vila de teste com a magia) e os capítulos 17 a 20 (a etapa 4b: as masmorras, o ladino, os povos do personagem e os dragões). Todas as metas passam. Duas foram fechadas por decisão do jogador: a Lendária é difícil de propósito, e a meta dela é o dia da primeira tentativa (7.13); a loja paga 40% pelas peças, e com isso forjar para a loja deixou de ser mina (8.8, 8.13). Na etapa da magia, o mau-olhado tira 4 (o projeto dizia 2: 11.13), e dois chefes foram acertados por isso (15.8). Na etapa 4b, quem vê no escuro tira a metade do escuro no golpe, e no tiro o escuro pesa inteiro (o arqueiro que vê no escuro passava do Grande Dom de noite: 19.3). O plano do resto está no `PROJETO.md`. A vila de teste está no `GUIA_VILA.md`. O capítulo 50, A VARIEDADE, é o índice da etapa das 16 áreas.

**A equipe do Dia 310** escreveu os capítulos 40 a 49 e as partes 3.18 a 3.20, 29.12, 29.13 e 33.17: a magia nova, o céu, os gestos da arma, a bancada, a porta, o nome na lâmina, o duelo, a sombra, os acertos e o que jogar mostrou.

**Precedência:** este livro manda. Regra antiga do save do Ferir não vale aqui.

**O dado:** todo teste é **2d20 + o que a pessoa soma**, contra um número. Cada 20 rola de novo e soma. O script rola; ninguém rola de cabeça.

---

## 1. A pessoa

1.1 **Atributos.** Doze, em quatro grupos: **CORPO** (Força, Agilidade, Vigor) · **MENTE** (Inteligência, Sabedoria, Percepção) · **PRESENÇA** (Carisma, Astúcia, Empatia) · **ESPÍRITO** (Vontade, Sorte, Afinidade). Fora da luta e da obra, o atributo põe no teste o bônus 5 + (atributo − 50) ÷ 5 e os dados (1d6 a cada 10 acima de 40; o 5 do meio, 1d3): 37.1. Na luta, vale o atributo ÷ 10; a obra tem a conta dela (7.3). Os seis de antes (Força, Agilidade, Vigor, Vontade, Percepção, Afinidade) fazem o que sempre fizeram; os seis novos não entram na luta, no PV, no fôlego, na iniciativa, na firmeza contra a magia nem no preço de tabela das peças: entram pelas portas novas (32.3), e a Inteligência, a Sabedoria e a Sorte, também na obra da forja e do couro (7.3). O teto de todo atributo é 100. O capítulo 32 diz como eles sobem.

1.2 **Nível.** O nível sobe pela **experiência dos feitos** (a parte 2, fase 3, a variante A: a obra, o inimigo vencido, o grau novo, a missão, o feito do cânone, o lugar novo; 100 de experiência = 1 nível, no máximo um por dia; a régua, 31.1). Cada nível dá **1 ponto de atributo** (num dos três atributos do caminho do feito que o fechou, dentro da metade e do teto de 100: 32.4; com o Sangue Largo, 2) e um quarto de ponto de PV. Quando a subida levanta o PV máximo (esse quarto, a cada 4 níveis; 2 por ponto posto em Vigor), o PV atual sobe o mesmo tanto, no mesmo evento (31.2). Fora isso, o nível não soma em nada na luta: nem no acerto, nem no dano, nem nas ações. Os pontos de subida contam na forja e no couro como os do nascimento (7.3).

1.3 **Maestria** na arma: Leigo 0, Iniciante 2, Treinado 4, Mestre 6, Lendário 8. Vem de treino e de feito, não de nível. Um grau de maestria (2 pontos) vale +2 no acerto e +1 na Defesa.

1.4 **O que sai disso** (o script calcula; ninguém digita):

| | Conta |
| --- | --- |
| PV | Vigor × 2 + nível ÷ 4 |
| Fôlego | 6 + bônus de Vigor |
| Acerto | maestria + (bônus de Força + bônus de Agilidade) ÷ 4 + o bônus da arma |
| Defesa | 22 + bônus de Agilidade ÷ 2 + maestria ÷ 2 + o da armadura + **o que apara melhor** (o escudo ou a própria arma) |
| Força do golpe | o dano vezes 1 + 0,03 por ponto de bônus de Força (arco e adaga: Agilidade; besta: fixo, 1,2) |
| Ações por rodada | **2, para todo mundo** |
| A ação a mais (o esforço) | uma, só para golpear, pelo dobro do fôlego. Mestre: pelo fôlego normal. Lendário: mais uma, pelo dobro |
| Reações por rodada | 1; Lendário 2 |
| Iniciativa | 2d20 + bônus de Percepção + bônus de Agilidade + o da armadura, **rolada a cada rodada** |

1.5 **O que apara.** O escudo dá 4 mais o bônus da categoria dele, e só com arma de uma mão. A arma dá o bônus da categoria dela (a espada e o montante, +2). Vale o maior dos dois: uma espada Única apara melhor que um escudo Raro. Arco e besta não aparam. Arma quebrada ou largada não apara.

1.6 **Gente gerada** (o mundo, os testes) nasce com Força 70, Agilidade 60, Vigor 70 (o guerreiro) e reparte os pontos do nível. Um guerreiro de nível 20 tem Força 76: ainda não veste placa nem empunha arma pesada sem pagar por isso (2.7).

---

## 2. Os itens

2.1 **O Livro de Itens.** Toda arma, armadura e escudo é um registro (`itens.py`): nome, categoria, durabilidade, efeitos, dono, quem fez, e a história. O núcleo de um chefe (6.11) também é item do Livro. **Peça que não está no Livro não existe.** A ficha de luta sai sozinha do que a pessoa veste (`pessoas.py`).

2.2 **As oito categorias** e o que cada uma vale:

| Categoria | Valor (arma e armadura) | Bônus (acerto, ou Defesa ao aparar) | Durabilidade |
| --- | --- | --- | --- |
| Comum | 1 | 0 | 10 |
| Incomum | 3 | +4 | 20 |
| Raro | 9 | +8 | 30 |
| Épico | 27 | +12 | 40 |
| Único | 81 | +16 | 50 |
| Lendário | 243 | +20 | 60 |
| Mítico | 729 | +24 | 80 |
| Primordial | 2.187 | +28 | 100 |

2.3 **A regra de ouro: o item decide.** Cada categoria vale o triplo da de baixo, e o que conta é a **diferença** entre a arma de quem bate e a armadura de quem apanha:

| A arma está… | O golpe vale |
| --- | --- |
| na mesma categoria da armadura | × 1 |
| uma acima | × 3 |
| duas acima | × 9 |
| três acima | × 27 |
| uma abaixo | um terço |
| duas abaixo | um nono |
| três abaixo ou mais | quase nada (o aço não passa) |

Parte do corpo sem armadura conta como um degrau abaixo do Comum. **Cabeça sem elmo é onde se morre.**

2.4 **As armas.**

| Arma | Dado | Golpe | Alcance | Mãos | Peso | Ofício |
| --- | --- | --- | --- | --- | --- | --- |
| mãos | 1d4 | impacto | 1 casa | 1 | leve | nunca quebram |
| adaga | 1d4 | ponta | 1 | 1 | leve | arma de reserva; pede Agilidade |
| espada | 1d8 | corte | 1 | 1 | média | apara: +2 na Defesa |
| maça | 1d8 | impacto | 1 | 1 | média | amassa a placa |
| lança | 1d8 | ponta | 2 | 1 | média | bate por cima do ombro de quem está na frente |
| machado | 1d10 | corte | 1 | 1 | pesada | |
| martelo | 1d10 | impacto | 1 | 1 | pesada | amassa a placa |
| montante | 1d12 | corte | 1 | 2 | pesada | apara: +2 na Defesa |
| alabarda | 1d12 | corte | 2 | 2 | pesada | alcance |
| malho | 1d12 | impacto | 1 | 2 | pesada | amassa a placa |
| arco | 1d8 | ponta | à distância (12 casas) | 2 | média | pede Agilidade |
| besta | 1d10 | ponta | à distância (12 casas) | 2 | média | recarrega 1 ação; a força é fixa |

- Arma de duas mãos de corpo a corpo: o valor vezes 1,25, e não se usa escudo. (Arco e besta não ganham isso.)
- Arma pesada: 2 de fôlego por golpe.
- Arma de alcance 2 contra quem está colado: −2 (a haste atrapalha).

2.5 **As armaduras.** A peça cobre partes do corpo (cabeça, tronco, braços, pernas). O elmo é uma peça à parte.

| Material | Proteção | Pede de Força | Fôlego | Defesa | Iniciativa |
| --- | --- | --- | --- | --- | --- |
| couro (ou nada) | 0,7 do valor | 40 | nada | +3 | +2 |
| malha | o valor | 60 | nada | 0 | 0 |
| placa | 1,4 do valor | 80 | 1 por rodada em que a pessoa golpeia ou anda | −2 | −2 |

A Defesa e a iniciativa são as da peça que cobre o tronco. O couro deixa esquivar; a placa prende e protege.

2.6 **O golpe contra o material.** A proteção da peça vezes:

| | couro | malha | placa |
| --- | --- | --- | --- |
| corte | 0,85 | 1,1 | 1,3 |
| ponta | 1 | 0,85 | 1,15 |
| impacto | 1,15 | 1 | 0,7 |

O fio abre o couro e escorrega no metal; a ponta abre o elo da malha; o malho amassa a placa.

2.7 **O requisito é por atributo, nunca por nível.** Qualquer pessoa empunha qualquer peça, de qualquer categoria.
- A peça pede **Força pelo peso**: leve 40, média 60, pesada 80 (a adaga e o arco pedem Agilidade; o escudo pede 60). A categoria não muda o que ela pede.
- **Faltou atributo, a peça pesa:** −1 no acerto (arma) ou na Defesa (armadura, escudo) a cada 5 pontos que faltam, e +1 de fôlego a cada 10. A falta conta peça por peça.

2.8 **Sob medida.** Peça feita ou ajustada por um ferreiro para um dono, com o nome gravado:
- **para o dono**, pede 10 a menos por grau do ferreiro (graus 1 a 4) e assenta (+1 no acerto ou na Defesa; a armadura protege um décimo a mais);
- **na mão de outro**, rende uma categoria abaixo.
- **O dono é uma pessoa, não um nome:** a peça ajustada no mundo guarda quem é o dono. Na mão de outra pessoa de mesmo nome, é peça de outro.

2.9 **Sintonia.** A pessoa sustenta **Vontade ÷ 20** peças Épicas ou melhores (no mínimo uma), as melhores primeiro. Cada peça que passa disso **dorme**: rende uma categoria abaixo e os efeitos dela não valem (nem o "leve", nem o "não quebra"). Vontade 55 sustenta duas: quem quer o conjunto inteiro treina a Vontade.
(A parte 2, fase 1b: só **um apelão de regra fica acordado por pessoa**, e **a peça dele ocupa 2 lugares**; a outra peça de apelão tem o apelão dormindo, só ele, e ocupa 1 lugar, como toda peça alta: o resto dela vale. Ferord, de Vontade 50, sustenta uma peça de apelão acordado e mais nenhuma Épica. Capítulo 28.8.)

2.10 **Durabilidade.** O aço gasta o aço.
- **Aparado:** o golpe que erra por não mais que o bônus do escudo (ou da arma que apara) foi aparado. Dos dois aços que se encontraram, o de categoria **menor** perde 1.
- **O aço não passa:** o golpe que acerta e tira 0 gasta 1 da arma.
- **Dois 1:** a arma perde 1.
- **A armadura** perde 1 quando leva golpe de arma de categoria maior (2, se a arma está duas ou mais acima), e 1 em todo crítico. O escudo em uso perde 1 quando o dono leva um crítico.
- **O uso:** no fim da luta, toda peça que entrou nela perde 1.
- **A zero, quebra:** a arma vira um pedaço de ferro Comum com −4 no acerto, sem aparo e sem efeito; a armadura desfeita não protege e perde os efeitos.
- As mãos e a peça com "não quebra" não gastam. Consertar é ofício de ferreiro, fora da luta.
- A durabilidade gasta volta ao Livro de Itens a cada vez que a luta é guardada.

2.11 **Efeitos.** Uma peça só leva efeito que a luta sabe rodar, e só no tipo de peça certo. **Da parte 2, fase 1b, os efeitos de luta são os do catálogo do capítulo 28** (os 21 de número, que crescem com a categoria, e os 26 de regra, com força e porta; os números moram no `tabelas_efeitos.py`, e a peça nunca guarda o número: ele sai da categoria que ela rende). Os de antes: o **derruba**, o **firme**, o **leve**, o **pesa** e o **não quebra** seguem, no catálogo (o derruba agora dá o calejo de pernas); o **devolve N** fixo virou o Devolve, o % do dano levado (o evento de entrada da 1b converte a peça antiga); o **sangra** virou a Sangria Comum (a ferida sangra 5 rodadas: na peça Comum, a chave `sangria`; acima da Comum ele fica, na peça que já o tem, porque a Sangria da categoria seria mais forte); o **critico_19** (o 19 também é crítico: 19/11, o Crítico da Épica) fica na peça que já o tem, o Martelo Incomum de Ferord (a resposta 2a do jogador: o que nasceu, nasceu); nenhuma peça nova ganha um efeito de antes, e o Crítico não entra na peça que tem o critico_19 (28.9).

2.12 **A janela do item** aparece na cena quando a peça nasce, muda de mão ou quebra (`python3 itens.py janela ID`).

---

## 3. A luta

3.1 **O campo** é uma linha de casas (1 casa ≈ 3 m). Cada lado tem a frente e a linha de trás. A luta começa **longe** (8 casas), **perto** (3) ou **colada** (1). O cenário é conferido antes de qualquer dado: nome repetido, tempo que não existe ou chave errada, e a luta não começa.

3.2 **A rodada.** Todos rolam a iniciativa e agem nessa ordem. No seu turno a pessoa recupera 1 de fôlego e faz as suas 2 ações (e o esforço, se quiser golpear mais uma vez). Quem foi **surpreendido** perde o turno da primeira rodada.

3.3 **As ações:**
- **golpear** quem a arma alcança (custa o fôlego da arma);
- **atirar** em quem está a 2 casas ou mais (com inimigo colado, o atirador puxa a segunda arma, ou as mãos);
- **andar** 2 casas (custa 1 de fôlego);
- **tomar fôlego** (+1d4+1, e +2 na Defesa até o próximo turno);
- **levantar-se**, **apanhar a arma**, **recarregar**, **esperar** (+2 na Defesa).

3.4 **O golpe.** 2d20 + acerto contra a Defesa.
- **Crítico:** um dado deu 20 e o outro, 11 ou mais. Acerta sempre, os dados do dano dobram e a proteção vale a metade. (Fase 1b: o crítico é uma **faixa**, a face alta e o mínimo do outro dado; o efeito Crítico a melhora pela categoria, de 20/9 na Comum a 17/7 na Primordial; o critico_19 de antes é 19/11; o Golpe do Fim, 17/11 e os dados 4 vezes. Vale a melhor faixa, nunca melhor que 17/7: 28.2.)
- **Dois 1:** erra, e a arma perde 1 de durabilidade.
- **Onde cai** (d10): 1 cabeça · 2-3 braços · 4-7 tronco · 8-10 pernas.
- **O dano:** dado × 4 × o valor da arma ÷ a proteção da parte atingida, vezes a força do golpe. (Fase 1b: e os efeitos, pela pilha, no fim, para baixo uma vez; o golpe inteiro nunca passa de 7 vezes o mesmo golpe pela regra de hoje: 28.2.)

3.5 **Mirar a fresta.** Contra armadura de categoria maior que a arma, quem golpeia pode mirar: **−8 no acerto**, e se acertar a armadura conta **uma categoria abaixo**. O script mira sozinho quando compensa (quem tem acerto de sobra mira; quem mal acerta, não). É o que o mestre faz contra o encouraçado, e é por isso que só a armadura não segura um nível muito maior.

3.6 **Distância e alcance.**
- A arma de 1 casa bate em quem está colado. A lança e a alabarda batem a 2 casas.
- **O alcance bate primeiro:** quem ENTRA no alcance de uma arma mais longa que a sua leva um golpe livre (gasta a reação de quem bate).
- **Afastar-se** de um inimigo colado dá a ele um golpe livre. No recuo, de qualquer um que esteja colado; no avanço, só de quem não está seguro por dois dos seus.
- Golpe ou tiro com alguém de pé no caminho: −2. Atirar no mesmo turno em que recuou de alguém colado: −4.
- O atirador sozinho (sem ordem) se afasta de quem colou nele e atira.

3.7 **Grupo contra grupo.**
- **O cerco:** em campo aberto, só 4 batem corpo a corpo no mesmo alvo na mesma rodada, mais 2 com arma de alcance 2, por cima do ombro.
- **O flanco:** cada um que já bateu no alvo nesta rodada tira 3 da Defesa dele para o próximo (até −9). Ser cercado mata.
- **A linha segura:** ninguém atravessa um inimigo de pé, a não ser que dois dos seus já estejam em cima de cada um daquela casa. Quem sobra **contorna** e chega à linha de trás.
- **Guardar alguém:** quem guarda fica a 1 casa do guardado e põe o corpo na frente do golpe (gasta a reação). Sem caminho até o guardado, luta como soldado.

3.8 **O lugar.**
- **Estreito** (largura N): só N de cada lado cabem em cada casa. Ninguém contorna. Quem vem atrás pode **trocar de lugar** (gasta a ação de andar) com o da frente que não vai avançar: o atirador, o caído, o sem fôlego, quem recebeu ordem de recuar ou de tomar fôlego. E quem recua troca com o de trás que quer ir para a frente.
- **Alto:** quem está no alto tem +1 no golpe e +2 no tiro; quem sobe anda 1 casa por ação.
- **Cobertura:** −4 no tiro contra quem a tem.
- **Sem saída:** quem quebra ali não foge, rende-se.

3.9 **O tempo e o chão** entram sozinhos: o tempo, do céu do dia (capítulo 41); o escuro, da hora:

| | Efeito |
| --- | --- |
| escuro | −4 no golpe, −8 no tiro |
| chuva | −4 no tiro |
| vento | −2 no tiro |
| neblina | −4 no tiro; não se atira além de 3 casas |
| lama | anda-se 1 casa por ação |
| calor | malha e placa custam 1 de fôlego a mais por rodada |
| água (pela cintura) | anda-se 1 casa; −2 na Defesa; 1 de fôlego a mais por rodada |

3.10 **Fôlego.** Cada golpe e cada passo custam. Quem **começa o turno com fôlego zero** faz uma ação só; e enquanto está a zero tem −4 no acerto e na Defesa. Quem não tem fôlego para o golpe toma fôlego.

3.11 **Posturas.** Firme (nada muda) · agressiva (+2 no acerto, −2 na Defesa; gasta o esforço até o fim do fôlego) · defensiva (−2 no acerto, +2 na Defesa, +1 de fôlego por rodada; não faz o esforço). Sem ordem, o esforço é usado enquanto sobra um terço do fôlego.

3.12 **Ferida.** Um golpe que tira um quarto do PV máximo abre uma ferida na parte atingida (o crítico abre com 5%). Com metade do PV máximo, a ferida é **grave**.

| Parte | Ferida | Grave |
| --- | --- | --- |
| cabeça | atordoado: perde 1 ação | perde 2 ações (numa luta com carga de cabeça, conta como turno perdido e dá a cabeça firme: 28.5) |
| braços | −2 no acerto | −4, e larga a arma |
| tronco | perde 3 de fôlego e sangra | perde 6 e sangra |
| pernas | vai ao chão | vai ao chão e fica com a perna presa: levanta-se, mas não sai mais do lugar (−2 na Defesa) |

**O sangue:** a ferida do tronco, a ferida grave e a da arma com a Sangria Comum (o "sangra" de antes) tiram, por rodada, um quinto do golpe que as abriu, por 3 rodadas (5, se grave ou da arma com a Sangria Comum). Esse é o **filete da ferida**, um só, o maior. (Fase 1b: só os efeitos abrem filetes a mais, a Sangria da Incomum para cima e a Brasa; até 3 filetes, contando o da ferida; `atar` corta o mais forte: 28.3. A luta sem efeito sangra como antes.) O que o sangue tira (e o que o veneno tira, 6.6) sai escrito no registro, no fim de cada rodada ("Cira sangra 13 (37/121)"): a conta dos golpes fecha com o quadro. No chão: −4 na Defesa, e levantar gasta uma ação. A ferida fica depois da luta; o fim da luta lista só as feridas abertas nela.

3.13 **Cair e morrer.** A zero de PV a pessoa cai. Se o golpe que a derrubou tirou mais da metade do PV máximo, ela morre na hora. Caída, rola 1d20 por rodada contra 12: três falhas, morre; três sucessos, fica estável. **No fim da luta,** os caídos do lado que ficou com o campo são estancados pelos seus; os outros rolam até o fim.

3.14 **Moral.** Quem não é de ferro testa a coragem (2d20 + bônus de Vontade; +2 com o líder de pé; +2 se o seu lado tem mais gente; −4 se o outro tem o dobro):

| O susto | Contra |
| --- | --- |
| viu um golpe terrível num dos seus (metade do PV de uma vez), a 2 casas | 24 |
| está abaixo de um quarto do PV | 26 |
| metade do seu lado caiu | 26 |
| o líder caiu ou fugiu | 29 |

**A escada do medo** (a parte 2, fase 1b: a única mudança da fase que toca toda luta de gente): falhou por menos de 10, **fraqueja** (ABALADO: −2 no acerto, até o fim da luta); falhou por 10 ou mais, **quebra**. Já abalado, falhou por menos de 5: fica **ACUADO** (−4 no acerto, no lugar dos −2; não avança contra quem o assustou: só segura, guarda, toma fôlego ou recua; desce a abalado depois de 2 rodadas sem susto novo); por 5 ou mais, quebra. Acuado, falhou: quebra. Quem quebra foge (e leva um golpe livre de quem está colado), ou **se rende** se está muito ferido ou sem saída. Rendido é prisioneiro, com nome. (As fontes novas de medo, o Medo e o Temível das peças, testam juntas: 28.6.)
- **Quem fugia e leva, de costas, o golpe que o põe no chão (ou lhe prende a perna) não sai:** segue na luta, onde caiu.
- **Ninguém se rende a um bicho, nem a quem não tem vida** (o esqueleto, o corpo-seco: não fazem prisioneiro): quem quebraria se rendendo foge; sem saída, fica abalado e luta.
- **Quem ficou com o campo não testa a coragem:** sem inimigo de pé, ninguém foge nem se rende.
**Quem o jogador comanda nunca foge nem se rende pelo dado:** ele fraqueja (fica abalado: para no abalado, nunca acuado), a luta para, e a escolha é do jogador: seguir, recuar, fugir (3.19) ou render-se (a ordem `render`, 3.16; contra um lado só de bichos ou de mortos que andam, a parada oferece só seguir ou recuar: ninguém se rende a eles). A rendição pela ordem para a luta ali, antes de o próximo da fila agir.

3.15 **O impasse e a retirada.** Oito rodadas seguidas sem ninguém ferir ninguém de verdade (menos de 2% do PV, somado), e os dois lados se separam. A luta que chega a 60 rodadas acaba em empate.
**Sair da luta:** quem tem ordem de recuar anda para trás enquanto houver inimigo de pé a menos de 8 casas, e, se acaba a rodada a 8 casas ou mais de todo inimigo de pé, saiu da luta. Quem persegue anda o mesmo que quem foge: só se sai com alguém segurando a passagem, com o chão a favor, ou se o outro lado não vier atrás. Ou pela ordem `fugir`, com a chance dita antes (3.19). O morto da masmorra não vai longe da porta dele (3.20).
**A retirada só existe com inimigo de pé.** Se o último inimigo cai, a luta acabou: quem recuava não "sai", fica com o campo como os outros (e tem a parte dele no despojo, 9.10).

3.16 **A luta para e pergunta.** O script roda turno a turno. Quando algo muda, ele para **ali, no meio da rodada**, e mostra o quadro:
- a luta vai começar;
- alguém da casa cai, morre, foge, se rende, ou tem uma peça quebrada;
- o líder do outro lado cai ou foge, ou alguém de lá se rende;
- quem o jogador comanda é ferido, passa de metade ou de um quarto do PV, fica sem fôlego, fraqueja, perde o alvo, ou está segurando onde só apanha; (fase 1b) fica atordoado pela carga; o Imortal segura alguém da casa de pé;
- quem o jogador mandou tomar fôlego encheu o fôlego (a ordem acabou);
- (a leitura) um inimigo ao alcance se abre: foi ao chão, ficou tonto, preso ou sem fôlego (A ABERTA, 3.18);
- passam três rodadas sem novidade.

O jogador então dá a ordem de quem ele comanda, e a ordem do grupo (só o lado dele recebe ordem; nome ou ação que não existe é recusado, com a lista do que vale):
`atacar [alvo]` (se o alvo está longe, vai até ele, contornando se a linha deixar) · `segurar` (não anda; bate em quem chega) · `avancar` · `recuar` (a retirada: anda para trás até ficar a 8 casas de todo inimigo de pé, 3.15) · `folego` · `guardar NOME` · (fase 1b) `atar [ALIADO]` (1 ação, em si ou num aliado colado: corta o filete mais forte) · `animar` (o Escudo que Conta) · (a conferência do Dia 59) `render` (a rendição pela ordem, no molde da rendição pelo dado: vale já, quando a luta volta a andar, antes de qualquer um agir; rendido é prisioneiro, com nome, e sai da luta vivo, nas mãos do outro lado; o script grava a luta e as contas de sempre, e o que os vencedores fazem com ele é do Mestre; o líder que se rende abala os seus; **ninguém se rende a um bicho**: a ordem é recusada; quem jurou o Corpo de Pedra, a luta para e pergunta: `Nome: render quebra`, 31.6) · (a leitura) `fugir`, `fugir largando a carga`, `fugir largando a arma` (3.19), e no fim a postura. (com a variedade: quem se rende a gente pode sair cativo, e o motor diz o preço, cap. 50)
A ordem do grupo é uma palavra: `atacar`, `segurar` ou `recuar`.
**A ordem `folego` acaba quando o fôlego enche:** daí em diante a pessoa segura (bate em quem chega), e a luta para e pergunta. Ninguém fica tomando fôlego de fôlego cheio enquanto o inimigo chega.

3.17 **As ordens de agora.** A cada parada da luta, **depois do PAROU PORQUE**, o quadro mostra a quem o jogador comanda o que ele pode mandar fazer agora: uma linha por coisa (cada técnica, Arte, feitiço, poção, encanto e a única da classe), com **a ordem exata a escrever**, o que ela faz, o preço e o que resta (a ordem das linhas, a conta de cada uma e o que cabe na tela: 3.18). A que não pode sai como "não agora", com o porquê; as que não têm ordem (a Riposta, a Teima, o Pé de Lebre...) saem numa linha só, "valem sozinhas".
- Só entra o que serve à arma na mão e à cena: a Mão que Estanca aparece quando há ferido ao alcance, o antídoto quando há veneno, a luz quando está escuro. Quem o jogador não comanda não ganha linha nenhuma; quem ele comanda tem sempre o que toda pessoa pode (SEMPRE PODE, 3.18).
- **A ordem mostrada é sempre aceita:** cada uma é conferida pelo próprio `luta.ordem` numa cópia da luta. Ler o quadro não rola dado nem muda nada.
- A Arte de alvo longe sai com "(longe: ele chega e faz)", e o feitiço, com "(longe: anda até N casas)": a ordem fica de pé enquanto ele anda.
- O feitiço de ataque num alvo vem escrito com `sempre` (sem ele, sai um só e volta a ordem de antes: 11.11).
- `fazer bigorna` e `fazer pé de lebre` (que não são ordens) respondem com a ordem certa: `atacar ALVO bigorna`, `recuar`.
- O robô deixou de gastar a Arte pequena de área (o Giro do Malho, o Arco de Aço) num inimigo só: ela pede dois ao alcance, como o texto dela dizia (no duelo, valia 14 pontos a menos para quem a tinha).

3.18 **A leitura da luta.** A cada parada, depois do PAROU PORQUE, a mesa diz **o que o outro lado vai fazer, tudo o que se pode mandar, e quanto cada ordem tira e leva**.

- **Ler não muda a luta.** Tudo se ensaia numa cópia, com outro dado: a mesma semente dá a mesma luta, com e sem a leitura. Nada rola, nada se gasta.
- **O que o inimigo esconde não sai.** A cópia esquece o que ele ainda não mostrou: a técnica e a única que não usou, o feitiço que não lançou, a poção na bolsa, a mudança do chefe, o sopro, a classe, o dom. (E o dom escondido do próprio personagem, enquanto ele mesmo não o viu.) A tela é a mesma, letra por letra, quer ele esconda alguma coisa, quer não. Por isso a conta às vezes erra: é assim que se descobre que havia algo ali. O que ele já mostrou entra na conta.
- **O QUE ELES VÃO FAZER,** numa linha, antes das ordens: o próximo turno de cada inimigo de pé, **se nada mudar**, ou seja, se cada um dos seus seguir com a ordem que tem. A ordem nova pode mudar a linha: é para isso que ela serve.
  - É o ato que mais saiu em 48 ensaios (na luta de mais de 8, menos, até 24). Diz em quem, se é na mesma pessoa em 7 de cada 10 das vezes em que ele pega alguém; senão, "em um de vocês". Quem faz a mesma coisa vem junto, e do sexto grupo em diante é "e mais N".
  - Lê-se quem está a até 4 casas; de mais longe, só quem tem Percepção 60 ou mais. No escuro (de quem não vê nele) e na névoa do feitiço, só quem está colado. Na neblina do céu, que é mais rala, até 4 casas, e de mais longe ninguém.
  - De quem tem Mana e ainda não lançou nada, a mesa diz que ele guarda um feitiço, e não qual, e que a conta não o soma: espere levar mais. O mesmo de quem luta de longe, com o cajado na mão, e só mostrou o que não fere (o escudo, a praga).
- **A conta na ordem:** "tira uns 30, leva uns 20". É a média de **uma rodada** (a vez dele e a dos outros, até ser a vez dele de novo), ensaiada pelo próprio motor e arredondada de 5 em 5; se a luta corre várias rodadas até a próxima parada, é uma por uma. Com aliado de pé: "os seus levam uns 15"; e o que cada inimigo perde conta para quem o feriu por último, na vez de quem for (o corte que sangra da mão de um aliado não é seu). Quando vale dizer: "um a menos: 3 em 10" (um deles cai, morre, foge ou se rende), "deixa um aberto: 2 em 10" (no chão, tonto, preso ou sem fôlego), "você cai: 3 em 10, morre: 2 em 10" (morre quem leva o golpe que mata de uma vez, e quem cai, perde o campo e não resiste). O que não é dano (o escudo, a postura, o preço) vai escrito ao lado.
  - O que devolve vida diz quanto: "devolve uns 25, leva uns 35" (aí, o que ele leva é o que os golpes tiram, sem descontar a cura).
  - O feitiço longo só sai no começo da vez que vem. A conta dele vai até ali, com o risco de o perder no caminho, e a linha avisa: "tira uns 40 (sai na próxima vez)".
  - Cada ordem da tela se ensaia até 100 vezes. Na luta de muita gente, menos (nunca menos de 16), e a conta erra mais: a parada custa o mesmo na luta de dois e na de dezesseis. Quem tem o Olho de Luta vê duas rodadas.
  - **No duelo a primeiro sangue,** que acaba na metade do PV com os dois de pé, a conta diz o duelo: "vence o duelo: 4 em 10; perde o duelo: 3 em 10". Ali ninguém morre: largar é `render` (baixa a arma, sem dado), as saídas não tomam a frente, e a tela não oferece `fugir` (escrita, a ordem vale). E o duelo para a meio caminho de se perder (com 75% do PV, em quem perde na metade): as paradas da metade e de um quarto do PV nunca chegavam.
  - **A técnica que só espera** (o gesto de perto, em quem segue de seta com `sempre`, segura ou recua: 3.17) e que nesta rodada quase nunca sai vai para o "não agora", com o porquê, em vez de levar a conta da outra ordem. E o tiro mandado de longe que espera porque o inimigo colou antes (a arma de perto está na mão) para a luta e diz isso, uma vez.
  - **Quando nenhum deles chega a agir** (o sangue ou o veneno derruba um dos seus antes), a linha O QUE ELES VÃO FAZER diz isso: "nada antes de você cair: o sangue tira 20 de PV no fim desta rodada".
- **Sempre pode.** O que toda pessoa sempre pôde mandar, e a mesa não mostrava: `atacar ALVO` · `atacar ALVO agressiva` · `atacar` o mais ferido ao alcance · `segurar` (com o inimigo ainda longe) · `folego` (abaixo da metade) · `guardar NOME` (o ferido colado) · `recuar` · `fugir` · e, para quem está noutra postura, `firme`. A `defensiva` só aparece quando falta o que escolher: medida, é mau negócio.
  - Quem sangra a sério (3% da vida ou mais por rodada) vê o `atar`, com quanto o sangue tira e por quantas rodadas; vê também o `atar NOME` do colado que mais sangra e o `NOME: atar VOCÊ`, em que o aliado gasta a vez dele. O sangue das duas rodadas seguintes, que a conta de uma rodada não vê, entra na ordem em que a linha aparece.
  - Quem tem o dom ou a peça vê a ordem deles quando ela serve: `puxar NOME` (as Mãos que Puxam), `dobrar` (a Voz que Dobra), `animar` (o Escudo que Conta), `sede` (a Sede).
- **No aperto, as saídas vêm primeiro,** a mais segura na frente: fugir, recuar, a poção e o que mais devolver ou poupar a vida dele, o aliado que cobre (`Ana: guardar Bento`), render-se (não contra bicho). Aperto é ter menos de 40% do PV, ou ir ao chão em 4 de cada 10 ensaios até na melhor ordem de luta.
- **A tela do celular.** Até dez linhas de ordem, nunca menos de três. As três que mais rendem vêm primeiro, e são escolha de verdade: pesam diferente entre si, e nenhuma perde em tudo para outra. O que não coube vai numa linha só, "também: ...", com a ordem exata. A parada inteira (o registro, o quadro e as ordens) cabe em 2.500 bytes. Para caber, encolhe o texto, depois descem para o "também" as linhas de menor conta, depois saem os avisos de lado ("não agora", "valem sozinhas"), e só no fim o que cada técnica faz, e o preço. Só passa disso a luta de muita gente, em que o registro já enche a tela sozinho; e, passado de 700 bytes, ele junta numa linha os erros seguidos do mesmo golpe, com todos os dados ("goblin 4 atira em você e erra as 3: 19,5 · 23,5 · 8,5 contra 29,5").
  - O cabeçalho diz o que acontece sem ordem nova: "ataca", "segue `ORDEM`" ou "vale a de antes". O feitiço e a Arte saem uma vez, e com `sempre` no fim seguem.
  - A quem já agiu, a mesa diz que a ordem vale na próxima rodada, e quem ainda age antes dela.
  - A única, na tela, diz o efeito numa frase curta (`tabelas_leitura.CURTO`): o texto do catálogo começa pela cena, e o corte deixava só a cena. Quem escrever uma única nova escreve também a frase dela. Quem nasceu com um veio lê a frase e os números dele ("o primeiro que o golpear leva um golpe de volta · FUNDO: golpe livre de 120% do golpe"), e o preço maior da FUNDA, ficar exposto depois, não sai no corte.
  - Tudo, sem corte: `python3 leitura.py LUTA.json [Nome]`. Só lê.
- **A leitura não conhece ordem pelo nome.** A técnica nova, o gesto, o feitiço cheio, o improviso: o que estiver no `agora.opcoes` entra na conta e na tela sozinho.
- **A ABERTA.** A luta para também na hora boa: um inimigo a até 2 casas de quem o jogador comanda (ou no alcance da arma dele) foi ao chão, ficou tonto, preso ou sem fôlego. No máximo uma vez por rodada, nunca na rodada que já parou por outra coisa, e nunca se ele se refaz antes de alguém dos seus agir.

3.19 **Fugir.** `Nome: fugir` · `Nome: fugir largando a carga` · `Nome: fugir largando a arma`. Vale já: resolve-se quando a luta volta a andar, antes de qualquer um agir. **A chance está na linha da ordem, e é a mesma que o dado enfrenta.**

- **O teste** é de Agilidade (2d20, os dados e o bônus dela, a pena do corpo, o povo, o Pé que Cresce que ele já viu, a Sola Virada), **contra 16 + a Agilidade do mais ligeiro que pode ir atrás, que não rola (37.1)**: o número da caçada (9.8). E mais:

| O que pesa | No número |
| --- | --- |
| um inimigo colado | +4 |
| cada colado a mais, até quatro (os que cabem em volta de um corpo) | +3 |
| fugir do chão | +4 |
| largar a carga ou a arma | −6 |

| Agilidade | do guarda (60), longe | 1 colado | 2 colados | 2 colados, largando | do lobo (75), longe | 1 colado |
| --- | --- | --- | --- | --- | --- | --- |
| 40 | 44% | 29% | 20% | 40% | 29% | 18% |
| **50** | **68%** | **50%** | **38%** | **64%** | **50%** | **34%** |
| 60 | 86% | 73% | 61% | 83% | 73% | 57% |
| 70 | 96% | 89% | 81% | 94% | 89% | 78% |

- Quem está no chão, tonto ou preso não vai atrás. Se ninguém pode ir, é certo.
- **Passou:** ele sai da luta, e com ele os seus de pé que ninguém comanda um a um. Quem o jogador também comanda foge pela ordem dele; os caídos ficam. O campo e o despojo são do outro lado.
- **Falhou:** um golpe livre, e a vez gasta: a desta rodada ou, se já tinha agido, a da próxima. Uma tentativa por rodada.
- **O que se larga fica, mesmo se falhar.** A carga se perde. A arma fica solta no chão do lugar, de quem achar, com a história dela.
- **O improviso preparado para a fuga** (REGRAS, o improviso) é da estrada e do bicho: na luta não entra, nem se gasta. A sola virada entra.
- **Não corre:** quem foi pego de surpresa (na primeira rodada), quem está preso ou agarrado, quem não tem saída atrás. Quem jurou não recuar, ou tem esse voto: a luta para e pergunta (`Nome: fugir quebra`).

3.20 **O morto não larga a porta.** Na masmorra, o morto não passa de 4 casas da porta por onde se entrou: quem recua dele sai mesmo da luta, a 8 casas (3.15). O vivo vai atrás como sempre.

**Para quem roda a bateria:** cada tela de luta custa uns 0,5 s de processador (os ensaios). Os bancos que jogam muitas lutas parada a parada (`provas_luta_cli.py`, `provas_masmorra.py`, `provas_build.py`) ficam mais lentos; com `MOTOR10_SEM_LEITURA=1` na frente do comando, andam como antes. A luta é a mesma (LE1); só não para na hora da ABERTA, e a tela é a tabela seca (`agora.linhas`). O jogo nunca usa isso.

**A ação que a única dá também lança** (a conferência do motor junto). A Hora Emprestada é da classe que lança, e a ação dela só servia para golpear: quem estava de feitiço pagava o PV e lançava as mesmas duas vezes; e as Gotas, que prometem "sem gastar a ação", perdiam o turno do rito de duas ações. Agora ela vale para o que ele mandar.

**O mago não anda sozinho, também com a Arte** (entra no 40.8; a conferência do motor junto). Valia para o feitiço, e não para a Arte: solto o Dardo de Mana, ele ia ao inimigo bater de cajado com o resto da vez. Agora, sem outra ordem, quem luta de longe solta a Arte, segura onde está, e a luta pergunta. Se o alvo estava longe demais, ele anda só até a Arte alcançar. **E o alvo do feitiço que segue:** quando ele cai, a ordem `lancar ... sempre` acaba com ele, e a luta para na hora (antes, a vez seguinte ia inteira só para perguntar). O golpe, como sempre, passa ao inimigo mais perto.

**A única que não gasta ação, de quem lança** (entra no 3.18; a mesma conferência). Mandada sozinha por quem está sem ordem, ela saía e o resto da vez virava golpe de adaga. Agora ele segura e a luta pergunta, e a linha já a escreve com o feitiço que vai junto: `fazer hora` e `lancar sangria em Rui sempre`. São as duas ordens de um comando só, e a conta é a das duas; quem já tem um feitiço que segue lê a única sozinha.

---

## 4. O banco de provas

Toda mudança de regra ou de número roda `python3 provas.py`. Meta que falha: a mudança não entra, ou a meta muda com a palavra do jogador.
A medição completa está em `dados/provas_saida.txt` (600 lutas por meta; as da fase 1b, 2.000 por linha). **179 de 180 passam:** as 54 metas deste capítulo, as 26 dos bichos (6.14), as 34 da magia na luta (11.13) e as 66 da fase 1b (28.11: B0, EF1 a EF8 e B3; a que não passa é a linha do EF3 da Rara com a Escancara do degrau emprestado, na borda: 73,95% contra os 74 da meta, e ela espera a decisão do Mestre: DESENHO 12.3). **Desde a fase 1b, a escada do medo (28.6) vale em toda luta de gente:** as medidas deste capítulo, do 6.14 e do 11.13 andaram alguns pontos (quem fraqueja fica mais vezes, acuado, em vez de fugir), e as metas seguem passando; os números abaixo são os de agora. O banco do mundo (`python3 provas_mundo.py`, saída em `dados/provas_mundo_saida.txt`) passa, com a fase 1b, **268 de 268**: as etapas 1 e 2, os dons e os talentos (10), a magia do mundo (12 a 14), as criaturas (15 e 16), a etapa 4b (17 a 20: o alicerce, a masmorra, o ladino, os povos, os dragões e a integração, cada banco com a saída dele em `dados/`), a etapa final e o ano (o B1 da parte 2). O DR2 do dragão jovem, que a escada do medo tirava da faixa (o jovem da serra a 76%), volta com o pavor do jovem 29 (20.3): 74% no banco, 71-72% em 1.000 lutas. O `python3 estresse.py 1500` roda lutas ao acaso (e 500 de magia), com efeitos de item ao acaso, e confere os invariantes, os da pilha e da carga também (`dados/estresse_saida.txt`).

### Quem vence

| O que se mede | Meta | Medido |
| --- | --- | --- |
| iguais em tudo | 44 a 56% | 50% |
| mesmo nível, só a arma uma categoria acima | 85 a 100% | 95% |
| mesmo nível, o conjunto uma categoria acima | 92 a 100% | 95% |
| mesma arma, nível 75 contra 50 | 50 a 68% | 55% |
| mesma arma, nível 150 contra 50 | 80 a 100% | 88% |
| o mesmo, com a maestria igual (o nível sozinho) | 60 a 92% | 82% |
| uma categoria na arma contra 100 níveis (50 × 150) | 55 a 85% | 78% |
| uma arma uma acima, nível 50 × nível 500 | 2 a 20% | 8% |
| duas categorias na arma contra 150 níveis (50 × 200) | 85 a 100% | 94% |
| **uma arma duas acima, nível 50 × nível 500** | 45 a 75% | **63%** |
| o mesmo com o nível 40, e com o nível 60 | 25 a 75%, 45 a 80% | 59%, 67% |
| **uma arma três acima, nível 50 × nível 500** | 80 a 100% | **93%** |
| só a armadura duas acima, nível 50 × nível 500 | 1 a 45% | 7% |
| só a armadura uma acima, mesmo nível | 75 a 97% | 92% |
| só a armadura duas acima contra 100 níveis (50 × 150) | 75 a 100% | 93% |
| o conjunto duas acima (com Vontade para ele), 50 × 500 | 95 a 100% | 100% |
| **um nível 50 de conjunto Lendário × dez de nível 275 de Raro** | 85 a 100% | **87%** (92% antes da escada) |
| um nível 90 de conjunto Mítico × dez de nível 275 de Raro | 90 a 100% | 100% |
| o mesmo, só com a arma Mítica (armadura Rara) | 0 a 40% | 7% |
| um nível 120 de Lendário × dez de nível 60 de Único (uma categoria abaixo) | 15 a 60% | 36% |
| o mesmo, com os dez na mesma categoria | 0 a 5% | 0% |
| o mesmo, com o um DUAS categorias acima | 90 a 100% | 100% |
| um nível 120 de Lendário × dez soldados Comuns | 97 a 100% | 100% |

**Como ler:** a arma decide mais que a armadura, e as duas juntas decidem quase tudo. O nível ajuda devagar: 100 níveis valem menos que uma categoria na arma. Contra muitos, uma categoria é moeda no ar e duas categorias no conjunto vencem.

### Quanto dura

| | Meta | Medido |
| --- | --- | --- |
| duelo entre iguais (nível 50, Raro) | 4 a 9 rodadas | 4 |
| duelo entre iguais (nível 150, Lendário) | 4 a 9 rodadas | 4 |
| cinco contra cinco | 4 a 12 rodadas | 5 |
| a luta em que o aço não passa (só a armadura duas acima, 50 × 500) | 4 a 30 rodadas | 12 |

### As armas entre si

Cada arma de guerra, com cada armadura, todas Raras, no nível 60, contra todas as outras. A meta: nenhuma montagem com média abaixo de 35% nem acima de 65%. Medido: a melhor 63% (malho e placa), a pior 36% (machado, escudo e couro). Nenhuma escolha é a única certa: o impacto vence a placa, a ponta vence a malha, o couro age primeiro, a lança manda no corredor.

### Os módulos (cada coisa que interfere, interfere para o lado certo)

| Módulo | O que se mediu |
| --- | --- |
| alcance | três lanças contra três espadas: 75% num corredor de um, 38% em campo aberto |
| distância | a arqueira contra o infante: 33% começando longe, 14% começando colada |
| tempo | a mesma arqueira: 10% na neblina, 33% com tempo limpo, 61% na lama |
| lugar | um contra quatro: 45% em campo aberto, 83% num corredor de um |
| golpe contra armadura | contra a placa: o malho 78%, o montante 44% |
| requisito | placa em quem não tem Força: Defesa 28,5 contra 36,5; fôlego 5 por rodada contra 1 |
| fôlego | quem começa o turno a zero faz uma ação só |
| sob medida | a mesma peça: +28 e × 304 no dono; +19 e × 101 na mão de outro |
| sintonia | o conjunto Épico contra três de nível 100: 59% com Vontade para as quatro peças, 14% sem |
| parte do corpo | o mesmo guerreiro sem o elmo, contra o de elmo: 32% |
| durabilidade | o mestre de nível 300 com espada Comum quebra a espada na armadura Única em 98% das lutas |
| impasse | espada Comum contra armadura Épica dos dois lados: os lados se separam em 100% |
| moral | seis contra um muito mais forte: alguém foge ou se rende em 41% das lutas (com a escada do medo; o EF7 mede 40% em 3.000 lutas); quem o jogador comanda, nunca |
| cerco e contorno | dez contra um: 4 batem por rodada; sete contra uma linha de um: os que sobram chegam em quem está atrás em 100% |
| para e pergunta | para antes da 1ª rodada; cumpre a ordem; em 97% das lutas houve parada no meio da rodada |
| a ordem de fôlego | 60 lutas com a ordem dada de fôlego cheio e o inimigo longe: nenhuma ação gasta tomando fôlego à toa; a luta parou e avisou nas 60 |
| o registro na ordem | 120 lutas de um lanceiro contra dois de adaga, 93 golpes de "o alcance bate primeiro": em nenhuma a linha do passo veio depois do golpe (ninguém avança, no registro, depois de cair ou de morrer) |
| retirada | com dois guardas segurando o corredor, quem recebe ordem de recuar sai da luta em 92% (nas outras, os guardas vencem antes de ele chegar a 8 casas, e ele fica com o campo) |
| a retirada só com inimigo de pé | 150 lutas de dois contra um ladrão, com um dos dois recuando: ninguém "sai da luta" depois de o último inimigo cair (antes do acerto, 135 vezes), e quem recuava fica com o campo |
| cenário conferido | nome repetido e tempo que não existe: recusado antes de qualquer dado |

---

## 5. O mundo: o tempo, o corpo, o estado e o turno (etapa 1)

Os números deste capítulo moram no `tabelas_mundo.py`; as provas, no `provas_mundo.py` (as 12 da etapa 1, as 13 que a etapa 2 pôs no alicerce e as 9 do acerto da terceira volta: 34 de 34).

5.1 **O tempo.** O dia tem 6 blocos de 4 horas: madrugada, alvorada, manhã, tarde, entardecer, noite. Semana de 7 dias, estação de 91, ano de 364. Todo ato custa blocos. A madrugada e a noite são escuras: a luta ao ar livre ganha "escuro" sozinha.

5.2 **O corpo** tem três medidores, de 0 a 10:

| | Sobe | Desce | Cobra |
| --- | --- | --- | --- |
| Fome | +1 a cada 2 blocos | refeição −3 (1 de prata) | em 4: −2; em 7: −4, e 5% do PV máximo a cada virada do dia |
| Sono | +1 por bloco acordado | −3 por bloco na cama; −2 no chão | em 6: −2; em 8: −4, e Vontade contra 31 a cada bloco, ou **dorme ali mesmo**, no chão, até o sono baixar de 6 |
| Cansaço | bloco pesado +2, leve +1, luta +2 | −3 por bloco na cama; −2 no chão; −1 descansando | cada 3 pontos tiram 1 do fôlego máximo; em 9: −2 |

**A pena do corpo** é a pior das três (não somam) e entra em todo teste, no acerto e na Defesa. O mesmo homem, com sono 8 e cansaço 9, vence a si mesmo descansado em 23% das lutas.

5.3 **Curar.** Cada bloco dormido sem fome (abaixo de 4) devolve 5% do PV máximo, em no máximo dois blocos por dia: um décimo por noite. A ferida sara com **7 dias de repouso**; a grave, com **21**. **Não conta como repouso:** o dia com dois blocos pesados, o dia em que a pessoa lutou, e o dia em que ela passou um bloco ou mais numa saída ao ermo (a ida, a procura, a coleta e a volta contam). Estar ferido custa: quem não trabalha não ganha, e quem sai para caçar não sara.

5.4 **Viver.** Refeição 1 de prata; cama 2 por noite. Na casa de quem o criou, e onde está hospedado, o personagem não paga nenhuma das duas (44.5). O diarista ganha 2 por bloco. Uma refeição por dia segura a fome.
- **A cama é por noite, não por deitada.** A cama paga vale 6 blocos (um dia inteiro) a contar do bloco em que se pagou, no lugar onde se pagou. Dormir de novo nesse prazo não cobra. Passado o prazo, ou em outro lugar, paga-se outra. O sono que atravessa o prazo paga a noite seguinte; sem prata para ela, a pessoa acorda ali. A `MESA.md` diz até quando a cama está paga.
- **Quem não tem fome não come:** com a fome em zero a refeição é recusada, e nada é cobrado.
- **A jornada são 2 blocos pagos por dia.** O lugar não paga mais que isso a ninguém: o terceiro bloco é recusado. O `ato.py trabalhar` e o jornal da oficina (7.12) contam juntos. Sobra 1 de prata por dia ao diarista.
- **O lugar paga com a prata dele** (8.6). Sem prata, não há serviço pago, e o comando diz isso.
- **Quem carrega comida come da própria carga,** sem pagar: 1 de comida, fome −3 (`ato.py comer carga`). O prato do dia: 43.8.

| Grau de ofício | Por bloco | Por dia (a jornada) |
| --- | --- | --- |
| diarista | 2 | 4 |
| aprendiz | 3 | 6 |
| oficial | 6 | 12 |
| mestre | 10 | 20 |

**O grau de ofício** é o posto da pessoa no lugar. Decide o salário do `ato.py trabalhar` e o esforço do bloco (pesado para o diarista e o aprendiz; leve para o oficial e o mestre). Não sobe sozinho: é o Mestre que o dá em cena, por evento (`estado.py mestre '[["pessoa","eu","grau_oficio","poe","oficial"]]' "o que houve"`). Na bancada, o jornal paga pelo que a mão vale, e nunca menos que o posto (7.12).

5.5 **Treinar.** Bloco de treino é pesado. A maestria numa arma sobe aos 40 blocos (Iniciante), 160 (Treinado), 500 (Mestre) e 1.500 (Lendário). De Mestre para cima, os blocos não bastam: é preciso um **feito** com a arma, que o mundo registra.

5.6 **O ato longo para.** Dormir, trabalhar, treinar ou esperar vários blocos para quando o corpo cruza um limiar (fome, sono, cansaço), e diz por quê. Quem cai no sono (5.2) dorme onde está, e esses blocos passam. O ato de outra pessoa para também quando é o personagem, que esperava, quem cruza o limiar (5.14).

5.7 **O estado e o gravador único.** O save é uma pasta com o relógio, os lugares, a gente, o Livro de Itens, o caderno do turno e o registro de eventos. **Só `estado.aplica()` muda o mundo.** Um evento sem efeito é recusado: o que não muda número não aconteceu. O evento cujos efeitos não mudam nada (somar no que já está no teto) não entra no registro. Um evento com um efeito errado é recusado inteiro: nada muda pela metade. Cada fato mora num lugar só (o dono de uma peça, só no Livro de Itens). O que o Mestre inventa em cena entra por um evento "mestre", com os mesmos efeitos (`estado.py mestre`).
- **Lugar e gente nascem por evento** (`gera` ou `mestre`), com nome, nível, atributos e lugar; o resto tem padrão.
- **O que é conta só aceita número, na faixa dele:** a contagem dos bichos, a matéria do ermo, o povo, a oficina, o alvo de peças da loja (8.8), a carga (inteira, e só dos bens que existem).
- **O item sem dono está num lugar.** Ali ele é da loja (8.8), a não ser que esteja **solto**: caído no chão, de quem achar (9.10).
- **Os invariantes** (`estado.py valida`) cobrem também a obra, o núcleo, o ermo, o lugar e a saída de caça. O `fecha` recusa o turno com qualquer um quebrado.

5.8 **O dado de quem está em cena** (`teste.py`): 2d20 + os dados e o bônus do atributo (37.1) + a pena do corpo, contra um número. O número do Mestre: 23 o fácil, 27 o comum, 31 o difícil, 37 o duro, 43 o quase impossível. O comando declara e rola no mesmo passo, uma vez, e o resultado fica escrito no turno. A rolagem oculta aparece na mesa só como "rolagem oculta"; a verdade vai para a parte do Mestre.

5.9 **A luta dentro do mundo** (`ato.py luta`). Quem tem ficha no mundo entra com o que veste hoje, o PV, as feridas e a pena do corpo. Acabada, a luta volta ao estado num evento só: PV, feridas novas, mortes, o cansaço e a durabilidade das peças. O save guarda o caminho do arquivo da luta relativo à pasta dele: a pasta pode mudar de lugar.
- **O arquivo da luta fica dentro do save.** No `ato.py luta nova CENARIO.json LUTA.json`, o segundo nome dito sem pasta fica na pasta do save, em `lutas/` (criada se faltar), como as lutas da caça. Dito com pasta, fica onde se disse: se a pasta não existe, a recusa é uma frase; se fica fora do save, o comando avisa que a luta não vai junto se o save mudar de lugar. O `luta roda` e o `luta larga` acham a luta só pelo nome.
- **Com uma luta aberta, o mundo não anda.** Até ela acabar, nenhum ato que mexe no mundo é aceito, de ninguém: nem dormir, nem comer, nem trabalhar, nem negociar, nem forjar, nem sair para caçar, nem abrir outra luta. O relógio fica parado.
- **Valem só a própria luta e a mão do Mestre:** `ato.py luta roda` (na caça, `caca.py luta`, com as contas no fim) e `estado.py mestre`. O dado de cena (`teste.py`) e as perguntas e notas do turno também valem: não mexem no mundo.
- **A recusa diz como sair:** como seguir a luta, e como o Mestre a solta se o arquivo se perdeu ou a cena mudou (`ato.py luta larga`; na caça, `caca.py larga`). A luta largada não devolve nada ao estado: a saída diz o que ficou de fora. A que já acabou no arquivo não se larga: fecha, e volta ao estado. A `MESA.md` abre com o aviso.
- **A última linha de cada comando não mente.** Com a luta aberta ela diz só a hora, e que o PV, o fôlego e as feridas que valem são os do quadro da luta (o save só os recebe quando a luta acaba). De quem morreu, diz só a hora e a morte.

5.10 **O turno em dois comandos.**
- `turno.py abre` só lê e gera a `MESA.md`: você, o lugar, o que dá para fazer e o que custa, as perguntas abertas, e o SÓ O MESTRE.
- `turno.py responde "1a.2b"` confere cada código contra as perguntas abertas. Vale como o jogador escreve: com espaço entre o número e a letra, e com ponto, vírgula ou espaço entre os códigos ("1c.2 a", "1c, 2a", "1c 2a"). Código que não bate é recusado, e nada é marcado. **Cada pergunta guarda o número com que foi aberta até ser respondida (53.1):** responder a 1 não faz da 2 a nova 1. A pergunta já respondida recusa segunda resposta. A pergunta nova ganha o primeiro número livre. O fechar do turno NÃO renumera: o número da MESA é o do `RETOMAR.md` e o do save (só na criação, antes de alguém nascer, elas voltam a 1, 2, 3).
- `turno.py fecha "o que houve"` **recusa** se: há luta aberta · há menos de 2 perguntas abertas · o relógio não andou (a não ser que se diga `parado`) · o estado quebrou um invariante. Passando, gera o `RETOMAR.md` (o agora, o que houve, os fatos do registro, a saída de caça que ficou aberta, as perguntas, o que só o Mestre sabe) e a `MESA.md` nova. Com `git`, guarda e envia, e avisa se o envio falhou.
- **O `RETOMAR.md` nunca corta calado.** O que se repete todo dia (comer, dormir, a cama, descansar, esperar) vira uma linha por dia. O mesmo fato repetido **em seguida** no mesmo dia vira uma linha, com a conta e as horas do primeiro ao último ("Dia 2, manhã a noite: Maro espera o conserto (× 4)"); o que aconteceu depois de outro fato fica na linha e na hora dele. O mundo andando sozinho (o dia que vira, o lugar que produz e consome, o ermo que se refaz, quem descansou em casa) e o mundo nascendo não são fato do turno; a morte de alguém sempre é. Se ainda assim os fatos passam de 40 linhas, ficam as mais novas, e a primeira diz quantas ficaram de fora e como lê-las (`estado.py eventos N`). O evento gravado sem texto entra assim mesmo, com o número e o tipo dele. E o `estado.py mestre` recusa o texto vazio: o que o Mestre decide em cena vai para o registro com o que houve.

5.11 **A morte.** Todo mundo morre de vez. A regra é uma só, para a fome, a luta e a mão do Mestre: **o morto não fica com nada.**
- As peças dele (as vestidas, as guardadas e os núcleos) caem **soltas** onde ele morreu, com a história escrita e a marca de quem eram (`corpo`).
- As obras dele se desfazem: a matéria se perde; o núcleo cai com o resto.
- A carga e a prata ficam no estoque do lugar onde ele morreu. Num lugar com povo, o povo fica com elas. No ermo, ficam no chão, junto do corpo.
- **O que era de um morto não muda de mão sozinho.** Na vila ou no ermo, quem fica com as peças, a carga e a prata é decisão de cena: o Mestre registra por evento (`itens.py dono ITEM PESSOA`, `estado.py mestre`). No ermo, quem passa num rastro acha o corpo e lê o que ficou com ele (9.10), e mais nada. Só o herdeiro do personagem recebe por comando, e só as peças que o matador não levou (25.4).
- **Morto não age:** todo ato dele é recusado antes de cobrar qualquer coisa. A `MESA.md` e o `RETOMAR.md` abrem dizendo quando e onde ele morreu, sem a lista de atos. A `MESA.md` diz o que ficou com o corpo (as peças, uma a uma) e para onde foram a carga e a prata, com quanto era: num lugar com povo, ficaram com o povo (entraram no estoque e no caixa do lugar); no ermo, no chão, junto do corpo. O turno fecha. O jogo segue com o herdeiro ou, sem ele, com quem nascer no mesmo mundo (25.4).

5.12 **Fora.** Quem saiu para o ermo (9.2) está lá, não no lugar onde mora, até voltar. Os atos da vila (dormir na pousada, trabalhar, treinar, comprar, vender, forjar, consertar) são recusados, para quem comanda a saída e para quem foi junto. No ermo come-se da própria carga.

5.13 **Vestir e guardar.** `ato.py vestir ITEM` empunha ou veste uma peça da pessoa; `ato.py tirar ITEM` a guarda. Não gasta bloco, e não se faz no meio de uma luta.
- A arma vai na mão (`arma`) ou de reserva (`arma2`); o escudo, no braço; a armadura, no corpo.
- A peça que estava no mesmo lugar vai para a guarda: a outra arma, o outro escudo, a armadura que cobre a mesma parte.
- A peça comprada, forjada ou achada chega **guardada**. A ficha de luta só conta o que está em uso.

5.14 **O relógio é um só, e o corpo de cada um.**
- **O tempo passa para o personagem, aja quem agir.** Quando o relógio anda por ato de outra pessoa (`quem=ID`), o corpo do personagem passa os mesmos blocos, no mesmo evento, como quem espera: a fome e o sono sobem, e a virada do dia cobra dele igual. As paradas do corpo valem para ele também: se ele cruza um limiar, ou cai no sono (5.2), o ato do outro para, e o comando diz por quê. Não vale para quem morreu, e não dobra quando o personagem já está no ato (vai junto na saída: aí o corpo dele já passa os blocos). A última linha do comando diz como ficou quem agiu e, embaixo, como ficou o personagem.
- **Quem não é o personagem cuida de si quando não está em cena** (o descanso em casa). Cada pessoa com ficha guarda o bloco em que o corpo dela foi mexido pela última vez (o último bloco em que esteve em cena). O PV que só acompanha o máximo (a subida do nível, 31.2, que sobe os dois juntos) não é corpo mexido: o que conta é o quanto falta. Quando ela volta a agir (um ato com `quem=`, a entrada numa saída com `com=`, a entrada numa luta), **antes de mais nada** o motor acerta, num evento só, o tempo que passou desde esse bloco:

| Desde o último bloco em cena passaram | O que muda |
| --- | --- |
| menos de 3 blocos | nada: ela ainda carrega o que a última saída deixou |
| 3 blocos ou mais | a fome, o sono e o cansaço voltam a zero (comeu e dormiu por conta própria) |
| cada 6 blocos inteiros (um dia) | além disso, uma noite dormida de cura (um décimo do PV máximo, a mesma do personagem: 5.3) e um dia de repouso nas feridas; a Mana de quem lança volta pela regra da tradição dela (14.3) |

  **Como contar:** o bloco em que ela voltou é o último em cena. Quem volta do ermo no bloco da noite (chega à meia-noite) e é chamada de novo às 8h passou 3 blocos: descansou (foram dois blocos inteiros em casa, o mesmo sono que refaz o personagem). Chamada às 4h, passou 2: não descansou. Chamada no bloco seguinte ao da volta, passou 1: vai como chegou.
  A noite de cura pede um dia: quem sai todo dia zera a fome, o sono e o cansaço, mas não ganha PV nem repouso na ferida enquanto não ficar um dia inteiro sem ser chamada.

  **O personagem nunca ganha descanso de graça:** ele come, dorme e paga. Quem está fora, no ermo, numa saída aberta, não está em casa: lá ninguém descansa assim.
  Não há rotina simulada (acordar, trabalhar, comprar: é da etapa 3). É só o acerto do corpo, feito quando a pessoa volta à cena; não gasta prata nem comida de ninguém. O evento ("Rute descansou em casa") não é fato do turno e não entra no `RETOMAR.md`. O `estado.py pessoa ID` e o `corpo.py ver ID` mostram a pessoa como ela volta à cena agora.
  Os números (3 e 6) moram no `tabelas_mundo.py` (`CASA_ZERA`, `CASA_NOITE`). No save de antes desta regra, quem não tem a marca conta como descansado (o corpo a zero), sem noite de cura.

---

## 6. Os bichos (etapa 2)

Os números moram no `tabelas_bichos.py`; as provas, no `provas.py` (o bloco OS BICHOS). A luta é a do capítulo 3, sem tirar nada: o `luta.py` roda o bicho como roda gente.

6.1 **O bicho é uma ficha de luta.** Tem os seis atributos, nível e **instinto**, que é a maestria dele (Leigo 0 a Lendário 8) e vale tudo o que a maestria vale: acerto, Defesa, a ação a mais, as reações. As contas são as do capítulo 1. Muda só o que vem do corpo e do tamanho:

| | Conta |
| --- | --- |
| PV | (Vigor × 2 + nível ÷ 4) × o do tamanho |
| Acerto | instinto + (bônus de Força + bônus de Agilidade) ÷ 4 + o bônus da categoria do corpo |
| Defesa | 22 + bônus de Agilidade ÷ 2 + instinto ÷ 2 + a do couro + a do tamanho + o bônus da categoria do corpo (o corpo apara) |
| Fôlego, força do golpe, ações, reações, iniciativa | como gente (a iniciativa leva a do couro) |

6.2 **O corpo é a arma.** O valor (× 1, 3, 9, 27...) e o bônus de acerto saem da **categoria do corpo**; o alcance, do tamanho. A regra de ouro (2.3) vale igual: conta a diferença entre a arma de quem bate e a armadura de quem apanha. O golpe do corpo entra na tabela do golpe contra o material (2.6) como o de qualquer arma. Quem tem mais de uma arma alterna, golpe a golpe.

| Arma do corpo | Dado | Golpe | Fôlego |
| --- | --- | --- | --- |
| dente | 1d4 | ponta | 1 |
| casco | 1d4 | impacto | 1 |
| presa, ferrão | 1d6 | ponta | 1 |
| garra | 1d8 | corte | 1 |
| chifre | 1d10 | ponta | 2 |
| cauda | 1d10 | impacto | 2 |
| bocarra | 1d12 | ponta | 2 |

6.3 **O corpo é a armadura.** Cobre o corpo todo, a cabeça também. Vale como um material de armadura da categoria do corpo, sem pedir Força, sem custar fôlego e sem esquentar no calor:

| Couro | Vale como | Proteção | Defesa | Iniciativa |
| --- | --- | --- | --- | --- |
| pelo | couro | 0,7 do valor | +3 | +2 |
| escama | malha | o valor | 0 | 0 |
| carapaça | placa | 1,4 do valor | −2 | −2 |

Mirar a fresta (3.5) vale contra o bicho de categoria maior que a arma, menos contra o de couraça.

6.4 **O corpo não é peça.** Não está no Livro de Itens, não tem dono, não quebra, não gasta e não ocupa sintonia. O bicho ferido no braço não larga arma nenhuma.
**Mas o aço gasta nele** (2.10): a arma de categoria menor que o corpo, aparada por ele, perde 1; o golpe que não tira nada gasta a arma; a armadura de quem apanha de um corpo de categoria maior gasta.

6.5 **O tamanho.**

| Tamanho | PV | Alcança | Batem nele por rodada (de perto · de haste) | Toma de um corredor | Defesa |
| --- | --- | --- | --- | --- | --- |
| pequeno | × 0,6 | 1 casa | 2 · 1 | meia vaga | +2 |
| médio (e gente) | × 1 | 1 casa | 4 · 2 | 1 vaga | 0 |
| grande | × 1,5 | 2 casas | 6 · 3 | 2 vagas | −2 |
| enorme | × 2,5 | 3 casas | 8 · 4 | 3 vagas | −4 |

- **O alcance bate primeiro** (3.6): o grande e o enorme dão o golpe livre em quem entra no alcance deles com arma mais curta.
- **Apertado:** o bicho que toma mais vagas do que o corredor tem fica sozinho na casa e luta com −2 no acerto e na Defesa por vaga que falta. Dois pequenos cabem numa vaga.
- **Ninguém derruba nem agarra quem é maior que ele.** Vale para os traços e para o efeito "derruba" das armas. A ferida na perna (3.12) derruba qualquer um.
- Num corredor, só troca de lugar quem toma o mesmo tanto.

6.6 **Os traços.** A lista é fechada: são dez, e a luta roda todos. Traço fora da lista é recusado antes de qualquer dado.

| Traço | O que faz |
| --- | --- |
| matilha | O golpe que fere um alvo em que outro da matilha já bateu nesta rodada o derruba. Com outro da matilha de pé, +4 na coragem. |
| bote | Na primeira rodada, +20 na iniciativa. O primeiro golpe dele na luta tem +8 e rola os dados 3 vezes; quem ele ferir vai ao chão e perde 1 ação. |
| investida | O golpe dado depois de correr 2 casas ou mais desde o último tem +8, rola os dados 3 vezes e derruba quem ferir. |
| veneno | O golpe do corpo que fere envenena: por 4 rodadas a vítima perde, no fim de cada uma, metade do que o golpe tirou, e tem −2 no acerto. Não acumula: vale a pior mordida, e o prazo recomeça. O que sobra corre depois da luta: deixa por um fio (1 de PV), mas sozinho não mata. |
| agarra | O golpe que fere quem está **colado** agarra (um de cada vez). O agarrado não anda, não recua, não troca de lugar, e tem −4 no acerto e −4 na Defesa. O bicho bate primeiro em quem agarrou, e só solta quando passa um turno sem feri-lo, cai, foge ou se afasta. |
| voa | Arma de alcance 1 tem −6 contra ele. A linha não o segura, não leva golpe livre ao se afastar nem ao fugir, e não pisa a lama nem a água. Num corredor, no chão ou agarrado, não voa. |
| regenera | No começo de cada turno dele, recupera 15% do PV máximo. |
| apavora | Quando a luta começa, quem não é de ferro, do outro lado, testa a coragem contra 28 (3.14); contra o dragão jovem, 29 (20.3). |
| couraça | Não tem fresta: ninguém mira a fresta nele, e o crítico não corta a proteção dele pela metade. |
| sopro | Uma rodada sim, uma não, por 3 de fôlego: um ataque em cada inimigo a até 4 casas, de 1d8 com o valor da categoria do corpo e força fixa de 1,2. Não se apara (conta só a Defesa sem escudo e sem arma), não olha o material da armadura, e ninguém se põe na frente. O tempo e a cobertura valem como num tiro. O bicho sopra quando pega dois ou mais, ou quando não alcança ninguém de outro jeito. |

6.7 **A moral do bicho.** O bicho não fica abalado nem se rende: **luta ou foge.**
Testa 2d20 + bônus de Vontade + a coragem da espécie (+2 com o alfa de pé; +2 se o lado dele tem mais gente de pé; −4 se o outro tem o dobro; +4 da matilha):

| O susto | Contra |
| --- | --- |
| levou a primeira ferida (3.12) | 26 |
| está abaixo de um quarto do PV | 26 |
| viu um golpe terrível num do bando, a 2 casas | 24 |
| metade do lado dele caiu | 26 |
| o alfa caiu ou fugiu | 29 |

Cada susto testa uma vez por luta; o golpe terrível, uma vez em cada rodada em que acontece.

- **Falhou, foge:** sai da luta, e leva um golpe livre de quem o alcança (quem voa, não).
- **Quem não anda não foge.** O bicho que está no chão não testa: o susto fica para quando ele se levantar. O que levou, de costas, o golpe que o pôs no chão não sai: segue na luta. O de perna presa (a ferida grave nas pernas, 3.12) vale como encurralado.
- **Encurralado** (o lado dele não tem saída, ou ele não tem pernas para correr): não foge. Na primeira falha fica encurralado e luta até o fim, com +2 no acerto.
- **O chefe não testa.**
- **Ninguém se rende a um bicho, nem a quem não tem vida:** quem quebraria se rendendo (3.14) foge; sem saída, fica abalado e luta.
- **Quem ficou com o campo não testa a coragem:** sem inimigo de pé, ninguém foge nem se rende. (Vale para gente também.)

6.8 **O grau** é o que o caçador lê. Casa com a categoria do corpo, e fala de **um** bicho contra um homem do mesmo degrau (o conjunto da categoria do bicho).
**O bando pesa mais:** para quem está sozinho, **2 ou 3 juntos valem um grau acima; 4 ou mais, dois graus acima.** Duas corças valem grau E; quatro lobos, grau B.

| Grau | Categoria | O que diz |
| --- | --- | --- |
| F | Comum | presa: sozinha quase nunca derruba um homem armado, mas o golpe de sorte abre ferida |
| E | Comum | perigo de morte para quem está sozinho com peças Comuns |
| D | Incomum | perigo de morte para um homem armado, mesmo com peças Incomuns |
| C | Raro | mata um veterano |
| B | Épico | pede um grupo |
| A | Único | pede um grupo de mestres |
| S | Lendário | calamidade |

6.9 **As espécies** (catorze; cada uma é uma linha do `tabelas_bichos.py`).

| Espécie | Grau | Categoria | Tamanho | Nível | Instinto | O corpo: armas · couro | Traços | Coragem | Anda | Onde vive |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ratazana | F | Comum | pequeno | 3 | Leigo | dente · pelo | matilha | −2 | 3 a 6 | brejo, ruína, caverna |
| corça | F | Comum | médio | 4 | Leigo | casco · pelo | — | −6 | 1 a 2 | floresta, campo |
| javali | E | Comum | médio | 10 | Leigo | presa · pelo | investida | +4 | só | floresta, brejo |
| lobo | D | Incomum | médio | 20 | Iniciante | presa · pelo | matilha | 0 | 3 a 5, com alfa | floresta, serra, campo |
| surucucu | D | Incomum | médio | 25 | Iniciante | dente · escama | bote, veneno | +2 | só | brejo, floresta, ruína |
| urso | D | Incomum | grande | 35 | Treinado | garra, presa · pelo | agarra | +2 | só | floresta, serra, caverna |
| aranha-de-toca | C | Raro | médio | 45 | Iniciante | ferrão · carapaça | veneno | +2 | 2 a 3 | caverna, ruína, floresta |
| pantera | C | Raro | médio | 50 | Mestre | garra, presa · pelo | bote | +4 | só | floresta, serra |
| grifo | C | Raro | grande | 55 | Mestre | garra, presa · pelo | voa | +2 | 1 a 2 | serra |
| trasgo | C | Raro | grande | 55 | Iniciante | garra · pelo | regenera | +2 | só | brejo, caverna, ruína |
| basilisco | B | Épico | grande | 90 | Mestre | presa, cauda · escama | couraça, veneno | +4 | só | ruína, caverna, brejo |
| serpe | B | Épico | enorme | 100 | Treinado | bocarra, cauda · escama | sopro, veneno | chefe | só | serra, ruína |
| hidra | A | Único | enorme | 150 | Mestre | bocarra · escama | regenera, veneno, apavora | chefe | só | brejo, ruína |
| dragão | S | Lendário | enorme | 220 | Lendário | garra, bocarra, cauda · escama | voa, sopro, couraça, apavora | chefe | só | serra, ruína |

Na tabela e no cenário, a aranha-de-toca é `aranha` (o comando aceita os dois nomes).

A ficha que sai da conta, e o que o bicho inteiro rende:

| Espécie | Força · Agilidade · Vigor · Vontade · Percepção | PV | Fôlego | Acerto | Defesa | Golpe (dado × valor) | Despojo |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ratazana | 35 · 70 · 35 · 30 · 55 | 42 | 9 | +2,5 | 30,5 | 1d4 × 1 | 1 de comida, 1 de couro Comum |
| corça | 45 · 70 · 45 · 30 · 70 | 91 | 10 | +2,75 | 28,5 | 1d4 × 1 | 6 de comida, 2 de couro Comum, 1 de osso Comum |
| javali | 70 · 50 · 100 · 50 · 45 | 202 | 16 | +3 | 27,5 | 1d6 × 1 | 6 de comida, 2 de couro Comum, 2 de osso Comum |
| lobo | 60 · 75 · 40 · 40 · 70 | 85 | 10 | +9,25 | 33,5 | 1d6 × 3 | 3 de comida, 2 de couro Incomum, 1 de osso Incomum |
| surucucu | 60 · 90 · 60 · 40 · 70 | 126 | 12 | +9,75 | 31,5 | 1d4 × 3 | 2 de comida, 2 de couro Incomum, 1 de osso Incomum |
| urso | 100 · 50 · 80 · 50 · 50 | 252 | 14 | +11,75 | 31,5 | 1d8 × 3 · 1d6 × 3 | 10 de comida, 4 de couro Incomum, 2 de osso Incomum |
| aranha-de-toca | 50 · 80 · 40 · 40 · 60 | 91 | 10 | +13,25 | 33 | 1d6 × 9 | 1 de couro Raro, 1 de osso Raro |
| pantera | 100 · 95 · 100 · 50 · 80 | 212 | 16 | +18,75 | 40,5 | 1d8 × 9 · 1d6 × 9 | 4 de comida, 2 de couro Raro, 1 de osso Raro |
| grifo | 95 · 85 · 85 · 55 · 90 | 274 | 14 | +18,25 | 38 | 1d8 × 9 · 1d6 × 9 | 6 de comida, 2 de couro Raro, 2 de osso Raro |
| trasgo | 80 · 45 · 105 · 50 · 40 | 334 | 16 | +13 | 34 | 1d8 × 9 | 3 de couro Raro, 3 de osso Raro |
| basilisco | 100 · 65 · 100 · 60 · 60 | 333 | 16 | +22 | 38 | 1d6 × 27 · 1d10 × 27 | 5 de couro Raro, 4 de osso Raro |
| serpe | 85 · 60 · 75 · 70 · 70 | 437 | 13 | +19,5 | 35 | 1d12 × 27 · 1d10 × 27 · sopro 1d8 × 27 | 12 de comida, 6 de couro Raro, 5 de osso Raro e **um núcleo Épico** |
| hidra | 120 · 55 · 110 · 80 · 70 | 642 | 17 | +26,25 | 39,5 | 1d12 × 81 | 8 de couro Raro, 6 de osso Raro e **um núcleo Único** |
| dragão | 180 · 70 · 240 · 100 · 90 | 1.337 | 30 | +34,25 | 45,5 | 1d8, 1d12, 1d10 × 243 · sopro 1d8 × 243 | 12 de couro Raro, 10 de osso Raro e **um núcleo Lendário** |

6.10 **O bando.** Quantos andam juntos sai do acaso do mundo, entre os dois números da espécie. No bando de alfa (o lobo), o primeiro é o líder: caído ou fugido ele, os outros testam a coragem contra 29.

6.11 **O despojo** sai da tabela: de cada bem, **de metade (arredondada para cima) ao inteiro**, pelo acaso do mundo. A matéria tem a categoria do bicho, até o Raro; do Épico para cima, o corpo rende matéria Rara.
**Só o chefe dá núcleo:** sempre um, da categoria dele. O núcleo é item do Livro de Itens (2.1; tipo `nucleo`), com a espécie de que veio, e nasce por evento, com dono ou com lugar. Não se veste, não gasta e não se vende em loja. (com a variedade: o corpo Épico ou maior pode dar núcleo mesmo sem ser chefe, e o núcleo tem vontade, se estuda, se vende a interessado e se dá a um lugar, cap. 50)
Rende despojo o bicho que ficou no campo de quem venceu, morto ou caído. O que fugiu não rende. Tirar o bicho da contagem do ermo e pôr o despojo na carga é ato da caça, por evento.

6.12 **A ameaça** é a frase que o caçador lê **antes** da luta (`bichos.ameaca`). Diz: o grau e o que ele quer dizer; a categoria; o tamanho e o que ele muda; quantos são; o corpo; cada traço, com os números; o que se sabe da espécie; se foge ou se é chefe; e a conta da regra de ouro. Com a categoria da arma e da armadura de quem lê, a conta já vem feita.
Da espécie que anda em bando, avisa que o grau é o de um só, quanto vale o bando (6.8), quantos batem num homem por rodada e o que o corredor muda. Do bicho pequeno, avisa que o traço dele não derruba nem agarra gente.

6.13 **No cenário da luta** (`luta.py nova`, `ato.py luta nova`), um bicho é `{"nome": "lobo 1", "nivel": 0, "bicho": "lobo"}`: a espécie inteira sai da tabela. O Mestre monta o bicho fora do comum com `bichos.bicho(espécie, tamanho=..., cat=..., tracos=[...])`.
O bicho não tem ficha no mundo: a luta que volta ao estado (5.9) não o grava, e a contagem do ermo não muda sozinha.
Na `MESA.md` (`bichos.mesa`), cada espécie contada no lugar do personagem ou num vizinho aparece uma vez, com o resumo dela: sem a contagem e sem os chefes.
No registro da luta, o golpe que cai nos braços ou nas pernas de um bicho é dito "patas da frente" e "patas de trás"; a regra é a mesma (3.4).

6.14 **Medido** (`python3 provas.py`, 600 lutas por meta; o bloco OS BICHOS: 26 de 26). (Desde a fase 1b, com a escada do medo, os números andaram alguns pontos, e as 26 passam: a saída de agora em `dados/provas_saida.txt`.)

| O que se mede | Meta | Medido |
| --- | --- | --- |
| um nível 50, tudo Raro, contra a pantera (Rara, média, sozinha) | 40 a 60% | 46% |
| o mesmo homem com a arma uma categoria acima vence; com uma abaixo, perde | 80% ou mais | 88% e 91% |
| quatro lobos contra um nível 30 de conjunto Incomum: em campo aberto, e num corredor de um | 10 a 35%; 20 pontos a mais | 15% e 69% |
| a serpe contra quatro de nível 60: de conjunto Raro, e de conjunto Épico | 5 a 30%; 55 a 90% | 22% e 64% |
| o tamanho (pequeno, médio, grande, enorme): PV · alcance · quantos batem nele | para o lado certo | 100, 168, 252, 420 · 1, 1, 2, 3 casas · 2, 4, 6, 8 |
| cada traço, com ele e sem ele | 8 pontos ou mais | de 10 (agarra) a 31 (veneno, regenera) |
| o bicho comum ferido foge das lutas que perde | 30% ou mais | 31% |
| o encurralado e o chefe fogem; alguém se rende a um bicho | nunca | 0, 0 e 0 vezes |
| o bicho no chão ou de perna presa foge | nunca | 0 de 720 fugas (o golpe pelas costas segurou 26) |
| a luta de um contra um bicho do mesmo degrau (mediana) | 3 a 9 rodadas | de 3 a 5 |

Em B4, o conjunto Épico é o de gente gerada: no nível 60 a Vontade sustenta duas peças Épicas (2.9), e a armadura dorme. Com Vontade 80, os quatro vencem a serpe em 100%.
**A régua** (`bichos.py mede ESPECIE NIVEL CATEGORIA`) mede qualquer encontro em lutas de ensaio, sem guardar nada. O que ela mostra: na mesma categoria, o bicho sozinho de grau D ou C é moeda no ar, e o bando mata; com o conjunto uma categoria acima, o homem vence quase sempre; do grau B para cima, um homem só não basta.
**O teste de estresse** (`python3 estresse.py 1500`): 1.500 lutas ao acaso, 729 com bichos misturados, nenhum erro e nenhum invariante quebrado.

---

## 7. O ofício (etapa 2)

Os números moram no `tabelas_oficio.py`; as provas, no `provas_oficio.py`. O comando é o `oficio.py`. Tudo entra por evento, e a prata só muda de mão. Quem está fora (5.12) não trabalha na bancada.

7.1 **A oficina.** Forjar, consertar e ajustar pedem uma oficina no lugar (`lugar.oficina`, de 0 a 4). Lugar sem o campo não tem oficina. O nível soma no teste.

| Nível | Oficina | Soma no teste | O ferreiro do lugar conserta (pago) até |
| --- | --- | --- | --- |
| 0 | bancada | 0 | Incomum |
| 1 | forja de vila | +1 | Raro |
| 2 | forja de cidade | +2 | Épico |
| 3 | grande forja | +3 | Único |
| 4 | forja mestra | +4 | Lendário |

7.2 **A bancada.** Bloco de bancada é bloco **pesado**: um bloco de forjar, de consertar, de ajustar ou de jornal. Cada um soma 1 ao treino do ofício.
Há dois ofícios de bancada: **forja** (armas, malha, placa, escudos) e **couro** (a armadura de couro). Cada um tem a sua maestria.

7.3 **Forjar: a LEI DO VALOR EM QUATRO PARTES** (o jogador, no Dia 310: "matéria, técnica, acaso e um quarto que não lembro"; "até a Sorte que eu upava contava"; o quarto é o PROCESSO).
Na **forja** e no **couro**, a categoria não se escolhe: escolhe-se a peça e o que entra nela. A obra rola **quatro dados, um por parte**, cada um **1d20 que rola de novo no 20 e soma**.
Cada parte tem a sua soma; o **TOTAL** é a soma das quatro; a peça sai na **maior categoria cuja CD ele alcança**, até o teto.

| A parte | Os atributos | O que mais soma |
| --- | --- | --- |
| **MATÉRIA** | Percepção e Inteligência | a mão · a matéria (Comum 0, Incomum +20, Rara +40) · o núcleo (Épico +20, Único +40, Lendário +60, por cima da matéria Rara) · a receita (+2) |
| **PROCESSO** | Vigor e Sabedoria (com núcleo, **Afinidade** e Sabedoria: o núcleo se acorda) | a mão · a oficina (0 a 4) · o fogo (+2) |
| **TÉCNICA** | Força e Agilidade (no couro, a Agilidade em dobro) | a mão · o martelo de forja e a tenaz (7.14) · a bigorna (+2) · os nós da árvore · o dom · a pena do corpo |
| **ACASO** | a Sorte, em dobro | a mão · o ajudante (+2) |
| ou **PACIÊNCIA** | a Vontade, em dobro | a mão · o ajudante (+2) |

| A obra (o que entra) | Blocos de bancada | A MATÉRIA soma | O teto |
| --- | --- | --- | --- |
| matéria Comum | 1 | 0 | Incomum (sem a mão de Treinado: Comum) |
| matéria Incomum | 3 | +20 | Rara (sem a mão de Treinado: Incomum) |
| matéria Rara | 9 | +40 | Rara |
| matéria Rara e núcleo Épico | 27 | +60 | Épica (com a ferramenta Lendária: Única) |
| matéria Rara e núcleo Único | 81 | +80 | Única (com a ferramenta Lendária: Lendária) |
| matéria Rara e núcleo Lendário | 243 | +100 | Lendária |

- **O bônus de um atributo na obra:** 5 com 50, e mais 1 a cada 5 pontos (40 = +3, 60 = +7, 75 = +10, 100 = +15). É o atributo de **agora**: o do nascimento, o da subida e o do uso, tudo conta.
  Dez pontos a mais num atributo valem +2 no total; na Sorte e na Vontade, +4. É régua da obra: a chave do peso (37.1) não mexe nela.
- **A mão** (0, 2, 4, 6, 8) soma em **cada uma** das quatro partes.
- **O preparo e o dom** seguem com a tampa de hoje: os dois juntos, até +8. O dom que a pessoa ainda não viu entra só no total; a mesa não o mostra até ele decidir uma obra.
- **O povo** que dá alguma coisa na obra (`povos.mod(p, 'obra', ...)`) soma na Matéria, no Processo e na Técnica, dito na mesa: na obra de metal, o anão soma 4 em cada parte de trabalho (19.1).
- **A peça sai na MAIOR categoria cuja CD o total alcança**, até o teto: **Comum 80 · Incomum 120 · Rara 160 · Épica 204 · Única 260 · Lendária 324**. **Abaixo de 80, a matéria se perde**, e o núcleo junto. Os quatro dados somam 44 em média.
- **O teto.** Com núcleo, a categoria dele. Sem núcleo, uma acima da matéria e nunca acima da Rara: **a Rara não nasce de matéria Comum**, e nada passa da Rara sem núcleo. O total que passa da CD do teto não sobe a peça. (com a variedade: a matéria de nome leva a obra até a categoria dela, sem núcleo; acima disso pede núcleo no fogo. Da Épica à Lendária a porta é matéria de nome da categoria ou núcleo, e só a Mítica exige núcleo, cap. 50)
- **O TETO DA LENDÁRIA: o dado conta sempre.** Nenhuma obra Lendária passa de **90%** de chance nos quatro dados, seja de quem for (`tabelas_oficio.LENDARIA_ATE`). Na obra que pode sair Lendária, a soma conta até **+296** (os quatro dados têm de dar **28** ou mais); com o capricho, até **+292** (**32** ou mais).
  O que passa disso **não conta**: sai da TÉCNICA, numa parcela com nome ("o teto da Lendária −8"), e a mesa diz quanto, antes ("do que ele soma (+304), 8 não contam nesta obra") e depois de rolar. O dom que a pessoa ainda não viu também não passa dele.
  O melhor ferreiro humano das metas (tudo em 100, ferramentas Lendárias) soma +292 e não perde nada (81%; 89% com o capricho). Quem o teto morde é o anão no topo: +301, e +304 com todos os atributos em 100 (sem o teto, de 95 a 97%; com o capricho, 98 a 99%): fica em **89%**, com o capricho ou sem ele.
  As outras categorias não têm teto de chance. As únicas que agem **depois** dos dados (a peça rubra, 33.14: a Última Martelada, o Ferro com Sede) agem por cima dele: a mesa diz à parte de quanto para quanto elas levam a chance.
- **A porta do degrau.** Subir acima da matéria pede **mão de Treinado** no ofício: o Leigo e o Iniciante fazem o que a matéria dá ("o aprendiz faz o que a matéria dá; a mão de oficial já faz a peça subir"). A mesa da oficina (`oficio.py ver`) diz o teto de quem a lê: a quem não tem a mão de Treinado, "a da matéria: subir uma pede a mão de Treinado"; a quem tem, "uma acima da matéria e nunca acima do Raro".
- **O preparo** compara o alcance com a categoria da OBRA (a da matéria; do Épico para cima, a do núcleo), como antes.
- **O tempo** são 3^k blocos pela categoria da obra; a peça que sai acima ou abaixo não muda o tempo. A Lendária custa 243 blocos (uns 70 dias) e um núcleo Lendário por tentativa.
- **A mão que a obra pede** (Iniciante na Rara, Treinado na Épica, Mestre na Única, Lendário na Lendária) segue como conselho, não tranca.
- **O núcleo** é item do Livro de Itens (tipo `nucleo`), da categoria da obra, na mão de quem forja; um núcleo só entra numa obra por vez, e se gasta em qualquer saída. (com a variedade: assentado a frio ou na mão, ele não se gasta, cap. 50)
- **O encanto** (o foco e o amuleto, na mesa de runas), a alquimia, a gravação e o ajuste seguem com a categoria escolhida e o **teste de passar**: 2d20 + maestria + Afinidade ÷ 10 + a bancada + o preparo, contra 28 + 6 por categoria (7.6, a tabela de baixo); no ajuste, o atributo é a média dos dois da TÉCNICA do ofício (7.11).

**As escolhas de quem forja** (ditas ao abrir a obra, guardadas nela: `oficio.py forjar ... quarto=paciencia capricho=tecnica`):
- **O quarto dado:** `quarto=acaso` (o padrão): a Sorte; o 20 dele vale **dois** efeitos. `quarto=paciencia`: a Vontade; o dado dela **não explode**, e nem o 1 nem o 20 pesam; a obra leva **metade a mais** dos blocos.
- **O capricho:** `capricho=materia|processo|tecnica|acaso` (ou `paciencia`, se é ela o quarto dado): essa parte rola **duas vezes e fica a melhor**; mais metade dos blocos.
- A metade arredonda para cima e é no mínimo 1 bloco; as duas somam (a obra Incomum: 3 blocos, 5 com uma, 7 com as duas; a de núcleo Épico: 27, 41, 55).
- O ferreiro do mundo, o rival e a obra aberta antes desta regra ficam no acaso, sem capricho. O encanto, a alquimia, a gravação, a runa e o ajuste não têm as escolhas: seguem no teste de passar.

**O que a mesa mostra** (`oficio.py pede PEÇA CAT`, antes; `forjar`, depois). Antes: as quatro partes, com cada parcela; o total e as CDs; a chance de cada categoria; **o que mais paga** (o que dez pontos a mais em cada atributo fariam na chance de hoje); a régua da faixa; as escolhas, com a chance e os blocos de cada uma. Depois: uma linha por parte (o dado, o que soma, a palavra: *falhou feio, fraca, firme, boa, brilhou*) e o total:

```
#1 Aldric, forjar tenaz Incomum: quatro partes, um dado em cada
  MATÉRIA   20+7 +36 = 63: BRILHOU
  PROCESSO  14 +20 = 34: boa
  TÉCNICA   15 +24 = 39: boa
  ACASO     14 +8 = 22: boa
  TOTAL     63 + 34 + 39 + 22 = 158
```

**A obra treina quem forja** (o uso, 32.5): cada parte treina, uma vez por obra fechada, o **menor** dos dois atributos dela; o acaso, a Sorte; a paciência, a Vontade. O ferreiro que fecha uma obra por dia, um ano, na mesma mão e na mesma oficina, soma +10 no total só pelo que treinou: na prova (AT2, a mão e a oficina de começo, sem ferramenta), a obra de matéria Incomum passa de 14 a 32% de Incomum.

**Medido** (a conta exata; `python3 provas_oficio.py`, as metas Q1):

| Quem forja | A obra | O que se soma aos quatro dados | O que sai |
| --- | --- | --- | --- |
| um Iniciante sem nada (tudo em 50) | matéria Comum | +49 | Comum 84% · perde 16% |
| o recém-nascido do berço da forja, como o `cria.py` o faz nascer (Iniciante, forja de vila; a receita só até a Comum, o fogo e a bigorna da vila até a Incomum; sem martelo de forja nem tenaz) | matéria Comum | +60 | Comum 98% · perde 2% |
| o mesmo | matéria Incomum | +78 | Incomum 54% · Comum 46% (antes, Incomum 28%) |
| o mesmo | matéria Rara | +94 | Incomum 84% · Rara 8% · Comum 8% |
| o mesmo, aparelhado (com o martelo de forja e a tenaz Comuns e a receita da Incomum: o perfil do contrato) | matéria Incomum | +82 | Incomum 66% · Comum 34% (antes, 43%); só com as duas ferramentas, +80 e 60% |
| o Ferord do Dia 310 | matéria Incomum | +85 | Incomum 71% · Comum 26% · Rara 4% (antes, 34% de Incomum) |
| o Treinado de build, equipado | matéria Incomum | +108 | Incomum 71% · Rara 27% |
| o mesmo | matéria Rara | +128 | Rara 81% |
| o Mestre do mundo | núcleo Épico | +152 | Épica 27% · Rara 71% |
| o Mestre de build | núcleo Épico | +174 | Épica 85% |
| o Mestre tardio, ferramentas Épicas | núcleo Único | +214 | Única 43% |
| o Lendário de build, ferramentas Únicas | núcleo Lendário | +263 | Lendária 13% |
| o melhor possível (tudo em 100, ferramentas Lendárias) | núcleo Lendário | +292 | Lendária 81% |
| o melhor anão possível (o mesmo, com o povo: +301; com todos os atributos em 100, +304) | núcleo Lendário | +296 (o teto da Lendária: o resto não conta) | Lendária 89% (sem o teto, 95 a 97%) |

A escada em dias (o robô com a matéria, o núcleo e as ferramentas do degrau, e os atributos de quem o contrato põe nele): Rara no Dia 17, Épica no Dia 51, Única no Dia 154, a primeira obra Lendária no Dia 356: as janelas de antes ficam.
Quem só tem a bancada (os atributos do berço, os do nível e os do uso) faz a Rara perto do Dia 20 e a Épica perto do Dia 66; a Única, só parte das vidas. É aí que a build e o treino contam.

**A FAIXA: os efeitos saem de quanto faltou para a CD de cima** (a parte 2, fase 1a; o contrato: `projeto/etapa_efeitos/DESENHO.md`, seção 5; a pergunta 1 ficou sem resposta, e vale a régua recomendada, a (a): a (b), ao pé da letra do exemplo, fica escrita ao lado no `tabelas_oficio.py`). A categoria sai como acima, e **nada aqui muda a chance dela**. Depois olha-se quanto faltou para a CD da categoria de cima: quanto mais perto dela, sem passar, mais efeitos. Passou, é a categoria de cima.

| Faltou para a CD de cima | Efeitos da faixa | À mesa |
| --- | --- | --- |
| 26 ou mais | 0 | o terço de baixo |
| 14 a 25 | 1 | o terço do meio |
| 9 a 13 | 2 | o terço de cima |
| 4 a 8 | 3 | colada |
| 1 a 3 | 4 | no fio |

| Faixa | 0 efeito | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Comum (80 a 119) | 80–94 | 95–106 | 107–111 | 112–116 | 117–119 |
| Incomum (120 a 159) | 120–134 | 135–146 | 147–151 | 152–156 | 157–159 |
| Rara (160 a 203) | 160–178 | 179–190 | 191–195 | 196–200 | 201–203 |
| Épica (204 a 259) | 204–234 | 235–246 | 247–251 | 252–256 | 257–259 |
| Única (260 a 323) | 260–298 | 299–310 | 311–315 | 316–320 | 321–323 |
| Lendária (324 a 389) | 324–364 | 365–376 | 377 em diante (sempre no teto: para em 2) | — | — |

- **No teto, a régua para em 2.** Na categoria do teto da obra (a de cima está trancada: a matéria sem núcleo, a porta do degrau, o núcleo, a Lendária), faltou 26 ou mais dá 0; de 14 a 25, 1; 13 ou menos, 2; e **passar da CD trancada dá 2**. A colada e o fio só existem onde a CD de cima pode ser alcançada: são o prêmio de quem arrisca passar. Tirar mais no dado nunca dá menos efeito (o banco conferiu 11.196 totais).
- **O prumo** (7.14) tira do que falta 1, 3, 5, 7 ou 9 (com prumo 1 a 5).
- **Os efeitos da obra = os da faixa + 1 por cada 20 dos dados (o que abre e os da cadeia; 2 no do acaso) + o quase (7.14) + a fagulha (7.14) − 1, se UM dado abriu em 1, até o TETO DE EFEITOS** da categoria em que a peça sai: **Comum 2 · Incomum e Rara 4 · Épica e Única 5 · Lendária e Mítica 6 · Primordial 7** ("a Comum leva 2; a Incomum e a Rara, 4; e daí +1 a cada duas categorias").
- **O CHEIO.** O que passa do teto de efeitos não se perde: cada efeito a mais enche UM efeito de número com o número da categoria de cima (um cheio por efeito; só nos de número; sem efeito de número para encher, a sobra se perde). O efeito do molde de mestre, se é de número, também pode levar cheio (leva o primeiro). A peça cheia empata no efeito com a magra de cima e nunca passa: a categoria segue mandando (×3).
- **Fora do teto de efeitos, no máximo dois:** a obra-prima no teto (7.6) e o molde de mestre (7.14).
- **A peça nasce guardando** os efeitos por escolher, os cheios por escolher, o teto de efeitos dela (gravado ao nascer) e, com a ferramenta do sinete, o sinete de quem a forjou. A peça de antes desta regra (sem o teto gravado) usa o da categoria; nenhuma ganha efeito para trás. **Na ferramenta, o cheio que não tem efeito de número onde cair se perde já ao nascer** (o prumo e a têmpera são os de número: a Comum não tem nenhum; a Incomum e a Rara, só o prumo; com o degrau emprestado, mais um da força de cima), e o remate diz a sobra que se perde ("2 efeitos por escolher (o teto da Comum: 2); a sobra de 2 cheios se perde: não há efeito de número onde cair numa ferramenta Comum"). Depois de nascer, **o cheio não se perde calado** (7.16).
- **O gravador** só deixa a peça sair de um evento dentro da regra: os efeitos escolhidos e os por escolher até o teto dela, os cheios até os por escolher, o cheio só com um cheio por escolher e só em efeito de número, a porta pela força, o degrau em peça de até 3 efeitos, um apelão de regra por peça.
- **A REGRA DA FASE 1a: só a FERRAMENTA escolhe os efeitos agora** (7.16). A faixa vale para toda obra, mas a arma, a armadura, o escudo e o resto guardam os seus (os efeitos e os cheios por escolher) até o catálogo de luta chegar, na próxima fase; a mesa diz "efeitos por escolher: N (o catálogo de luta chega na próxima fase)". Nada da luta muda. **Da fase 1b**, as peças de luta escolhem do catálogo do capítulo 28 (7.16), e a mesa diz "Efeitos por escolher: N (cheios: C) (`oficio.py efeito ID` mostra o que cabe)".
- **O remate diz a faixa**, assim: "a peça sai Incomum; faltaram 2 para a Rara (160): no fio, 4 da faixa, 1 dos 20 = 5: 4 efeitos por escolher (o teto da Incomum: 4), e 1 cheio". O `oficio.py pede ...` mostra, antes de abrir a obra, a régua de cada faixa até o teto (com a fagulha e o quase, se a ferramenta os tem), os efeitos por obra, a obra com efeito e a peça colada; na obra de uma ferramenta, conta só o cheio que ela guarda. Com uma única que mexe nos dados (33.14), a obra pára antes: a PEÇA RUBRA.

**A faixa, medida** (a conta exata dos quatro dados; `python3 provas_oficio.py faixa`). Ferord com o jogo de forja Incomum e afinado: os quatro dados **+68 na matéria Comum, +88 na Incomum** (a obra da tenaz). % por obra; cheios por 100 obras.

| Ferord, matéria Comum (teto Incomum) | chance | 0 efeito | 1 | 2 | 3 | 4 | 5+ | cheios |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Comum | 72,4% | 16,0 | 22,5 | 34,0 | · | · | · | 28,4 |
| Incomum (no teto) | 27,3% | 12,8 | 6,0 | 4,7 | 1,8 | 1,0 | 1,0 | 0,9 |

| Ferord, a tenaz: matéria Incomum (teto Rara) | chance | 0 efeito | 1 | 2 | 3 | 4 | 5+ | cheios |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Comum | 18,7% | 1,1 | 2,5 | 15,1 | · | · | · | 14,7 |
| Incomum | 76,6% | 41,2 | 20,2 | 6,6 | 4,1 | 4,5 | · | 2,2 |
| Rara (no teto) | 4,6% | 0,1 | 1,9 | 1,0 | 0,5 | 0,9 | 0,3 | 0,6 |

- Na matéria Comum: 1,20 efeito por obra, obra com efeito 71%. Na tenaz: 1,07 efeito por obra, obra com efeito 58%; a Incomum de 3 ou 4 efeitos em 8,6% das obras. A Incomum típica segue saindo sem efeito (41 das 77).
- Os outros (efeitos por obra · obra com efeito): um Iniciante sem nada (+49, a porta) 0,65 · 42%; um Mestre com matéria Rara (+120) 1,32 · 56%; o Mestre do mundo com núcleo Épico (+152) 1,42 · 70%; o Lendário de build com núcleo Lendário (+268) 1,54 · 70%. Abaixo da mão: o Mestre com matéria Comum tira 0,94 vez os efeitos da obra de núcleo dele; o Lendário, 1,35 vez.
- O motor é conferido contra a mesma regra escrita à parte, de outro jeito, no banco (B2), com e sem as escolhas e as ferramentas.

7.4 **A matéria de cada peça** (na categoria da obra; do Épico para cima, matéria Rara):

| Peça | Matéria |
| --- | --- |
| adaga | 1 de metal |
| espada, maça | 3 de metal |
| machado | 2 de metal, 1 de madeira |
| martelo | 3 de metal, 1 de madeira |
| lança | 1 de metal, 2 de madeira |
| montante | 5 de metal |
| alabarda | 3 de metal, 2 de madeira |
| malho | 4 de metal, 1 de madeira |
| arco | 3 de madeira |
| besta | 3 de madeira, 1 de metal |
| escudo | 2 de madeira, 1 de metal |
| armadura de couro (corpo · elmo) | 4 · 1 de couro |
| armadura de malha (corpo · elmo) | 4 · 1 de metal |
| armadura de placa (corpo · elmo) | 8 · 2 de metal |

A armadura gasta por parte coberta: tronco 2, braços 1, pernas 1, cabeça 1 (a placa, o dobro).
É por esta mesma tabela que a arma e o escudo valem na loja: pelas unidades de matéria que levam (8.8).

7.5 **A obra fica aberta.** A matéria sai da carga e entra na obra **quando ela abre**. Os blocos somam de um dia para o outro; a obra mora no estado e sobrevive a fechar o turno.
O ato de trabalhar para quando o corpo cruza um limiar (5.6). O teste só sai quando os blocos fecham. Trabalha-se na oficina onde a obra abriu.
**Largar a obra:** com zero blocos, a matéria volta; com um bloco ou mais, a matéria se perde. O núcleo fica com o dono: só o teste o gasta.
**Depois dos dados é outra coisa:** a obra que uma única do ofício parou com os dados já na mesa (a PEÇA RUBRA, 33.14) **já aconteceu**, e quem a larga **perde a matéria e o núcleo**, esteja o núcleo na mão de quem estiver. A ajuda do `oficio.py` e a mesa da peça rubra dizem isso antes ("LARGAR AGORA (...) não devolve nada: os dados já caíram, a obra aconteceu, e a matéria e o núcleo se perdem com ela."). Ela fecha-se onde está, como se trabalha nela: de outro lugar, o `fecha` recusa, e só resta largá-la. A leva e a gravação que pararam com o dado que **falhou** guardado fecham como ele mandou: largá-las é fechá-las.
A obra de quem morreu se desfaz na hora (5.11): a matéria se perde, e o núcleo que estava nela cai solto com o resto do que era dele.

7.6 **Os dados especiais e a falha.**
**Na forja e no couro (a Lei do Valor)**, contam os dados que abrem em 1 e em 20; o da paciência não conta para nada disto:

| Os dados | O que fazem |
| --- | --- |
| cada 20 (o que abre e os da cadeia) | **+1 efeito**; no dado do **ACASO, +2** |
| um dado abrindo em 1 | **um efeito a menos** (nunca abaixo de zero); a categoria fica |
| dois abrindo em 1 | a peça cai **uma categoria**; a Comum sai **tosca** (metade da durabilidade); a faixa fica |
| três ou mais abrindo em 1 | a matéria e o núcleo **se perdem** (a ferramenta Épica segura: Comum, tosca, sem efeito) |
| dois ou mais abrindo em 20 | **OBRA-PRIMA**: sobe uma categoria, se o teto deixa; no teto, +1 efeito, que pode passar do teto de efeitos |
| dois em 1 e dois em 20 na mesma obra | um apaga o outro: a categoria é a do total |
| o total abaixo de 80 | a matéria e o núcleo se perdem (a ferramenta Rara segura até 8 abaixo: Comum, tosca, sem efeito) |

Um 20, em pelo menos um dos quatro dados, sai em 19% das obras; dois em 1, em 1,4%; três em 1, em 1 a cada 2.000.

**No encanto** (o foco e o amuleto), com a categoria escolhida:

| O teste | O que sai |
| --- | --- |
| passa | a peça, na categoria da obra |
| falha por 1 a 4 | a peça **uma categoria abaixo** (o núcleo se gasta nela). O Comum sai **tosco**: Comum, com metade da durabilidade |
| falha por 5 ou mais | nada: **a matéria some, e o núcleo sai do Livro de Itens** |

7.7 **A peça nasce no Livro de Itens** por evento, com o dono (quem forjou), `feito_por`, o dia, e a primeira linha da história dela (quem, onde, com que núcleo).

7.8 **O preparo** é ganho no mundo. São quatro, **+2 cada um, até +8**: a **receita** e o **ajudante** (da pessoa), o **fogo** e a **bigorna** (do lugar).
Cada preparo tem **alcance**: a categoria mais alta a que ele serve. Só soma na obra que ele alcança: a receita Comum não ajuda numa peça Rara.
Nesta etapa o preparo é uma marca; o Mestre o registra quando ele é ganho em cena (`oficio.py preparo fogo Raro "como foi"`).
Sugestão para quem gera o mundo (não é regra): o fogo e a bigorna de uma forja de vila alcançam o Incomum; os de cidade, o Raro; os da grande forja, o Épico; os da forja mestra, o Único. O alcance Lendário só se ganha em cena.

7.9 **A maestria do ofício** sobe por blocos de bancada, como a das armas sobe por blocos de treino:

| Grau | Blocos de bancada | E um feito |
| --- | --- | --- |
| Iniciante | 50 | |
| Treinado | 150 | |
| Mestre | 375 | uma obra Épica (ou melhor) nascida da sua mão |
| Lendário | 1.000 | uma obra Única (ou melhor) nascida da sua mão |

A peça que sai uma categoria abaixo conta como obra da categoria em que saiu.

7.10 **Consertar** devolve durabilidade a uma peça sua. Não tem teste. (com a variedade: a peça de matéria de nome passa de três quartos só com 1 da matéria dela, cap. 50)
- **Você, na bancada:** 5 pontos por bloco (com o REMENDO de uma ferramenta em uso, 8: 7.14), e 1 de matéria principal da peça (metal, couro ou madeira, na categoria dela; Rara, do Épico para cima) a cada 10 pontos ou parte. Pede a mão que a categoria pede (7.3).
- **Pago ao ferreiro do lugar:** **2% do preço da peça por ponto**, em prata inteira (arredonda para cima: um ponto de uma peça Comum custa 1 de prata), que vai para o estoque do lugar; um bloco de espera a cada 10 pontos ou parte, **por peça** (mandar consertar quatro peças leva quatro blocos). A oficina conserta até a categoria do nível dela mais um (7.1). O preço da peça segue o tamanho dela (8.8): a armadura, o que cobre (consertar um elmo custa um quarto); a arma, a matéria que leva (consertar uma adaga custa um terço; um montante, cinco terços).

| Categoria | Preço de tabela (a espada, o escudo, a armadura inteira) | Conserto pago, por ponto | 10 pontos |
| --- | --- | --- | --- |
| Comum | 30 | 0,6 | 6 |
| Incomum | 180 | 3,6 | 36 |
| Raro | 1.080 | 21,6 | 216 |
| Épico | 6.480 | 129,6 | 1.296 |
| Único | 38.880 | 777,6 | 7.776 |
| Lendário | 233.280 | 4.665,6 | 46.656 |

7.11 **Ajustar (sob medida, 2.8)** grava um dono numa peça. Quem vai usar tem de estar ali; a peça é dele ou de quem ajusta.
- **O grau** sai da mão de quem ajusta: Iniciante 1, Treinado 2, Mestre 3, Lendário 4. Leigo não ajusta.
- **Custa** um bloco de bancada por degrau da categoria (Comum 1 ... Lendário 6) e, no fim, um teste de passar: 2d20 + a mão + **a média dos dois atributos da TÉCNICA do ofício ÷ 10** (na forja, a Força e a Agilidade; no couro, a Agilidade) + a bancada + o preparo + as ferramentas, contra **22 + 6 por categoria**. Com a MÃO DE MEDIDA de uma ferramenta em uso (7.14), a metade dos blocos (para cima) e +2 no teste.
- Passou: o nome e o grau ficam gravados (e apagam o ajuste antigo). Falhou por 1 a 4: fica como estava. Falhou por 5 ou mais: a peça perde 5 de durabilidade.

7.12 **O jornal.** Servir na bancada da oficina do lugar (o conserto miúdo do povo). O bloco conta como bancada.
- **A oficina paga pelo que a mão vale:** de Iniciante, o salário de aprendiz; de Treinado, o de oficial; de Mestre para cima, o de mestre (5.4). Nunca menos que o grau de ofício que a pessoa já tem.
- **A paga segue a jornada** (5.4): 2 blocos pagos por dia, contados junto com o `ato.py trabalhar`. Passado isso, o bloco é só bancada: treina, e não paga. **Sem prata na oficina, para o personagem:** cama e comida, ou a recusa antes do bloco (44.6).

### Quanto se acerta no teste de passar (o encanto, a alquimia)

A conta exata do dado. A tabela serve ao encanto e à alquimia; a forja e o couro têm a tabela da 7.3.

| Quem, onde | Comum | Incomum | Raro | Épico | Único | Lendário |
| --- | --- | --- | --- | --- | --- | --- |
| Leigo, forja de vila, sem preparo, Afinidade 50 | 48% | 26% | 12% | 5% | 3% | 1% |
| Iniciante, forja de vila, preparo inteiro até o Comum, Afinidade 50 | 86% | 32% | 15% | 7% | 4% | 2% |
| Treinado, forja de cidade, preparo inteiro até o Raro, Afinidade 50 | 93% | 77% | 52% | 10% | 5% | 3% |
| Mestre, grande forja, preparo inteiro até o Único, Afinidade 60 | 98% | 89% | 70% | 44% | 23% | 4% |
| Lendário, forja mestra, preparo inteiro, Afinidade 60 | 100% | 95% | 80% | 57% | 32% | 15% |
| Lendário, forja mestra, preparo inteiro, Afinidade 100 | 100% | 99% | 91% | 74% | 48% | 26% |

**Como ler:** cada grau de maestria vale 2 pontos; a oficina, até 4; o preparo, até 8. O dado pesa mais que tudo isso. Do Épico para cima, mesmo o melhor ferreiro perde núcleos: é para doer.

7.13 **Medido** (`python3 provas_oficio.py`; 56 de 56. A prova da Lendária julga duas coisas: o dia em que a primeira obra fecha, e a peça rara de propósito, que nasce em pelo menos uma e em menos da metade das vidas. Os números da tabela vêm de 30 a 50 vidas do robô, uma rodada de 300). O dado é o de verdade, e a medida muda de uma rodada para outra. **Uma rodada nova pode sair um pouco fora do que se viu; o que não pode é sair da meta.** O robô ferreiro vive de verdade: dorme na cama e paga uma noite por dia, come e paga, vive do jornal, faz 3,5 blocos de bancada por dia. Sobe um degrau de cada vez, e só abre a obra quando tem a mão que ela pede.
**Com que a escada vale:** na forja mestra (+4), com os quatro preparos (+8) desde o Dia 1, e com matéria e núcleo novos a cada obra; **desde a Lei do Valor (Dia 34 do mundo novo), também com o martelo de forja e a tenaz da categoria que o robô mira**, entregues como a matéria e o núcleo (sem eles, que valem até 22 pontos, a Épica nascia no Dia 146 e a Lendária não nascia). Medido de novo com a forja de quatro partes: Rara no Dia 17, Épica no Dia 51, Única no Dia 154 e a primeira obra Lendária no Dia 356, todas nas janelas; a Lendária segue rara de propósito.

| A primeira peça | Meta (o dia) | Medido (o dia em que metade das vidas já a tinha; na Lendária, o dia em que a primeira obra fecha) | A primeira obra fecha | Núcleos por vida | Com um núcleo só, nasce em |
| --- | --- | --- | --- | --- | --- |
| Rara | 15 a 30 | Dia 17 | Dia 17 | (1,2 leva de matéria) | |
| Épica | 45 a 80 | Dia 51 | Dia 51 | 1,4 | 72% das vidas |
| Única | 130 a 200 | Dia 154 | Dia 131 | 2,8 | 32% |
| Lendária | 300 a 450 (a primeira OBRA fecha), e a peça em pelo menos 1 e menos da metade das vidas | Dia 356; a peça nasceu em 10 de 30 | Dia 356 | 2,4 | 20% (a conta exata: 12,5%) |

O robô leva, em cada degrau, a matéria, o núcleo, as ferramentas **e os atributos** do ferreiro daquele degrau (o recém-nascido, o Treinado, o Mestre, o Mestre tardio, o Lendário de build). O mesmo robô **só com a bancada** (os atributos do berço, os do nível e os do uso): a Rara no Dia 20, a Épica do Dia 66 ao 74, a Única em 7 a 9 de 20 a 30 vidas até o Dia 450.

| O que mais se mede | Meta | Medido |
| --- | --- | --- |
| o melhor ferreiro possível (tudo em 100) acerta a Lendária | 60 a 85% | 81,2% |
| ninguém passa do teto da Lendária, em escolha nenhuma (o anão no topo, com tudo em 100) | até 90% | 88,7% (89,1% na melhor escolha; sem o teto, 96,6%) |
| o recém-nascido do berço da forja, como nasce (sem martelo de forja nem tenaz), faz a Comum | 95% ou mais | 97,6% |
| o mesmo acerta a Incomum | 50 a 70% | 54,2% (aparelhado, com o martelo de forja, a tenaz e a receita da Incomum: 66,0%) |
| o mesmo acerta a Rara | 6 a 15% | 7,9% |
| a matéria da obra falhada some do mundo; o núcleo perdido sai do Livro | sempre | 60 obras Épicas, nenhuma conta errada |
| a obra de vários dias sobrevive a gravar e abrir o estado; o ato para quando o corpo pede | sim | sim |
| consertar 10 pontos de uma peça Rara, pago | 216 de prata, para a oficina | 216 |
| a peça ajustada rende no dono, e uma categoria abaixo na mão de outro | sim | sim |

**A Lendária segue difícil, e agora é o caminho que a faz.** Uma tentativa são 243 blocos (cerca de 70 dias) e um núcleo Lendário, e o dado rola uma vez, no fim. O Lendário de build comum acerta 1 em 8; o melhor possível, com TUDO em 100 e as ferramentas Lendárias, 4 em 5: é a meta de quem sobe a vida inteira na forja, não o ponto de partida. **Ninguém passa de 9 em 10** (o teto da Lendária, 7.3): nem o anão no topo, que sem ele teria a peça quase certa. Falhou, sai Única (o total que não chega à Lendária quase sempre passa da Única).
**A escada só anda assim com núcleo à vontade.** O mundo dá 6 núcleos Épicos e 2 Únicos por ano (`PROJETO.md`). Na forja de cidade, sem preparo, a primeira Épica sai perto do Dia 100.


7.14 **As ferramentas do ofício: o MARTELO DE FORJA e a TENAZ** (a etapa dos efeitos, parte 1; refeita na Lei do Valor; e na parte 2, fase 1a, com a faixa e os efeitos de ferramenta). São peças do Livro de Itens (tipo `ferramenta`), forjadas na oficina como qualquer peça (a matéria, os blocos, a soma da Lei do Valor, **a faixa**; do Épico para cima, matéria Rara e um núcleo). Não se vestem: **quem as tem, inteiras, soma as duas na Lei do Valor** (e no teste do ajuste), fora do teto do preparo e sem alcance (somam em qualquer obra).

| A ferramenta | Matéria | Comum | Incomum | Rara | Épica | Única | Lendária |
| --- | --- | --- | --- | --- | --- | --- | --- |
| martelo de forja (`forjar ferramenta martelo CAT`) | 2 de metal, 1 de madeira | +1 | +3 | +5 | +7 | +9 | +11 |
| tenaz (`forjar ferramenta tenaz CAT`) | 1 de metal, 1 de madeira | +1 | +3 | +5 | +7 | +9 | +11 |
| o jogo (o par de uma vez: `forjar ferramenta forja CAT`; no couro, `ferramenta couro CAT`) | 3 de metal e 2 de madeira (o de couro: 1 de metal e 1 de couro) | vale nos dois lugares | | | | | |

**Em cada lugar vale a de maior categoria; no empate, a de mais efeitos; depois, a afinada** (a de outra pessoa, a de outro ofício e a quebrada não valem). Valem os efeitos das duas em uso (a do lugar do martelo e a do lugar da tenaz); o jogo que é o melhor nos dois lugares vale uma vez. Martelo e tenaz separados levam até o dobro de efeitos do jogo. **Os poderes** vêm da maior das duas, e os de cima trazem os de baixo:
- **Rara:** a matéria não se perde se o total ficou a **8** ou menos abaixo de **80** (a peça sai Comum, tosca, sem efeito); não vale contra os **três 1**.
- **Épica:** a matéria **nunca** se perde, nem nos **três 1** (sai Comum, tosca, sem efeito).
- **Única:** o **QUASE**: +1 efeito quando faltaram **9** ou menos para a CD de cima, **só se ela pode ser alcançada** (abaixo do teto da obra), com ou sem dado especial.
- **Lendária, ACIMA DO FERRO:** na obra com núcleo, o teto sobe uma categoria (até a Lendária, sem núcleo a mais). Sem núcleo, não.

**Os doze efeitos de ferramenta.** A ferramenta nasce pela faixa (7.3) e escolhe os efeitos dela (7.16). Cada efeito tem uma FORÇA, e só cabe na ferramenta cuja categoria abre a porta dele: **fraco na Comum, normal na Incomum, forte na Épica, apelão na Lendária**. O número, quando há, sai da categoria da ferramenta (nunca se guarda na peça); **cheio**, é o da categoria de cima (o prumo cheio de uma tenaz Incomum é 2).

| Efeito | Força | O que faz | Número pela categoria da ferramenta | Vale (pontos de feitio por obra: efeitos + metade dos cheios, a média de cinco ferreiros) |
| --- | --- | --- | --- | --- |
| AFINADA | fraco | +1 no total do ofício, uma vez por obra: a única que mexe no total (é a de antes); não cresce | +1 | +1,8 ponto na chance da Incomum da tenaz; nos efeitos, quase nada |
| FAGULHA | fraco | **o dado do PROCESSO ou da TÉCNICA** que abre em 19 dá +1 efeito, como o 20 (não rola de novo) | — | +0,09 |
| RECOBRO | fraco | a obra perdida devolve a metade da matéria, arredondada para cima no total, a começar pela principal: de cada matéria, a metade para baixo, e a meia unidade que sobra volta das de conta ímpar, a principal primeiro (a tenaz, 1 de metal e 1 de madeira: volta 1 de metal; o martelo de forja, 2 e 1: volta 1 e 1; a espada, 3: volta 2). O núcleo se perde como sempre | — | matéria |
| REMENDO | fraco | o conserto na bancada devolve 8 pontos por bloco, não 5 | 8 | tempo |
| MÃO DE MEDIDA (`mao_de_medida`) | fraco | o ajuste sob medida leva metade dos blocos (para cima) e soma +2 no teste | — | tempo |
| SINETE | fraco | a peça nasce com o sinete de quem a forjou: a janela diz, e a notícia de um feito com ela leva o nome dele (a arma em uso de quem vence na estrada, ou do rival que mata um chefe: "..., com a espada Rara, que leva o sinete de Ferord") | — | assinatura |
| PRUMO | normal | o que falta para a CD de cima conta **1, 3, 5, 7 ou 9** a menos (com prumo 1 a 5), só para os efeitos (no teto, até 2) | Incomum 1 · Rara 2 · Épica 3 · Única 4 · Lendária 5 | +0,08 · +0,25 · +0,41 · +0,57 · +0,73 |
| POUPA-FERRO (`poupa_ferro`) | normal | a obra gasta 1 de metal a menos, se o metal é a matéria principal da peça e ela leva 3 ou mais dele (a espada sai com 2 de metal; o arco e a armadura de couro não poupam: é o ferro que ele poupa). Por isso **não cabe na ferramenta de couro** (a obra do couro não leva metal). É uma leitura do contrato, que diz "a matéria principal": o Mestre confirma (DESENHO 12.2) | — | um terço da espada |
| LASTRO | forte | a peça que alcança uma categoria nasce com pelo menos 1 efeito da faixa | — | +0,33 |
| TÊMPERA (`tempera`) | forte | na peça que ela forja, N efeitos de número nascem cheios | Épica 1 · Única 2 · Lendária 3 | +0,31 · +0,47 · +0,55 |
| MOLDE DE MESTRE (`molde`) | apelão | ao abrir a obra, diz-se um efeito (`oficio.py forjar ... molde=CHAVE`): se a peça sai na categoria da obra ou acima, nasce com ele, fora do teto de efeitos; se sai abaixo, o molde se perde. (A única do Mestre de Molde faz o mesmo sem a ferramenta, com o que os moldes dele guardam: 33.14.) | — | +0,58 |
| DEGRAU EMPRESTADO (`degrau`) | apelão | a peça que ela forja nasce podendo ter UM efeito da força de cima (o forte na Incomum e na Rara; o apelão na Épica e na Única), com o número da categoria dela; só em peça de até 3 efeitos (`oficio.py efeito ITEM CHAVE emprestado`) | — | dentro da régua da força de cima |

- **O mesmo efeito em duas ferramentas não soma: vale o maior. O PRUMO é a exceção:** soma de todas as fontes, até 5.
- **Um apelão de regra por peça** (4.5 do contrato): o MOLDE DE MESTRE e o DEGRAU EMPRESTADO são os dois apelões de regra da ferramenta (sem número), e uma peça leva um só deles; a lista do que cabe não oferece o segundo, e o gravador o recusa.
- **A oficina mostra** os efeitos das ferramentas em uso (o prumo, o lastro, a fagulha, a têmpera, a afinada, o recobro, o sinete, o poupa-ferro, o remendo, a mão de medida, o molde, o degrau), e a linha do ajuste diz os blocos e o teste com a mão de medida. Na conta da obra, "os efeitos das suas ferramentas" leva só o que é delas; o prumo que vem da habilidade, do dom, da árvore ou da classe sai à parte ("nesta obra valeu: prumo 2 (1 das ferramentas; o resto das habilidades)").
- **A régua das ferramentas:** o efeito, no número da categoria da ferramenta, não passa do teto da força que essa categoria abre: **Comum 0,15 · Incomum e Rara 0,30 · Épica e Única 0,60 · Lendária 1,20** pontos de feitio por obra (o passo ×2 da régua do duelo, 5 · 10 · 20 · 40). Todos cabem (o banco mede cada um, FJ7).
- **Ficaram de fora, de propósito:** o que mexe no total (mudaria a escada), o que encurta o tempo da obra (a escada é em dias) e o que devolve o núcleo (o freio de 6 Épicos e 2 Únicos por ano).
- **A tenaz Incomum de Ferord** (a obra de matéria Incomum, os quatro dados + 88): Incomum em 77% (com efeito em 35% das obras), Comum em 19% (quase sempre com 1 ou 2 efeitos fracos), Rara em 4,6% (quase sempre com efeito). Incomum ou Rara, ela leva até 4: os fracos e os normais (o prumo: 1 na Incomum, 2 na Rara, um a mais se cheio; o poupa-ferro). Comum, até 2, só os fracos. A ordem que o contrato recomenda: prumo, depois afinada, depois fagulha (`oficio.py receita tenaz prumo,afinada,fagulha`).

7.14b **O reforço e a runa de ofício** (o jogador, turnos 76 e 77). O REFORÇO: `forjar ferramenta FORMA CAT reforca=ITEM`: a ferramenta volta à bigorna com a matéria e a soma da obra nova; sai acima dela, sobe e guarda os efeitos; senão fica como estava e a matéria se gasta. A peça de luta só aceita o reforço quando já cresce com o dono (43.5). A RUNA DE OFÍCIO: `encanto.py runa ITEM EFEITO`: um efeito de ferramenta a mais, na porta da categoria, fora do teto, um por ferramenta; a essência, os blocos e o teste da gravação (12.7), com a falha por 5 (−5 de durabilidade) e por 10 (maldita).
- **O REFORÇO** (`oficio.py forjar ferramenta FORMA CAT reforca=ITEM`): a ferramenta própria volta à bigorna com a matéria da obra (a da obra nova da mesma peça), os blocos e as MESMAS quatro partes da obra nova (o `quarto=` e o `capricho=` valem nele). Sai acima dela: ela sobe à categoria que saiu, guarda o nome (se tinha nome próprio), a história e os efeitos que tinha, e ganha os da faixa até o teto de efeitos (o que não cabe se perde). Sai igual, abaixo ou perdida: a peça fica como estava, a matéria se gasta (o recobro vale), e não há experiência. O ganho é não juntar ferramentas sem uso; a chance é a da obra nova. Só ferramenta, até o teto da obra.
- **A RUNA DE OFÍCIO** (`encanto.py runa ITEM EFEITO [conta]`; `conta` mostra a chance sem rolar, e vai à mesa antes): a mesa de runas grava na ferramenta própria UM efeito de ferramenta que ela não tem, da força que a categoria dela abre, FORA do teto de efeitos (uma runa por ferramenta; a chave leva `runa: true`). Sem feitiço: a mão de encanto de quem grava. A essência e os blocos da gravação (até o Raro, 4 de osso e 2 de erva da categoria da peça; Incomum, 1 bloco) e o teste da gravação (2d20 + maestria de encanto + Afinidade ÷ 10 + runas + preparo, contra 28 + 6 por categoria). Falhou: a essência some; por 5 ou mais, −5 de durabilidade; por 10 ou mais, a peça sai MALDITA (quebra devolvendo-a à mesa onde se gravou). O prumo da runa soma com os outros (até 5); o mesmo efeito em duas ferramentas vale o maior. (com a variedade: em peça Épica ou maior, pede também um núcleo ou 1 de matéria de nome, cap. 50)

7.15 **Os efeitos da forja e o do encanto.** Na forja e no couro, os efeitos vêm da **faixa** e dos dados (7.3 e 7.6): a régua pelo que faltou para a CD de cima, cada 20 (**dois no do acaso**), **menos um se um dado abriu em 1**, o quase, a fagulha; até o teto de efeitos (**Comum 2 · Incomum e Rara 4 · Épica e Única 5 · Lendária e Mítica 6 · Primordial 7**); o que passa vira cheio. **No encanto** (o foco e o amuleto, com a categoria escolhida), a obra-prima segue pela margem: a peça que passa por 10, 20 ou 30 ganha 1, 2 ou 3 efeitos, até o mesmo teto (o foco Comum pode levar 2). Na fase 1a, os do encanto também ficam por escolher, até o catálogo de luta.

7.16 **Escolher os efeitos** (`oficio.py efeito ITEM [CHAVE|auto] [cheio] [emprestado] [perde] [contra=TIPO]`). Na fase 1a, só a ferramenta escolhia; **da fase 1b, a arma, a armadura, o escudo, o foco e o amuleto escolhem do catálogo de luta** (capítulo 28: a lista diz o número da categoria e o cheio de cada um; a Caçadora pede `contra=bicho|morto|povo|gente|dragão`); a receita do jogador vale para elas (`oficio.py receita arma gume,critico,certeira`; a Caçadora, `cacadora:bicho`), e a gente do mundo escolhe pelo papel do dono (28.1) ou pelo jeito do ferreiro.
- **O SORTEIO (o jogador, Dia 323: "eu queria que os efeitos das armas, dos equipamentos saíssem aleatório quando eu forjasse, para ter mais variação"). Vale no mundo em jogo** (a marca `regra/efeito_sorteado` no oculto do mundo) **e passa na frente do resto desta seção para toda peça forjada.** Quantos efeitos nascem segue vindo da faixa e dos dados; QUAIS, o motor sorteia na hora: todos os que cabem na peça com a mesma chance, sem repetir; o tipo da Caçadora também se sorteia; o de número que sair leva o cheio, e o cheio sem efeito de número onde cair se perde (e a mesa diz). Vale na arma, na armadura, no elmo, no escudo, no foco, no amuleto e na ferramenta. Não se rola de novo, a receita não escolhe, e a escolha a mais do Mestre não existe. A peça com efeito por escolher de antes: `oficio.py efeito ITEM sorteia`. O molde e a Sede entram antes do sorteio. **A gente do mundo também sorteia** (o jogador: "tudo que eu e todo mundo forja"): o ferreiro, o rival e a loja que recebe peça com efeito por escolher; o papel e o jeito deles não escolhem mais. As peças de nome da crônica (35) ficam como são. Em aberto: o efeito de VIDRO (35) pede uma escolha, e com o sorteio não sobra lugar para ele na peça forjada: perguntar ao jogador quando a hora chegar.
- **Quem tem a peça escolhe**, um efeito por vez, e cada escolha é um evento e entra na história da peça; na forja, quem forjou. Sem CHAVE, o comando lista o que cabe (a porta pela força, o número na categoria da peça, o número cheio e o que vale); com `cheio`, o efeito de número leva o número da categoria de cima (só enquanto houver cheio por escolher); com `emprestado`, o efeito da força de cima (só na peça que nasceu com o degrau emprestado). O efeito vale no tipo de peça certo, não se repete, e o `pesa` não se escolhe; um apelão de regra por peça (7.14); o poupa-ferro não cabe na ferramenta de couro.
- **O CHEIO NÃO SE PERDE CALADO.** O efeito de número escolhido sem `cheio`, quando o cheio não teria outro lugar, **leva o cheio sozinho** ("o cheio foi junto, sozinho: sem ele, o cheio se perdia"). A escolha que deixaria um cheio sem efeito de número onde cair (escolher a afinada quando só resta um lugar e o cheio ainda espera o prumo) é **recusada, com a frase**, que diz onde o cheio cai e como seguir; com `perde`, entra assim mesmo, e a peça (a história e a mesa) diz "1 cheio se perde: não há mais efeito de número onde cair". Enquanto houver cheio por escolher, a mesa diz onde ele cai ("1 cheio: só cai em prumo").
- **A SUA RECEITA** (`oficio.py receita TIPO chave,chave`; TIPO: martelo, tenaz, jogo, ou ferramenta para todas): uma ordem que vale sempre, e você troca quando quiser (`nada` apaga; sem nada, mostra as suas). A ferramenta que nasce com efeitos **escolhe por ela, na hora**, e a mesa só relata ("Pela sua receita: prumo (cheio) e afinada"); o que não couber (a porta, o repetido, um apelão de regra a mais) fica para você escolher. **A receita para antes de jogar um cheio fora** e pergunta: "a receita para antes de recobro: ele deixaria 1 cheio sem efeito de número onde cair (o cheio só cai em: prumo). Escolha você: `oficio.py efeito ID prumo cheio` (o de número leva o cheio), ou `oficio.py efeito ID recobro perde` (o cheio se perde)". `auto` escolhe pela sua receita (sem ela, pela receita da guarda), e para do mesmo jeito.
- **O mundo escolhe sozinho** quando a peça nasce na mão de quem não é o jogador: pelo **jeito** do ferreiro, sorteado pela semente e pelo id dele (não muda com o dia): **do gume** (mais efeito e mais forte: fagulha, molde, degrau), **da guarda** (não perder: lastro, recobro, afinada), **do fôlego** (poupar: poupa-ferro, mão de medida, remendo) e **do tranco** (a peça certa e o nome nela: afinada, fagulha, sinete). A receita do jeito põe primeiro os efeitos de número (o prumo e a têmpera, na ordem da semente: para o cheio ter onde cair) e desfaz o empate pela semente: mesma semente, mesma escolha (o jeito e a ordem saem da semente e do id, nunca do dia: `estado.sorte_fixa`). As receitas dos jeitos na ferramenta são desenho da construção: o contrato só define os jeitos para os efeitos de luta. **A loja escolherá ao comprar**, pela receita do lugar (o jeito dela), quando passar a negociar peça com efeito por escolher: hoje ela não negocia ferramenta (a função existe: `oficio.escolhe_sozinho` com o id do lugar).
- **A peça que muda de mão** com efeito por escolher: quem a recebe escolhe.

**Medido** (`python3 provas_oficio.py`: as provas AS FERRAMENTAS E A OBRA-PRIMA e as metas da fase 1a, B2 e FJ1 a FJ10; os números de cada uma no `MUDANCAS.md`): a tabela do bônus; a melhor ferramenta da pessoa vale, e a de outro ofício, a quebrada e a de outra pessoa não; a afinada soma 1; a forja da ferramenta; a faixa pela conta exata e com o dado de verdade; a monotonia; o teto; o teto de efeitos e o cheio; a escolha (a porta, o repetido, o dono, um evento por escolha, a receita, o jeito, a função da loja; o cheio que vai sozinho, a escolha que o jogaria fora recusada sem `perde`, a receita que para); o gravador (o teto com os por escolher, o cheio sem cheio por escolher, o segundo apelão de regra); a régua de feitio de cada efeito de ferramenta; o recobro (a metade, para cima no total), o poupa-ferro, o remendo, a mão de medida e o sinete (na janela e na notícia); o mesmo efeito em duas; o prumo que para em 5; a loja que segue sem ser mina com a tenaz de poupa-ferro; o dom escondido pela faixa e pelo cheio; a mesa (e a ferramenta Comum que diz a sobra que se perde).
---

## 8. O mercado (etapa 2)

Os números moram no `tabelas_mercado.py`; as provas, no `provas_mercado.py`. O comando é o `mercado.py`. Tudo entra por evento, e a prata só muda de mão.

8.1 **Onde há mercado.** Num lugar com povo contado (`lugar.pop`). **Lugar sem povo não tem mercado:** ali não se compra, não se vende, e a virada do dia não faz nada.
O mercado de um lugar é o estoque dele (`lugar.estoque`), a prata dele (`estoque.prata`) e as peças que estão nele sem dono e que não estão soltas no chão (5.7).

8.2 **O preço de um bem** sai do estoque: **base × √(alvo ÷ estoque)**, nunca abaixo de 0,4 nem acima de 3 vezes a base.

| O lugar tem | O bem vale |
| --- | --- |
| nada, ou até um nono do alvo | × 3 (o teto) |
| um quarto do alvo | × 2 |
| metade do alvo | × 1,41 |
| o alvo | × 1 (a base) |
| o dobro do alvo | × 0,71 |
| o quádruplo | × 0,5 |
| 6,25 vezes o alvo, ou mais | × 0,4 (o chão) |

8.3 **O alvo** é o estoque que o lugar quer ter: **30 dias do consumo do povo** dele. A comida é a exceção: **60 dias**, porque se colhe uma vez por ano e o celeiro tem de atravessar o inverno e a entressafra.

| Bem | Base (prata) | Consumo por pessoa, por dia | O alvo numa vila de 400 |
| --- | --- | --- | --- |
| comida | 1 | 1 | 24.000 |
| lenha | 1 | 0,25 (no verão × 0,75; no inverno × 1,5) | 3.000 |
| carvão | 2 | 0,02 | 240 |
| sal | 3 | 0,02 | 240 |
| pano | 5 | 0,01 | 120 |
| remédio | 8 | 0,005 | 60 |
| ferramenta | 12 | 0,005 | 60 |

Uma unidade de comida é uma refeição: alimenta uma pessoa por um dia.

8.4 **A matéria** tem categoria, e o preço dela é vezes 6 a cada categoria, como o das peças. O povo gasta um sexto a cada categoria acima.

| Matéria | Comum | Incomum | Rara | Consumo por pessoa, por dia (Comum) |
| --- | --- | --- | --- | --- |
| metal | 3 | 18 | 108 | 0,01 |
| couro | 2 | 12 | 72 | 0,01 |
| osso | 1 | 6 | 36 | 0,005 |
| madeira | 2 | 12 | 72 | 0,02 |
| erva | 2 | 12 | 72 | 0,01 |

O povo de um lugar tira matéria até o Incomum. **A Rara só se acha à venda na feira rara** da capital e das cidades, pouca e cara (38.1); nos outros lugares, só a que alguém trouxe do ermo ou da masmorra, e o povo a consome devagar.
Do Épico para cima não há matéria: há núcleo (7.3), e núcleo não se negocia em loja.

8.5 **Comprar e vender.** Toda compra mexe no estoque, e por isso no preço: a do jogador também.
- **O lote é pago unidade a unidade:** cada uma já mexe no preço da seguinte. O preço do lote é o mesmo de uma vez ou aos poucos. O troco, não: quem compra aos poucos paga o arredondamento a cada vez (10 de lenha: 12 de uma vez, 20 uma a uma).
- **Comprar custa 10% a mais** que o preço (o meio-orc paga outros 10% em toda compra: 19.1). **Pelos bens, a loja paga de 60 a 80% do preço**, conforme a mão de comércio de quem vende (8.7). **Pelas peças paga menos: de 40 a 60% do valor** (8.8).
- **A prata é inteira:** a compra arredonda para cima, a venda para baixo. A venda que não chega a 1 de prata é recusada. Quem vende vários bens de uma vez (a cesta) arredonda uma vez só.
- **Comprar e vender de volta sempre perde:** 45% com mão de Leigo, 27% com a melhor mão que existe; com o Carisma, a Astúcia, os nós e o regateio no máximo por cima dela, 5%.
- **A FOLGA DA LOJA** (`tabelas_mercado.FOLGA`, 5 pontos): pelos bens, a loja nunca paga a alguém mais do que o menor preço que cobraria DELE hoje (com a Astúcia, os nós e o regateio dele), menos 5 pontos do preço do dia. O Carisma, os nós e as únicas de quem vende param ali, e a mesa o diz quando a folga morde.
- O bem comprado entra na carga da pessoa; o vendido sai dela e entra no estoque do lugar.

8.6 **A prata é contada.** Ela passa do bolso da pessoa para o estoque do lugar e de volta; nenhum negócio a cria nem a apaga. **Loja sem prata não compra:** se a prata do lugar não paga o lote, a venda é recusada, e o comando diz até quanto ela compra hoje.
É a mesma prata que paga o salário de quem trabalha no lugar (5.4), e nada a repõe: o lugar não produz prata. De onde entra prata nova é assunto da etapa 3.

8.7 **A mão de comércio** (`maestria.comércio`) decide quanto a loja paga a quem vende. Sobe por **dias de negócio**: o dia em que a pessoa fecha pelo menos um negócio de 10 de prata ou mais conta um (um por dia). As únicas de preço e o mercador com classe entram na mesma parte, o maior dos motivos, dentro do teto (33.16).
- **O que o balcão conta** (a etapa do Dia 310): quem é Iniciante em comércio lê, no mercado, que bens dali pagam hoje a compra se levados a um lugar a até 8 blocos de estrada, na conta dos primeiros 10 (`CONTA_*`). A linha diz o bem, o lugar e os blocos, sem o preço de lá (o preço é da única Preço do Outro Lado). Quase sempre ela diz que nada paga: os mercadores do mundo levam o que falta antes (21.6). A rota abre quando uma estrada fecha, uma seca ou uma horda mexe no que há, e dura poucos dias.

| Grau | A loja paga pelos bens | A loja paga pelas peças | Dias de negócio | E um feito |
| --- | --- | --- | --- | --- |
| Leigo | 60% | 40% | | |
| Iniciante | 65% | 45% | 20 | |
| Treinado | 70% | 50% | 80 | |
| Mestre | 75% | 55% | 250 | um negócio só de 1.000 de prata ou mais |
| Lendário | 80% | 60% | 750 | um negócio só de 10.000 de prata ou mais |

8.8 **As peças da loja** são itens do Livro de Itens com `onde` no lugar, sem dono e que não estão soltos, **até o Épico**. Daí para cima, e para núcleo, não há loja: leilão, encomenda ou despojo.
- **O valor** de uma peça é o preço de tabela da categoria (Comum 30, vezes 6 por categoria: Incomum 180, Raro 1.080, Épico 6.480), **na proporção do tamanho dela** (as duas regras abaixo), **menos o conserto que ela pede** (7.10: 2% do preço dela por ponto gasto), e nunca menos que a sucata.
- **A armadura vale pelo que cobre.** O preço de tabela é o da que cobre tronco, braços e pernas. Cada parte pesa: tronco 2, braços 1, pernas 1, cabeça 1, de 4. O elmo vale um quarto; só o tronco, metade.
- **A arma vale pela matéria que leva.** O preço de tabela é o da espada, que leva 3 unidades de matéria (7.4). Cada arma vale a proporção das unidades de matéria dela, metal e madeira somados; o escudo, a das dele (3: o preço de tabela). Vale no que a loja pede, no que ela paga e no conserto pago (7.10).

| Arma | Unidades de matéria | Comum | Incomum | Rara |
| --- | --- | --- | --- | --- |
| adaga | 1 | 10 | 60 | 360 |
| espada, maça, machado, lança, arco; o escudo | 3 | 30 | 180 | 1.080 |
| martelo, besta | 4 | 40 | 240 | 1.440 |
| montante, alabarda, malho | 5 | 50 | 300 | 1.800 |

- **Quebrada** (durabilidade 0), vale **sucata: 10%** do preço dela, nova.
- **Sob medida** (2.8), vale como **uma categoria abaixo**: na mão de outro é isso que ela rende.
- **A loja pede** o valor, sem os 10% dos bens. **Pelas peças a loja paga menos que pelos bens: 40% do valor** a quem não tem mão de comércio, e 5 pontos a mais por grau, até 60% (8.7; `tabelas_mercado.PAGA_PECA`): é por isso que a espada tirada de um morto rende pouco na loja.
- **A peça igual.** A loja paga **20% a menos por cada peça igual que já tem na prateleira** (mesmo tipo, mesma família ou material, mesma categoria; o recorte da armadura não conta).
- **O BALCÃO.** A loja compra peça de quem chega com a prata que gira no balcão, e cada peça comprada **ocupa lugares** dele até achar quem a leve. **A obra nova** (a peça que tem autor vivo: alguém deste tempo a forjou, e pode forjar outra amanhã) ocupa **a Comum 1, a Incomum 2, a Rara 4, a Épica 8**. **A peça achada, tomada, herdada ou antiga** (sem autor vivo) ocupa **1 lugar, seja qual for a categoria** (a decisão do Mestre na junção: com o dobro por categoria para todas, quatro Raras de uma descida saíam por 432, 103, 24 e 5, e uma Épica vendida (8 lugares) fechava a loja por meses; o que o balcão segura é a forja para vender, `mercado.obra_nova`).
  **Por lugar ocupado, a loja paga 30% a menos pela peça seguinte, seja qual for** (as reduções se multiplicam). O tempo desocupa um lugar por vez: **um a cada 7 dias na capital, 8 na cidade, 10 na vila, 14 na aldeia e no posto**.
  - **Uma peça só, vendida a uma loja que não a tem, com o balcão livre, rende os 40% inteiros, sempre.** O balcão pesa na repetição, nunca na primeira.
  - Numa vila, quatro Comuns de tipos que a loja não tem, vendidas no mesmo dia por um Leigo, saem por 40%, 28%, 20% e 14% do valor. Uma a cada dez dias, todas saem por 40%.
  - O que o povo do lugar faz e o que a loja já tinha **não ocupam o balcão**: só o que se vende a ela. (A regra de antes contava a prateleira inteira da categoria, e a loja cheia de espada do ferreiro da vila pagava nada por uma peça que ela não tinha.)
  - Vale para toda peça vendida, também a que se tirou de um morto (essa ocupa um lugar só): quem volta da descida com quatro Raras de feitios diferentes leva 432, 302, 211 e 148 no mesmo dia; quem as forjou, 432, 103, 24 e 5. Vende-se a melhor primeiro, ou anda-se até outra loja. **O balcão é de cada lugar.**
  - O que a loja **pede** não muda. O que ela compra vai para a prateleira, e quem compra a igual de lá abre espaço para outra igual (o balcão, só o tempo desocupa).
- **A mesa diz antes da venda** (`mercado.py ver` e a MESA, a linha **O balcão**): livre, a regra numa frase; ocupado, "hoje paga 70% do que pagaria por qualquer peça, porque comprou há pouco (o balcão tem 1 lugar ocupado; desocupa um a cada 10 dias, e volta ao preço inteiro em 10 dias)". A venda diz o mesmo no fim.
- **A parte de quem vai junto** (o `pegar` da descida, 17.11) usa a mesma conta: o que a loja de casa daria hoje por ela a um Leigo, com o balcão e a prateleira como estão, e as peças pegas juntas contam uma depois da outra.
- O `alvo de peças` do lugar (`lugar.alvo_pecas`) fica só como o registro do que a prateleira tinha ao abrir. Não entra mais em preço nenhum.
- Comprada, a peça ganha dono e chega guardada (5.13); vendida, fica sem dono e com `onde` no lugar. As duas coisas entram na história dela.
- **A peça em uso não se vende:** guarda-se antes (`ato.py tirar ITEM`).

| Uma espada Rara | Vale | A loja paga a um Leigo |
| --- | --- | --- |
| nova (30/30) | 1.080 | 432 |
| gasta (15/30) | 756 | 302 |
| quebrada (0/30) | 108 | 43 |
| sob medida para outro | 180 | 72 |

8.9 **A virada do dia.** Em cada lugar com povo, nesta ordem, e sem mexer na prata:
- **O lugar produz** o que está em `lugar.produz` (bem: quanto por dia). **Toda produção acompanha o preço:** a quantidade vezes o fator do preço do dia, entre a metade e o dobro.
  Quando falta, o povo dobra o serviço; quando sobra, corta pela metade.
  **A comida, além disso, é colheita:** vezes a estação (`tabelas_mundo.COLHEITA`: primavera 0,5 · verão 1 · outono 2,5 · inverno 0).
- **O povo consome** o que a tabela diz, até onde o estoque dá.
- A parte quebrada de uma quantidade vira a chance de mais uma unidade, pelo acaso do mundo: mesma semente, mesmo mercado.

Por isso **o preço anda sozinho:** o que foi comprado a mais volta em cerca de dois meses; o que foi vendido a mais escoa mais devagar; a lenha encarece no inverno.

8.10 **O ano da comida** (medido numa vila de 400 cuja produção de tabela é igual ao que ela come; o ciclo se repete igual, ano após ano):

| Quando | A comida vale |
| --- | --- |
| o Dia 1 (começo da primavera) | × 1,13 |
| o fim da primavera (o pico: a entressafra) | × 1,73 |
| o fim do verão | × 1,13 |
| depois da colheita (o fim do outono: o piso) | × 0,66 |
| o fim do inverno | × 1,14 |

**A comida é mais cara na entressafra, do fim do inverno ao fim da primavera, e mais barata depois da colheita.** O pico do ano é o fim da primavera, não o fim do inverno: a colheita da primavera é meia e o celeiro segue caindo até o verão. No verão, com a comida cara, o povo produz mais, e o preço cede.
**O celeiro se acerta sozinho.** O lugar que colhe 10% a menos do que come não desanda: acha outro ciclo, mais caro (de × 0,70 a × 2,18). O que colhe 10% a mais, um mais barato (× 0,63 a × 1,42).
Com 20% a menos a comida bate no teto toda entressafra (medido em rascunho): é fome, e é assunto das frentes.

8.11 **Negociar não gasta bloco** (como comer). Só se negocia no lugar onde a pessoa mora, e estando lá: quem saiu para o ermo (5.12) não compra nem vende. Morto não negocia.

8.12 **Abrir um mercado** é coisa do gerador, ou do Mestre, por um evento `gera` (`mercado.py funda POVO`). Ele põe: o povo; a produção igual ao consumo desse povo, menos a da matéria Rara (o preço de equilíbrio fica na base);
o estoque no alvo (a comida, no ponto do ano: 47 dias de celeiro no fim do inverno); a prateleira do tipo do lugar (peças Comuns e algumas Incomuns) e o registro do que a prateleira nasce tendo (`alvo_pecas`; não entra em preço); e, se o lugar não tem prata, **5 de prata por pessoa**
(aldeia de 120: 600; vila de 400: 2.000; cidade de 1.500: 7.500). Na capital e nas cidades abre-se à parte a feira rara (`mercado.py rara`, 38.1).

8.13 **Medido** (`python3 provas_mercado.py`; 21 de 21: as 17 de antes, as duas da feira rara, 38.1, a da mão boa numa loja nova e a da ficha no teto). Toda prova confere que a soma da prata do mundo fecha. Os números da decisão do jogador estão escritos nas provas: pelas peças a loja paga de 40 a 60% (a espada Rara: 432 a um Leigo, 648 a um Lendário em comércio; 432, 302, 43 e 72 pela nova, a gasta, a quebrada e a sob medida).

| O que se mede | Meta | Medido |
| --- | --- | --- |
| comprar sobe o preço e vender desce; comprar e vender de volta perde | 20% ou mais | 600 idas e voltas: a menor perda, 45,5% (Leigo) e 27,3% (Lendário) |
| o mesmo com **a ficha no teto** (a melhor mão, o Carisma e a Astúcia em 100, os nós da venda e da compra, o regateio) | perde 4% ou mais | 120 idas e voltas em 4 fichas: a menor perda, 5,0% (a folga da loja, 8.5) |
| a prata do mundo antes e depois de 200 negócios ao acaso | a mesma | 12.200 e 12.200 |
| o preço nunca sai da faixa; a loja sem prata recusa a compra | 0,4 a 3 bases | 22 bens, 308 estoques: nenhum fora; recusa |
| um ano de viradas numa vila de 400: a comida, mais cara na entressafra (do fim do inverno ao fim da primavera) e mais barata depois da colheita | 0,6 a 2,2 bases | de × 0,66 (depois da colheita) a × 1,73 (o fim da primavera); no fim do inverno, × 1,14 |
| o diarista vive: o salário de um dia paga a cama e a comida | sobra de 0 a 2 | sobra de 0 a 0,86; 1,00 comendo na taverna |
| peça gasta vale menos que nova; quebrada vale sucata | sim | a espada Rara: 1.080, 756 e 108; a loja paga a um Leigo 432, 302 e 43 |
| a armadura vale pelo que cobre (placa Incomum) | a proporção | o corpo 180; só o tronco 90; o elmo 45 |
| a arma vale pela matéria que leva (as onze armas e o escudo, Comuns e Incomuns) | a proporção das unidades de matéria; a espada, o preço de tabela | Comuns: a adaga 10, a espada 30, o martelo 40, o montante 50; Incomuns: 60, 180, 240 e 300; consertar 5 pontos de uma Incomum, pago: 6 na adaga, 18 na espada, 30 no montante |
| **a peça igual e o balcão** (8.8): 14 adagas iguais (cada uma vale 10), vendidas uma a uma numa loja que já tinha uma | cada uma vale menos | 3, 1, 1 e recusa as outras onze (não valem uma moeda) |
| **o balcão**: depois dessas, um malho, que a loja não tinha | sai por menos que os 20 inteiros | sai por 6 (os 20 inteiros, com o balcão livre) |
| **uma peça só**, com a prateleira normal ou com 40 peças a mais do povo do lugar | os 40% inteiros, sempre | os 40% inteiros nas dez medidas |
| **forjar para a loja não é mina.** O ferreiro de começo da vila de teste compra a matéria na loja, forja o que mais rende e vende à loja; mede-se o que a forja lhe rende (o que a loja paga pelas peças, menos a matéria), em 30 vilas por escada | nos 5 primeiros dias, em média no máximo 6 de prata por dia, e no pior caso no máximo 12; do Dia 6 ao 30, em média no máximo 4 | 4,7 por dia nos 5 primeiros dias (o pior caso, 4,8), e cerca de 1 depois |
| o mesmo com a tenaz Incomum de poupa-ferro (FJ8) | as mesmas | 5,6 (o pior 5,6); 1,5 depois |
| **quem já é Treinado** (meta nova: A MÃO BOA NUMA LOJA NOVA) | nos 5 primeiros dias, em média até 27 por dia (uma vez e meia o soldo de 18), e no pior caso até 54; do Dia 6 ao 30, até 4 | cerca de 14 (o pior 32,0); o anão, cerca de 23 (35,4); quase nada depois |
| **quem já é Mestre** (meta nova) | até 36 (o dobro do soldo), o pior até 54; até 4 depois | cerca de 21 (o pior 35,0); o anão, cerca de 29 (35,4); quase nada depois |

**Como a meta do ferreiro de loja fechou.** O robô vive de verdade na vila de teste (come, dorme, paga a cama) e é ganancioso: em todo bloco de bancada escolhe a peça que mais rende hoje (o que a loja pagaria, pesado pela chance de acertar, menos a matéria). Quando nenhuma peça paga a matéria, serve o jornal. O dado da forja é o de verdade, e a medida muda um pouco de uma rodada para outra.
- **Antes de qualquer regra,** a forja rendia ao robô cerca de 17 de prata por dia só com peças Comuns, e cerca de 31 com Incomuns (o pior caso, 65), sem fim.
- **Com a arma pela matéria e a loja farta da categoria inteira** (8.8), rendia cerca de 8 e cerca de 11 nos 5 primeiros dias, e nada depois. Ainda passava da meta. (A loja farta da categoria inteira saiu no Dia 310: no lugar dela, o balcão.)
- **Com a loja pagando 40% pelas peças** (decisão do jogador) **e o balcão** (Dia 310: a forja de quatro partes acerta mais, e reabriu a conta), o ferreiro de começo rende 4,7 nos 5 primeiros dias e cerca de 1 depois. Quem já é Treinado tira 14 por dia na primeira semana de uma loja nova, e o Mestre, 21: é um ganho por loja, não um salário. Sem o balcão, com a forja nova, os 40% davam 35 por dia ao Treinado e 61 ao Mestre.
- **O que o balcão não segura, de propósito:** a primeira peça. Um Mestre anão com a build inteira e as ferramentas dele que tire UMA Rara na primeira semana recebe os 40% dela (de 350 a 720 de prata) e passa de qualquer média de cinco dias. É a peça dele, vendida uma vez.
- **No bolso,** com a cama, a comida e o jornal, o robô fica com cerca de +7,7 de prata por dia nos 5 primeiros dias e cerca de +3,2 depois.
- **Para que serve forjar, então:** para vestir a si mesmo por menos do que a loja pede (a espada Comum custa 30 na prateleira e 10 de metal na bancada), para subir a mão, e, quando houver fregueses e encomendas (etapa 3), para vender a quem paga o valor inteiro.

---

## 9. A caça e a coleta (etapa 2)

Os números moram no `tabelas_caca.py`; os dos bichos, no `tabelas_bichos.py`; as provas, no `provas_caca.py`. O comando é o `caca.py`. Tudo entra por evento. A luta é a do `ato.py luta` (5.9), sem tirar nada.

9.1 **O ermo** é um lugar com bichos contados e matéria contada: `bichos` e `teto` (espécie: quantos há, quantos cabem), `coleta` e `coleta_teto` (matéria com categoria: quanto há, quanto cabe). **O que se tira, sai. O que nasce, nasce devagar.**
Caça-se e coleta-se no ermo **vizinho** do lugar onde a pessoa mora (`lugar.vizinhos`). A contagem é do Mestre. O que todo mundo sabe é a fartura, em palavras:

| Há, do teto | O povo diz |
| --- | --- |
| três quartos ou mais | há fartura |
| de 40% a três quartos | há, mas rareou |
| de 10% a 40% | é raro ver |
| menos de 10% | quase sumiu |
| nada | sumiu |

**Com o teto pequeno, "há fartura" enganaria, e a palavra é outra.** Da espécie de que cabem até 3 no ermo, o povo diz só "há pouco, e sempre foi assim". Da matéria de que cabem até 10 unidades, "é coisa pouca, e sempre foi assim". Dos chefes ninguém sabe de graça: acha-se no rastro.

9.2 **A saída** é um ato só: a ida, os blocos de procura (ou de coleta) e a volta. A pessoa segue morando no lugar dela.
- A ida custa 1 bloco (o ermo pode dizer outro número em `longe`); a volta, o mesmo. A procura vai de 1 a 6 blocos; sem dizer, 2. A coleta vai de 1 a 4: com a ida e a volta ao ermo vizinho, é um dia inteiro.
- A ida, a volta e a procura são blocos **leves**; a coleta é bloco **pesado**. Cada luta cansa 2 (5.2).
- A saída aberta fica escrita na pessoa (`marca.caca`) até a volta: sobrevive a fechar e abrir o estado, e a `MESA.md` a mostra. Por isso a escolha diante do bicho pode ser uma pergunta do turno.
- A procura **para** quando aparece alguma coisa e quando o corpo cruza um limiar (5.6). Acabados os blocos, a volta sai sozinha.
- **Quem vai junto** (`com=`) é gente do mundo que está no mesmo lugar: entra na luta ao lado do caçador, fica marcado na saída de quem comanda, e o corpo dele passa os mesmos blocos, com o mesmo esforço. Quem decide é quem comanda. **Quem vai junto tem parte no despojo** (9.10). No mundo novo, o estranho não vai de graça: contrata-se (38.3), ou é dos seus (38.4).
- **Quem vai junto cuida de si** (5.14). Ao entrar na saída, o tempo que ele passou na vila é acertado antes de mais nada: com 3 blocos ou mais desde o último bloco em cena (dois blocos inteiros em casa), vai de corpo zerado (e, a cada 6, com uma noite de cura); com menos, leva o que a última saída deixou. **Se não vai inteiro** (ferida aberta, PV abaixo de 90%, ou o corpo cobrando pena ou fôlego), a mesa diz ao abrir a saída, e a `MESA.md` traz o estado dele enquanto a saída está aberta.
- **Com a saída aberta, a pessoa está fora** (5.12): os atos da vila são recusados, para ela e para quem foi junto. No ermo come-se da própria carga. **Quem vai junto e tem comida na carga come sozinho** quando a fome dele chega ao primeiro limiar (fome 4), e sai uma linha na mesa; o personagem come quando o jogador manda.
- **Quem cai no sono no ermo dorme ali** (5.2), e a procura para. Bicho não acha quem dorme no mato: essa regra ainda não existe.

9.3 **O rastro.** Um teste por bloco de procura (5.8): **2d20 + os dados e o bônus da Percepção + maestria de caça**, com a pena do corpo, o povo (o elfo +4: 19.1) e, de quem o tem, o remate da caça do dia (33.16), contra a fartura do ermo:

| O número | |
| --- | --- |
| a base | 23 |
| a categoria do bicho (o raro é arisco) | Comum 0 · Incomum +2 · Raro +4 · Épico +6 · Único +8 · Lendário +10 |
| é chefe | +4 |
| o que falta da espécie | +12 × (1 − contagem ÷ teto): na metade do teto, +6; sumida, +12 |
| de noite ou de madrugada | −4 no teste |

Sem alvo ("o que aparecer"), o número é a base mais o que falta do ermo inteiro, e a espécie sai da sorte do mundo, com o peso da contagem de cada uma.

9.4 **O que aparece sai da contagem real:** um bicho, um bando, ou nada. O bando é o da espécie (6.9), **nunca maior do que a contagem**. Com a espécie a zero, quem passa no teste acha um rastro velho e mais nada.
**O alvo que não vive ali.** Do bicho que não é chefe, todo mundo sabe o que cada ermo tem. Sair atrás de uma espécie que aquele ermo nunca teve é **recusado antes de gastar um bloco**, e o comando diz o que vive lá.
Do chefe ninguém sabe de graça, e por isso a saída segue. Se a espécie não é bicho daquele tipo de ermo (a serpe é de serra e de ruína, não de floresta), a saída abre com um **aviso**. O aviso sai só do tipo do ermo: é o mesmo, haja ou não um chefe ali.
**Atrás de chefe, a rolagem do rastro é oculta.** O número do rastro muda com a contagem (9.3): com a serpe ali é um, sem ela é outro, e quem lesse o número saberia se há chefe. À mesa sai só "rolagem oculta"; o número e os dados ficam no SÓ O MESTRE da `MESA.md` e do `RETOMAR.md`. O que o caçador vê é o que o rastro lhe deu: o bicho, ou nada.
Quem passa no rastro atrás de um chefe que nunca viveu ali lê "nenhum sinal", e não "o rastro é velho".

9.5 **O acaso.** No bloco em que o rastro **falha** (e em todo bloco de coleta), pode aparecer o que não se procurava. A chance, por bloco, é a soma de contagem × ousadia de todas as espécies do ermo, dividida por 1.500 (nunca mais que metade). **Esse bicho viu o caçador.**

| Espécie | Ousadia (o quanto vem ao encontro de gente) | Investe (em quem não o atacou) |
| --- | --- | --- |
| corça | 0,1 | nunca |
| ratazana | 0,4 | 30% |
| javali | 0,4 | 35% |
| lobo | 1 | 70% |
| surucucu | 0,5 | 50% |
| urso | 0,6 | 50% |
| pantera, trasgo, serpe | 1 | 90% |
| aranha-de-toca | 0,6 | 80% |
| grifo | 0,8 | 60% |
| basilisco | 0,6 | 70% |
| hidra | 0,6 | 90% |
| dragão | 1 | 80% |

Na borda da floresta, com tudo no teto, o acaso é de 3% por bloco de rastro falhado.

9.6 **A ameaça é lida antes.** Quando o bicho aparece, a saída para. O caçador lê a frase do `bichos.ameaca` (6.12), com a conta da regra de ouro já feita para a arma e a armadura que ele veste, e o que a posição lhe dá. Então escolhe: **atacar, deixar ou fugir.** Não há luta antes da escolha.

9.7 **A posição** é o que o rastro deu a quem **viu primeiro** (passou no teste):
- se atacar, **o bicho é surpreendido** (perde o primeiro turno, 3.2);
- a luta começa **longe** ou **perto**, à escolha; passando por 5 ou mais, pode começar **colada**;
- **cada 5 pontos de margem dão uma vantagem de terreno, à escolha, até duas:**

| Vantagem | O que é, na luta (3.8) |
| --- | --- |
| alto | o caçador no alto: +1 no golpe, +2 no tiro, e quem sobe anda 1 casa por ação |
| cerco | o bicho sem saída: não foge; encurralado, luta até o fim (6.7) |
| estreito | uma passagem de um: o bando chega um de cada vez, e o bicho grande luta apertado |
| cobertura | o caçador com cobertura: −4 no tiro e no sopro contra ele |

- **deixar** o bicho que não o viu não custa nada: a procura segue. **Fugir** dele é recuar sem ser visto, largar a caçada e voltar.

9.8 **O bicho que viu o caçador** (o acaso) não é surpreendido, e não há terreno a escolher:
- **atacar:** a luta começa perto;
- **deixar** (ficar onde está): o bicho **investe** pela índole da espécie (9.5), e aí a luta é a mesma; se não investe, vai embora, e a procura segue;
- o que ele vai fazer (investir, vir atrás) é decidido pelo acaso do mundo **quando ele aparece**, e fica escrito: esperar não rola o dado de novo;
- **fugir:** o bicho vem atrás com a chance de investir **mais 20 pontos** (quem corre chama). Se vem, é teste de **Agilidade contra 16 + a Agilidade do bicho, que não rola (37.1)**: a ratazana 29, o lobo 30, o javali e o urso 22, a pantera 37. A fuga soma o povo (o pequenino +8; o anão −4: 19.1). O número contra que a mesa diz é o que o dado enfrenta, já com a Sola Virada (33.16), de quem a tem. Passou, escapou, e a saída acaba. Falhou, foi **alcançado**: a luta começa colada, e **o caçador é o surpreendido**.

Fugir do bicho que viu o caçador (a conta exata; entre parênteses, a de antes):

| Agilidade | a ratazana (29) | o lobo (30) | o javali e o urso (22) | a pantera (37) |
| --- | --- | --- | --- | --- |
| 40 | 32% (44) | 29% (44) | 62% (52) | 12% (36) |
| **50** | **55%** (48) | **50%** (48) | 82% (57) | 25% (40) |
| 60 | 77% (52) | 73% (52) | 94% (62) | 44% (44) |
| **70** | **91%** (57) | **89%** (57) | 99% (66) | 67% (48) |
| 80 | 98% (62) | 97% (62) | 100% (70) | 85% (52) |

**Como ler:** do bicho ligeiro foge quem é ligeiro; do pesado, foge quase todo mundo que não é lento; da pantera, quase ninguém.

9.9 **A luta é a do `ato.py luta`** (5.9), com as paradas e as ordens do capítulo 3. O `caca.py` só monta o cenário e chama o `ato.luta_nova`: a casa são o caçador (comandado pelo jogador) e quem veio junto, com o que vestem hoje, o PV, as feridas e a pena do corpo; o outro lado são os bichos, com a ficha do capítulo 6.
- A luz é a do bloco em que o bicho apareceu: o encontro da noite e da madrugada é uma luta no escuro (3.9).
- Com a luta aberta, a saída não segue e o turno não fecha (5.10).
- A luta roda pelo `caca.py luta "Nome: ordem"`, que é o `ato.py luta roda` e, no fim, faz as contas; ou pelo próprio `ato.py luta roda`, e as contas saem no comando seguinte do `caca.py`, **antes de qualquer outra coisa, vivo ou morto quem comandava**.
- Se o arquivo da luta se perdeu, o comando recusa com uma frase, e o Mestre fecha a saída sem as contas (`caca.py larga "por quê"`).

9.10 **As contas da luta** entram num evento só (`despojo`):
- **bicho morto sai da contagem.** O caído é rematado por quem ficou com o campo; se a casa não ficou com o campo, o caído que não morreu segue vivo. **O que fugiu segue no ermo.**
- **se a casa ficou com o campo, o despojo de cada carcaça entra na carga:** de cada bem, da metade ao inteiro da tabela da espécie (6.11, `bichos.despojo`);
- **o despojo é de quem lutou até o fim.** Reparte-se em partes iguais entre os da casa que acabaram a luta **de pé no campo, ou caídos nele e vivos**. O que sobra da divisão vai, uma unidade a cada um, em roda, a começar por quem comanda. **Quem saiu da luta antes do fim** (recuou para fora dela, 3.15; fugiu; rendeu-se) **não leva nada**, nem que seja quem comanda a saída. Sozinho, o caçador que ficou com o campo leva tudo, como sempre;
- **o núcleo do chefe entra no Livro de Itens** (2.1) no mesmo evento: `de` é a espécie; o dono é quem comanda a saída, se lutou até o fim, ou o primeiro dos que ficaram (e `onde` fica vazio: peça com dono não está largada); a história diz o dia, o bicho e o ermo. O abate e o feito (9.14) vão para o mesmo;
- **quem perde o campo deixa a carcaça no mato:** nada entra em carga nenhuma. O núcleo do chefe que morreu assim nasce no ermo: sem dono, solto, com `onde` no ermo;
- **quem perdeu e vive volta na hora.** O que foi deixado por morto (caiu e não morreu, 3.13) volta arrastando-se: 1 bloco a mais. Quem ficou com o campo pode seguir a procura;
- **quem morre no ermo fica lá com tudo o que era dele** (5.11): as peças, as guardadas e os núcleos também, ficam soltas no ermo; a carga e a prata, no chão;
- **quem passa num rastro naquele ermo acha o que está solto:** o núcleo da carcaça que ninguém abriu e a peça largada passam a ser dele. **Só o que está solto:** se o lugar tem loja, a prateleira não é achado;
- **o que era de um morto não muda de mão sozinho** (5.11). Quem passa num rastro **acha o corpo** e lê o que ficou com ele (as peças, a carga, a prata), uma vez por saída, e não fica com nada. Quem fica com o quê é decisão de cena, e o Mestre registra por evento. Levar gente para morrer e voltar para apanhar o que era dela não é renda: é uma cena, com quem cobra.

9.11 **A presa ferida.** O bicho que foge **com ferida aberta** deixa sangue. Quem ficou com o campo pode segui-lo **na hora, sem gastar bloco**:
- o teste é o do rastro da espécie, **6 mais fácil**; e **3 mais difícil** a cada perseguição já feita naquele bloco (a presa ganha distância);
- passou: acha **o mesmo bicho, com o PV e as feridas com que fugiu**, e viu primeiro (a margem dá a posição, como em 9.7);
- falhou, seguiu a procura, ou voltou: perdeu-o. O bicho segue na contagem, e na próxima vez é um bicho inteiro;
- **é agora ou nunca:** se o relógio andou, o sangue esfriou.

9.12 **A coleta** (minério, madeira, erva) é uma saída como a da caça, com blocos pesados. Um teste por bloco: **2d20 + os dados e o bônus do atributo + maestria de coleta**, com a pena do corpo e o povo (o anão +12 no metal e −4 na erva; o gnomo −6 no metal e na madeira: 19.1), contra **o número da matéria + 8 × o que falta dela** (1 − o que há ÷ teto).
Com o veio cheio: **Comum 23, Incomum 32, Rara 52**, e mais 20 a cada categoria acima.

| Matéria | Atributo | O bloco que passa rende | Volta por dia (do teto) |
| --- | --- | --- | --- |
| minério (`metal:N`) | Força | 1 | 0,4% |
| madeira (`madeira:N`) | Força | 2 | 2% |
| erva (`erva:N`) | Percepção | 1 | 4% |

- **O bloco que passa rende o da tabela, e só isso.** Passar por muito não rende mais. **O bloco que falha não rende nada.**
- **A matéria pede mão.** É tranca, não conselho: sem a mão, o comando recusa antes de gastar a saída, e diz a mão que a matéria pede, quantos blocos de coleta a pessoa tem e quantos faltam. Quem não tem a mão pode levar quem tem: tira o coletor contratado (`tira=ID`, 38.5).

| Matéria | A mão que pede (a maestria de coleta) |
| --- | --- |
| Comum | Leigo: qualquer um tira |
| Incomum | Iniciante (40 blocos de coleta) |
| Rara | Treinado (160 blocos) |

- **A borda só dá matéria Comum.** A Incomum e a Rara só há do interior para cima (9.15).
- **Nunca se tira mais do que há:** o que acabou, acabou. O que se tira sai do `coleta` do ermo e entra na carga **no mesmo evento**. Saiu a última com blocos ainda por fazer: a saída para e pergunta (`segue` ou `volta`); nenhum bloco se gasta no vazio sem você querer.
- Em todo bloco de coleta o acaso rola (9.5): quem corta lenha não está olhando o mato.

Quanto se acerta por bloco, com o veio cheio (a conta exata do dado; entre parênteses, a de antes). A trava da mão segue: a Incomum pede Iniciante, a Rara pede Treinado.

| Quem | Comum (23) | Incomum (32) | Rara (52) |
| --- | --- | --- | --- |
| Leigo, atributo 50 | 79% (era 77) | a mão não deixa | a mão não deixa |
| Iniciante, 50 | 85% (83) | 50% (52) | a mão não deixa |
| Treinado, 50 | 90% (89) | 59% (62) | 6% (29) |
| Treinado, 60 | 98% (91) | 80% (66) | 12% (32) |
| Treinado, 70 | 100% (93) | 93% (70) | 25% (36) |
| **Treinado, 75** | 100% (93) | 97% (70) | **35%** (36) |
| Treinado, 80 | 100% (95) | 99% (74) | 45% (40) |
| **Treinado, 90** | 100% (96) | 100% (77) | **67%** (44) |
| Mestre, 75 | 100% (96) | 99% (77) | 43% (44) |
| Mestre, 90 | 100% (98) | 100% (83) | 74% (52) |

**Como ler:** a Comum e a Incomum são de quem tem a mão; a Rara é de quem tem a mão **e o corpo**. O coletor de atributo mediano quase não tira a Rara: contrata-se quem tem.

9.13 **A virada do dia** (`caca.virada`), em todo lugar com teto:
- **os bichos criam devagar:** de cada espécie nascem, por dia, contagem × cria × (1 − contagem ÷ teto). A cria é 4% (Comum), 2,5% (Incomum), 1% (Raro para cima). Nunca passa do teto;
- **com menos de dois, a espécie não cria:** espera um casal de fora, que vem, em média, a cada 60 dias (Comum), 100 (Incomum) ou 180 (Raro para cima). **Espécie caçada até o fim some por muito tempo;**
- **o chefe não cria:** morto, nasce outro, em média, em 180 dias (Épico) ou 364 (Único). O Lendário não nasce de novo;
- **a matéria volta** pela fração da tabela (9.12), até o teto.

A parte quebrada de cada conta vira a chance de mais um, pela sorte do mundo: mesma semente, mesmo ermo.

9.14 **A maestria de caça e a de coleta** (`maestria.caça`, `maestria.coleta`) sobem por blocos, como a das armas (5.5): 40 blocos de procura (ou de coleta) fazem um Iniciante; 160, um Treinado; 500, um Mestre; 1.500, um Lendário. A de caça soma no rastro; a de coleta soma no teste da coleta e é a mão que a matéria pede (9.12).
De Mestre para cima os blocos não bastam: pede o **feito**. Na caça, ficar com a carcaça de um bicho Raro (para Lendário, Épico). Na coleta, ter tirado matéria Rara com a própria mão.

9.15 **Povoar um ermo** (`caca.povoa`, o gerador ou o Mestre): o habitat e o perigo (1, a borda; 2, o interior; 3, o coração) dão as espécies que vivem ali, cada uma no teto, e a matéria.

| Habitat | A borda | O interior, além disso | O coração, além disso |
| --- | --- | --- | --- |
| floresta | corça 80, javali 40, lobo 12, surucucu 8, urso 3 | pantera 2, aranha 6 | |
| campo | corça 80, lobo 12 | | |
| brejo | ratazana 90, javali 40, surucucu 8 | trasgo 2 | basilisco 1, hidra 1 |
| serra | lobo 12, urso 3 | pantera 2, grifo 2 | serpe 1, dragão 1 |
| caverna | ratazana 90, urso 3 | aranha 6, trasgo 2 | basilisco 1 |
| ruína | ratazana 90, surucucu 8 | aranha 6, trasgo 2 | basilisco 1, serpe 1, hidra 1, dragão 1 |

| Habitat | A matéria da borda (o teto) | No interior, além disso | No coração, além disso |
| --- | --- | --- | --- |
| floresta | madeira Comum 200, erva Comum 60 | madeira Incomum 20, erva Incomum 10, madeira Rara 4, erva Rara 3 | |
| campo | erva Comum 80, madeira Comum 40 | erva Incomum 8 | |
| brejo | erva Comum 90, madeira Comum 60 | erva Incomum 20, erva Rara 5 | |
| serra | minério Comum 150, madeira Comum 60 | minério Incomum 20, minério Raro 5 | |
| caverna | minério Comum 100 | minério Incomum 30, minério Raro 6 | |
| ruína | minério Comum 40, erva Comum 30 | minério Incomum 10 | minério Raro 4 |

**A borda só dá matéria Comum.** A Incomum e a Rara só há do interior para cima, onde o bicho também é pior.
**O bicho raro é contado:** uma floresta inteira tem duas panteras e seis aranhas, e cada uma que morre leva meio ano para voltar.

9.16 **Na mesa.** O `caca.mesa` põe na `MESA.md`: os ermos vizinhos e o que se sabe deles (a fartura, em palavras, e a mão que cada matéria pede, se o personagem não a tem), a mão de caça e de coleta, a conta do rastro e a da coleta (as mesmas que o dado soma), a saída aberta e o que falta decidir, e o resumo dos bichos dali (`bichos.mesa`, sem os chefes). **A contagem não sai na parte pública:** o `caca.so_mestre` a põe na seção SÓ O MESTRE da página, com os chefes, a chance do acaso e o que os mortos deixaram no ermo. A saída que ficou aberta no fim do turno vai também para o `RETOMAR.md`.

9.17 **Medido** (`python3 provas_caca.py`; 38 de 38: as 30 de antes, as duas de quem vai junto (9.2), as cinco da gente a soldo (38.6) e a da fuga com o peso novo (9.8)). O dado é o de verdade: as medidas mudam de uma rodada para outra. A coluna "Medido" diz o centro do que se viu ("cerca de") e, entre parênteses, a faixa vista em 23 rodadas do banco (15 da medida, 5 da conferência, 3 do acerto). **Uma rodada nova pode sair um pouco fora da faixa vista; o que não pode é sair da meta.**
O robô caçador: nível 10, gente gerada, de arco, espada de reserva, cota e elmo de malha, tudo Comum, no ermo de começo (a borda da floresta). Vive de verdade: dorme na cama e paga, come e paga, vende o despojo na loja (a 60%) e manda consertar o que veste. Procura corça, e a encurrala sempre que o rastro lhe dá o cerco.

| O que se mede | Meta | Medido (75 vidas de 30 dias por rodada) |
| --- | --- | --- |
| o caçador tira por dia, com o despojo ao preço de base | 1,5 a 4 diárias (a diária: 4 de prata) | cerca de 2,1 diárias (visto de 1,95 a 2,19) |
| o mesmo robô sai ferido ou morto | em 2 a 12% das saídas | em cerca de 4,5% (visto de 3,6 a 5,6%); morrem cerca de 17 de 75 em 30 dias (visto de 8 a 24) |
| o mesmo robô, afoito, morre em 30 dias | em 70% das sementes, ou mais | em 100%, em todas as rodadas; a metade até o Dia 2 |
| caçar 60 corças derruba a contagem, e o rastro fica mais difícil | sim | de 80 para cerca de 40 (visto de 31 a 46); o rastro, de 23 para cerca de 29 |
| e a espécie volta a nove décimos do teto (medido do teto menos os 60) | em 30 a 120 dias | em cerca de 85 dias (visto de 68 a 98); de onde o caçador a deixou, em cerca de 47 (visto de 36 a 63) |
| nenhuma contagem negativa; o núcleo do chefe no Livro, com `de` e `onde` | sim | 150 vidas por rodada, nenhuma; sim |
| o que sai do ermo é o que entra na carga | em toda vida | 150 vidas, cerca de 2.100 bichos por rodada, nenhuma conta aberta |
| **o despojo é de quem lutou até o fim** (prova nova do acerto) | partes iguais entre os que ficaram; quem saiu da luta, nada | três desfechos postos à mão e um caminho com o dado de verdade (quem comanda manda o grupo atacar e recua para fora da luta): a carga dele não muda |
| **o que era do morto não muda de mão sozinho** (a prova QUEM MORRE NO ERMO, refeita) | quem passa num rastro acha o corpo e não fica com nada | as 6 peças, a carga e os 250 de prata seguem no chão; por um evento do Mestre, passam |
| **atrás de chefe, a rolagem do rastro é oculta** (a prova O ALVO QUE NÃO VIVE ALI, estendida) | a saída inteira igual, haja ou não um chefe | com o dado preso, o mesmo texto nos três mundos (nunca houve serpe, há uma, houve e morreu); o número (45, 33 e 45) só com o Mestre |

**O que a meta não mede, e a mesa sente.** Na loja, o que o caçador tira vale cerca de 5 de prata por dia (visto de 4,6 a 5,2); o conserto leva perto de 0,7; a cama e a comida, 3. **No bolso dos que chegam vivos fica cerca de +1,2 por dia** (visto de +1,0 a +1,4; o diarista fica com +1,00), e morre, em média, um em cada cinco no mês. O cauteloso, que só encurrala a corça sozinha e do alto, tira cerca de 1,8 diária (visto de 1,7 a 1,9) e fere-se em cerca de 1,7% das saídas (visto de 1,0 a 2,6%: quase sempre abaixo da faixa). A caça de começo paga pouco mais que a diária, e mata: o jogador decidiu que fica assim (é para quem aceita o risco).

**A coleta: as metas K1 a K4.** O robô coletor de começo é o mesmo homem do caçador (nível 10, o mesmo conjunto Comum), Leigo em coleta, com a mesma vida: come, dorme, paga a cama, vende na loja, e sai uma vez por dia, de manhã, por dois blocos de coleta.
É ganancioso: tira sempre a matéria que mais vale por bloco, das que a mão dele tira (o preço de base vezes o que o bloco rende em média, pela conta exata do dado). Do bicho que aparece, foge; da presa, só sai de perto. Conta-se a matéria que chega em casa: o despojo de uma luta forçada não é coleta.
Em K1 e K2, o robô coletor tem Agilidade 50 (com a de 78 que ele tinha, hoje foge do lobo em 94 de 100 e não se fere nunca: a meta das feridas não media mais nada).

| O que se mede | Meta | Medido (o centro, e a faixa vista em 23 rodadas) |
| --- | --- | --- |
| **K1**, na borda da floresta, em 30 dias: o que ele tira, ao preço de base | 1,0 a 2,0 diárias por dia | cerca de 1,5 (visto de 1,44 a 1,56; 50 vidas por rodada; só madeira Comum) |
| e sai ferido ou morto | em 0,3 a 4% das saídas | em cerca de 1,4% (visto de 1,0 a 1,8%); morrem cerca de 14 de 50 (visto de 9 a 20) |
| **K1**, na borda da serra | 1,0 a 2,0 diárias por dia | cerca de 1,34 (visto de 1,31 a 1,36; 150 vidas por rodada; madeira Comum enquanto há, depois minério) |
| e sai ferido ou morto | em 0,3 a 4% das saídas | em cerca de 0,7% (visto de 0,4 a 0,9%: perto do chão da meta); morrem cerca de 26 de 150 (visto de 17 a 31) |
| **K2**, o mesmo robô, sozinho no mesmo ermo, dos dias 91 a 120 | 0,7 a 2,0 diárias por dia | floresta: cerca de 1,6 (visto de 1,38 a 1,71); serra: cerca de 1,18 (visto de 1,10 a 1,23; já Treinado em coleta) |
| **K3**, o Leigo de começo acerta o bloco de matéria Rara | em 15% ou menos | em 0%: o comando recusa (a matéria Rara pede mão de Treinado) |
| o bloco que falha | não rende nada | não rendeu nada, em nenhuma rodada |
| o Treinado de Força 75 acerta o bloco de matéria Rara; o de Força 90 | em 33 a 45%; em 50 a 67% | em 35%; em 67% (a conta exata) |
| **K4**, na vila de teste, a saída de coleta mais longa (4 blocos: um dia inteiro), vendendo tudo o que tirou | no máximo 12 de prata, no pior caso de 200 vilas | 9 de prata no pior caso, em todas as rodadas (8 de madeira Comum); em média, cerca de 6,5 (visto de 6,3 a 6,8) |
| **a vila de teste segue a tabela** (prova nova do acerto) | a matéria da mata igual à da tabela (9.15), nos três começos; a gente com os blocos da mão que tem; o estado inteiro | sim, nos três |

- **Por que a floresta nunca passa de 2 diárias:** dois blocos por dia, 2 de madeira por bloco, 2 de prata cada uma: 8 de prata, se nenhum bloco falhar.
- **No ermo de borda, o que o robô tira volta:** no Dia 120 a floresta segue com 200 de 200 de madeira; a serra tem perto de 140 de 150 de minério, e a madeira dela (60) fica rala, perto de 8.
- **O que a meta não mede, e a mesa sente.** Na loja isso dá cerca de 2,9 de prata por dia na floresta e 2,6 na serra (a loja paga 60%, o preço cede um pouco e o troco arredonda para baixo); a cama e a comida levam 3.
  **No bolso, o coletor de começo fica no zero a zero:** perto de zero na floresta (visto de −0,1 a +0,1 por dia), cerca de −0,35 na serra (o diarista fica com +1,00). E morre: de um em cinco a dois em cinco por mês na floresta, perto de um em seis na serra. Quase toda saída ruim é morte, porque o bicho que alcança quem foge pega pelas costas.
- **Sem julgar (não é meta): o Treinado no interior.** O mesmo homem, já Treinado em coleta, ao lado de um ermo de interior, em 30 dias (10 vidas por rodada):
  no interior da serra, cerca de 7 diárias por dia ao preço de base (visto de 6,5 a 7,5), cerca de +19 de prata por dia no bolso (visto de +17 a +21), ferido ou morto em até 1,1% das saídas, e morreram de nenhum a 3 de 10;
  no interior da floresta, cerca de 8,5 diárias (visto de 6,6 a 9,8), cerca de +30 no bolso (visto de +25 a +35), ferido ou morto em 0,4 a 3,7% das saídas, e morreram de 1 a 5 de 10.
  São dez vidas por rodada: estes números balançam mais que os das metas.
  É a matéria Incomum e a Rara do primeiro mês; a Rara, vendida numa vila que não tinha nenhuma, onde o preço nasce perto do teto (8.2). Se é muito, decide o jogador.

### O que a etapa 2 não resolve (fica dito)

- **Só quem está em cena age.** Os caçadores do povo, os fregueses e os rivais são das etapas 3 e 5. Ninguém além do personagem compra peça: a prateleira não escoa. Com a loja pagando 40% pelas peças e com o balcão cheio depressa (8.8), quase nenhuma peça nova paga a própria matéria na loja de uma vila: forja-se para vestir, não para vender, até haver freguês.
- **Gente sem rotina.** O relógio é um só e o tempo passa para o personagem, aja quem agir; quem não é o personagem descansa em casa quando não está em cena (5.14). Mas ninguém além do personagem tem rotina: não acorda, não trabalha, e o descanso em casa não gasta prata nem comida do lugar (o personagem paga a cama e a refeição; o companheiro, não). **Quem sai todo dia não sara:** dois blocos em casa zeram a fome, o sono e o cansaço de quem vai junto, mas a noite de cura e o dia de repouso da ferida pedem um dia inteiro sem ser chamado; o personagem, que dorme toda noite, recupera um décimo do PV por noite. A rotina de verdade é da etapa 3.
- **Não há viagem.** O ermo é o vizinho, a um número fixo de blocos.
- **Não há peso.** A carga não tem limite, e a comida não estraga: quem compra na colheita e vende na entressafra ganha de 38 a 62% em meio ano, sem trabalho e sem risco.
- **A taverna tem preço fixo:** 1 de prata o ano inteiro. O mercado sabe dizer o que a refeição valeria no dia (`mercado.refeicao`), e ninguém cobra isso ainda.
- **A prata do lugar não se repõe.** Uma vila de 400 tem 2.000: quatro peças Raras de tipos diferentes, achadas na descida e vendidas no mesmo dia, levam 1.093 (432, 302, 211 e 148: o balcão, 8.8; a peça achada ocupa um lugar). Forjadas por quem vende, 564 (432, 103, 24 e 5): a obra Rara ocupa quatro lugares, e numa vila a segunda só volta a valer inteira 40 dias depois.
- **A coleta de quem já tem mão não tem meta.** A de começo tem (K1 a K4, 9.17). A do Treinado no interior foi só medida: rende de 6,5 a 9,8 diárias por dia no primeiro mês.
- **O povo não passa fome,** e o bicho não vem à vila: é das frentes.
- **O céu** do bloco em que o bicho apareceu vale na luta (capítulo 41); o escuro entra sozinho.
- **A morte não tem herdeiro** (etapa 6). Na vila e no ermo, quem fica com o que o morto largou é decisão de cena, por evento (5.11).
- **A caça de começo é para quem aceita o risco** (decisão do jogador). No bolso sobra ao caçador o mesmo que ao diarista, um em cada cinco morre no mês, e a corça escoiceia em vez de fugir. Fica assim.
- **Quem vai junto pede paga** (a decisão do jogador, no Dia 310: 38.2 a 38.4), menos a família, o companheiro, o da mesma guilda e quem faria tudo por ele. A parte do despojo continua sendo dele.

---

## 10. Os dons e os talentos (etapa da magia)

10.1 **Dois botões na pessoa, para todo caminho.** O **talento** diz a pressa de aprender e até onde a mão sobe; não soma em conta nenhuma. O **dom** diz o poder: soma na conta como maestria que ninguém treinou. Os dois nascem com a pessoa e não mudam. Quem não tem nada de especial é a pessoa de antes desta etapa: os blocos de sempre, a conta de sempre.

10.2 **Os caminhos (16).**

| Tipo | Caminhos | O que o talento apressa |
| --- | --- | --- |
| mãos de arma | `fio` (adaga, espada, machado, montante) · `haste` (lança, alabarda) · `peso` (maça, martelo, malho) · `tiro` (arco, besta) | os blocos de treino de cada arma daquela mão |
| ofícios | `forja` · `couro` · `caça` · `coleta` · `comércio` · `cura` · `alquimia` · `encanto` | os blocos de bancada, de procura, de coleta; os dias de negócio |
| tradições | `arcano` (o mago) · `fé` (o clérigo) · `verde` (o druida) · `pacto` (a bruxa) | os blocos de estudo da tradição e de cada feitiço |

O soco não é de mão nenhuma. A ficha só guarda o que não é Comum: `talento: {"fio": 1, "arcano": -1}`, `dom: {"forja": 2}`.

10.3 **O talento.**

| Grau | Nome | Blocos de cada grau de maestria | Nas armas (Iniciante, Treinado, Mestre, Lendário) | Até onde a mão sobe | Quantos nascem assim, por caminho |
| --- | --- | --- | --- | --- | --- |
| −2 | Negado | o dobro | 80 · nada | Iniciante | 2 em 100 |
| −1 | Lerdo | uma vez e meia | 60 · 240 · 750 · nada | Mestre | 10 em 100 |
| 0 | Comum | os de sempre | 40 · 160 · 500 · 1.500 | Lendário | 76 em 100 |
| +1 | Jeitoso | dois terços | 27 · 107 · 334 · 1.000 | Lendário | 10 em 100 |
| +2 | Prodígio | a metade | 20 · 80 · 250 · 750 | Lendário | 2 em 100 |

- Os blocos arredondam para cima. O feito que Mestre e Lendário pedem não muda: o talento apressa os blocos, não dispensa o feito.
- Vale em toda escada: as armas, a forja e o couro (50, 150, 375, 1.000 de bancada), a caça e a coleta, o comércio (os dias de negócio), a alquimia e o encanto (a tabela da forja) e as tradições (a das armas).
- O teto não tira o que a pessoa já tem: só a impede de subir mais. Quem chega ao teto com os blocos de cima lê "a mão não sobe mais: o talento para em Mestre".
- Qualquer um aprende magia: o Negado também, até Iniciante, com o dobro dos blocos.

10.4 **O dom.**

| Grau | Soma na conta do caminho | Quantos nascem assim |
| --- | --- | --- |
| Dom | +1 | 45 em 1.000 pessoas |
| Grande Dom | +2 | 5 em 1.000 pessoas |

A pessoa tem no máximo um. O caminho sai do dado entre os 16, com peso 3 onde ela já é Jeitosa ou Prodígio. Cada caminho tem o seu nome à mesa (a mão do fogo, o faro, a língua do negócio, a mão que fecha, a centelha, a graça...).

| Caminho | Onde o dom soma | O que não dá |
| --- | --- | --- |
| mão de arma | no acerto com as armas dessa mão; e metade na Defesa | a ação e a reação a mais (são da maestria) |
| tradição | na Conjuração; metade na Firmeza; o mesmo na Mana | abrir feitiço de grau maior |
| ofício de bancada (forja, couro, alquimia, encanto) | no teste da obra, como um preparo que nasce com a pessoa: **preparo e dom juntos não passam de +8** | a chance da Lendária não sobe: o melhor ferreiro possível já tem o preparo cheio: o dom não muda a chance dele |
| caça, coleta, cura | no teste do rastro, da coleta, do tratamento | a mão que a matéria pede |
| comércio | 2,5 pontos (Dom) ou 5 (Grande Dom) no que a loja paga, sem passar de 80% pelos bens e 60% pelas peças | |

O dom de tradição soma também na Mana máxima de verdade; a mesa só mostra a Mana que a pessoa conhece, sem o dom que ela ainda não viu (na MESA, na ficha e no quadro da luta).

10.5 **Como nascem.** Pelo dado do mundo (mesma semente, mesma gente): um d100 por caminho (até 2, Negado; até 12, Lerdo; até 88, Comum; até 98, Jeitoso; 99 e 100, Prodígio) e um d1000 para o dom (até 5, Grande Dom; até 50, Dom). **O personagem do jogador** escolhe uma **inclinação**: naquele caminho o d100 rola duas vezes e vale o melhor (Jeitoso ou mais: perto de 23 em 100, em vez de 12). O personagem humano escolhe ainda uma **segunda inclinação**, que vale como um caminho forte (19.5): o d100 rola três vezes, e ali ele não nasce Lerdo nem Negado. A vila de teste nova nasce assim (`vila_teste.py PASTA ... inclinacao=CAMINHO`); quem já existia ganha os seus pelo `vila_teste.py magia`.

10.6 **Ninguém nasce sabendo.**
- **O talento aparece fazendo:** 20 blocos no caminho depois de rolado, a MESA, em "Você", diz: "Com as armas de fio você pega depressa (Jeitoso): o que os outros firmam em 160 blocos, você firma em 107." Antes disso, só o Mestre sabe.
- **O dom fica escondido** até o primeiro teste em que foi ele que fez a diferença. Escondido, ele entra no dado, mas não na conta que vai à mesa: a mesa vê o total sem ele, e o veredito é o mesmo. Quando decide, a saída diz "sem o dom, não passava" (ou "saía pior", na bancada), e a MESA passa a dizê-lo. **Na forja e no couro (a Lei do Valor), ele decide também quando muda o número de efeitos da faixa** (7.3): "sem o dom, saía com menos efeitos" (um Treinado com Dom +1 se mostra em 2,2% das obras pela categoria e em 5,0% pela faixa; com Grande Dom, 4,4% e 10,1%); **e quando muda só o cheio que a peça guarda**: "sem o dom, saía com menos cheios" (a soma que a mesa mostra tem de bater com o que a peça leva; em mais 4,9% das obras com Dom +1, e 9,6% com Grande Dom). Na luta, o golpe que só passou por causa dele diz "acerta por pouco: sem o dom, errava". No comércio, a primeira venda em que ele pagou a mais diz "o comprador paga mais do que costuma: você tem jeito para o negócio". Também se mostra quando alguém o lê (o feitiço `ler`, ou um clérigo).
- Dos outros, a MESA não diz nada; o SÓ O MESTRE mostra o talento e o dom de quem está com o personagem.

10.7 **Dentro da lei "o item decide"** (medido no banco, 4.000 lutas por linha, nível 50, tudo Raro; com 8.000: o Dom 56%, o Grande Dom 61%): o Dom contra o gêmeo vence de 51 a 58%; o Grande Dom, de 54 a 64%; o Grande Dom contra o gêmeo com a arma uma categoria acima, até 15%; o Mestre com Grande Dom contra o Lendário sem dom, de 42 a 58%. O Grande Dom vale um grau de maestria e nada mais; uma categoria de peça vale muitas vezes isso.

10.8 **A escada pelo talento** (a conta dos blocos: 3,5 blocos de bancada por dia; a obra só abre com a mão que pede; 2 blocos de treino de arma por dia):

| Talento na forja | A 1ª obra Rara fecha no dia | Épica | Única | Lendária | Mestre numa arma |
| --- | --- | --- | --- | --- | --- |
| Negado | 32 | não abre | não abre | não abre | nunca |
| Lerdo | 24 | 72 | 184 | não abre | Dia 375 |
| Comum | 17 | 51 | 131 | 356 | Dia 250 |
| Jeitoso | 13 | 37 | 95 | 260 | Dia 167 |
| Prodígio | 10 | 30 | 77 | 213 | Dia 125 |

O prodígio anda uma categoria à frente do comum em boa parte do caminho, e nunca duas. O que tranca segue sendo o núcleo e a mão.

10.9 **A cena.** Zeca, o aprendiz da forja, tem um Grande Dom que ninguém conhece. Na primeira adaga, os dados dão o bastante para a conta da mesa errar por 1; o dom (preparo 4 e dom 2, dentro do teto de +8) faz passar. A saída diz: "Foi o dom que fez a diferença: há alguma coisa nas mãos de Zeca." A partir dali a MESA dele diz "Há alguma coisa em você: a mão do fogo (a forja), um Grande Dom".

---

## 11. A magia na luta (etapa da magia)

Este capítulo diz como a magia entra na luta: quem lança, a conta, a Mana, o tempo de lançar, o que dá errado, os estados com prazo, a poção bebida na luta, a peça encantada, os nove traços novos e as fases do chefe. Os números moram no `tabelas_magia.py` (os da luta) e no `tabelas.py` (a base comum: os feitiços, o foco, a guarda, a Firmeza, a Mana e a cura). A regra mora no `magia.py`, e o `luta.py` a chama.

**A pessoa comum é a de hoje.** A magia só liga numa luta em que alguém traz feitiço, uma Arte grande (29.11), foco, amuleto, peça encantada, poção, elixir, veneno na lâmina, traço novo, fases ou pena de maldição. A luta sem nada disso é a de sempre, dado por dado (conferido com semente fixa).

### 11.1 Quem lança

Lança quem sabe feitiços: gente, povo (goblin, orc...) ou bicho com o traço **lança**. Cada feitiço é de uma tradição (o mago, `arcano`; o clérigo, `fé`; o druida, `verde`; a bruxa, `pacto`); a luz é de todas.

- **A Conjuração** (o acerto de quem lança) = a mão da tradição do feitiço + o dom nela + metade do bônus do atributo dela (arcano e pacto: Afinidade; fé: Vontade; verde: Percepção) + o bônus do foco. A pena do corpo (fome, sono, cansaço, maldição) entra, como em todo teste.
- **O foco** é a arma de quem lança: varinha e cajado (arcano), cajado (verde), símbolo (fé), talismã (pacto). O cajado vale 1,25, como toda arma de duas mãos. Foco de outra tradição rende uma categoria abaixo. Sem foco, lança-se com as mãos: como foco Comum, com −4. Faltou o atributo que o foco pede: −1 na Conjuração a cada 5 pontos.
- **As mãos do foco.** A varinha, o símbolo e o talismã vão na mão do escudo: lança-se de arma e escudo. O **cajado pede as duas mãos**: ele é a arma (bate como maça leve, 1d6 de impacto, com a mão de maça; apara com o bônus da categoria); a arma de antes fica de reserva e o escudo não entra.
- **O bicho que lança** usa o corpo como foco (a categoria dele) e o instinto como mão.
- **A mão é conselho, não tranca.** Cada grau pede uma mão (grau 1, Iniciante; 2, Treinado; 3, Mestre; 4, Lendário). Abaixo dela o lance é **forçado**: −4 por grau de mão que falta.

### 11.2 A conta (a do aço, linha por linha)

| | O aço | A magia |
| --- | --- | --- |
| quem bate | o acerto | a Conjuração |
| contra | a Defesa | o que **voa** (seta, lança de fogo, raio, castigo, espinho, sangria): a Defesa inteira, como um tiro. A **área** (bola de fogo): a Defesa sem escudo e sem arma. O que **prende, assusta ou amaldiçoa**: a **Firmeza** |
| o tamanho | dado × 4 × valor da arma ÷ proteção da parte | dado × 4 × valor do foco ÷ **guarda** × força do feitiço (1 + 0,03 por ponto de bônus do atributo da tradição) |
| a proteção | a armadura da parte atingida | **a guarda**: o amuleto, ou 0,6 do valor da armadura do tronco, o que for maior (sem nada, um terço). O material e a parte do corpo não contam |
| crítico | dados em dobro, proteção pela metade | dados em dobro, guarda pela metade |

- **A Firmeza** (a Defesa da cabeça) = 22 + metade do bônus de Vontade + metade da maior mão da pessoa + metade do dom de tradição + o melhor entre o bônus do amuleto e metade do bônus da armadura do tronco; mais o **calejo**: cada controle que pega soma 4 até o fim da luta (ninguém fica preso a luta inteira).
- O feitiço que voa sente o tempo, o alto, a cobertura e a gente no caminho, como um tiro. O feitiço que tira um quarto do PV abre ferida, numa parte sorteada; o resto (o sangue, a queda, a moral) é o de sempre.
- **O amuleto gasta:** 1 por luta em que guardou, e 1 a cada feitiço de foco maior que ele. **O foco gasta** 1 por luta em que lançou e 1 a cada retrochoque. A zero, não valem. O desgaste volta ao estado como o das outras peças.
- **A sintonia:** foco e amuleto Épicos ou melhores ocupam lugar, como toda peça alta; **toda peça encantada ocupa lugar, de qualquer categoria**. A que dorme rende uma categoria abaixo, e o encanto dela não sai.

### 11.3 A Mana

- O máximo: (Afinidade + Vontade) ÷ 10 + a mão da tradição + o dom nela. O custo é o do `tabelas.FEITICOS`: 2 por grau (o truque, 1); o que prende, afugenta, amedronta ou cura, de grau 1, custa 3 (prender, raízes, afugentar, medo, cura); a área, 2 a mais (a bola de fogo e a guarda, 6). A luz e a névoa custam 1 por rodada para durar.
- **Na luta, volta 1 no começo de cada turno** de quem lança (de quem sabe feitiço; quem não sabe, como o guerreiro que paga uma Arte grande, não ganha Mana na luta).
- **Lançar no osso:** sem Mana, só por ordem do jogador (`osso`): cada ponto que falta custa 5% do PV máximo, e o lance é forçado.
- O que sobrou volta ao estado no fim da luta.

### 11.4 O tempo de lançar e o que dá errado

| Grau | Ações | Observação |
| --- | --- | --- |
| truque e grau 1 | 1 | |
| grau 2 | 2 (o turno inteiro) | |
| grau 3 | 2, e **longo**: sai no começo do turno seguinte | quem canaliza e apanha testa a concentração |

- **Lançar com o inimigo colado** dá a ele um golpe livre. Se o golpe fere, quem lança testa a concentração; falhou, o feitiço se perde (a Mana já foi).
- **A concentração:** 2d20 + bônus de Vontade + mão da tradição contra 28 (32 se o golpe abriu ferida). Quem cai, vai ao chão, fica atordoado ou é agarrado perde o feitiço longo sem teste.
- **O retrochoque:** dois 1 no dado (1 lance em 400); no lance forçado, basta um 1 (1 em 10). Quem lança vai ao chão, perde 1 ação, e o foco perde 1. No forçado, leva ainda o próprio feitiço contra a própria guarda.
- A armadura cobra o fôlego dela na rodada em que se lança, como quando se golpeia. Lançar não gasta fôlego.

### 11.5 Os estados com prazo (lista fechada)

| Estado | O que faz | Quanto dura |
| --- | --- | --- |
| preso (prender, raízes) | não anda, não recua, não troca de lugar; bate e lança | 2 turnos dele |
| guardado (escudo) | +4 na Defesa | 4 turnos dele |
| benzido (bênção) | +2 no acerto, +2 na coragem | até o fim da luta (o brado do chefe: 3 rodadas) |
| mau-olhado | −4 no acerto, na Defesa e na Conjuração | até o fim da luta |
| com seiva | volta 5% do PV por rodada | 5 rodadas |
| com a Mana atada (nó) | a Mana não volta, e cada feitiço custa 1 a mais | 4 turnos dele |
| guardado pela fé (guarda) | conta como tendo amuleto da categoria do foco | 4 turnos dele |
| cego | −4 no golpe, −8 no tiro e no feitiço que voa | o prazo de quem o pôs |
| com fúria (poção) | +2 no acerto e −2 na Defesa, se a arma é até a categoria da poção | 5 rodadas |
| enjoado (poção a mais) | −2 em tudo | até o fim da luta |

- **As penas de magia não somam:** de mau-olhado, veneno e maldição vale a pior. Essa pior soma com a pena do corpo.
- **O campo:** a luz tira o escuro e a névoa põe neblina ou lama (da segunda leva: o aguaceiro põe a chuva, a sombra põe o escuro: 40.2), enquanto quem lançou paga 1 de Mana por rodada e está de pé. Valem para os dois lados.
- **O medo e o afugentar:** se o lance pega a Firmeza, o alvo testa a coragem contra 26 (o afugentar, só no bicho que não é chefe). Quem o jogador comanda só fraqueja, e a luta para.

### 11.6 Os feitiços na luta

Os nomes, as tradições, os graus e o custo são os do `tabelas.FEITICOS`. Na luta:

- **arcano:** seta (1d8, a 8 casas) · prender (preso 2 turnos) · escudo (em si ou num aliado a 4 casas) · lança de fogo (2d8; a ferida que abre queima 5 rodadas) · bola de fogo (1d8 em até 4 na casa escolhida, amigo ou inimigo) · raio (2d10, longo; se abre ferida, atordoa 1 ação).
- **fé:** cura (1d8 × 6 × 3 elevado a categoria do foco menos categoria da ferida mais funda; com o teto do dia) · bênção · amparo (estanca o sangue, tira veneno até a categoria do foco, firma quem caiu) · castigo (2d8 em quem é maldito: amaldiçoado, com peça maldita, que amaldiçoa ou imaterial; 1d4 nos outros) · guarda (até 4 na casa de quem lança).
- **verde:** raízes (preso 2 turnos) · espinho (1d6 e veneno: um quarto do golpe por 3 rodadas) · névoa (neblina ou lama) · afugentar · seiva · chamar (longo; só num ermo contado: um bicho do ermo, até a categoria do foco, vem lutar ao lado. Só atende o bicho de verdade: os do capítulo 6 e as criaturas que são fera, a harpia e o lobisomem; o povo e os mortos não ouvem o druida. A luta do mundo sabe o ermo: o da saída de caça, ou o lugar de quem luta). O druida cujo ermo do laço foi caçado até o fim perde 2 ou 4 na Conjuração do verde (capítulo 14), também na luta.
- **pacto:** mau-olhado · medo · sangria (1d6 a 4 casas; quem lança recupera metade do que tirou: não é cura) · nó.
- **Ritos, fora da luta:** quebrar maldição, ler e praga.
- **Os da segunda leva:** 40.2. O jeito cheio dos de sempre: 40.4.

### 11.7 Beber na luta e a cura

- **Beber é 1 ação.** Dar de beber a um aliado colado (ou caído ao lado), também. A poção do Comum ao Raro sai da carga; o elixir (do Épico para cima) some.
- **Quantas o corpo aguenta:** Vigor ÷ 30 por dia (no mínimo 1), contando as que bebeu fora da luta no mesmo dia. Cada uma além disso pede 2d20 + bônus de Vigor contra 24 + 4 por poção a mais (o dado vai à mesa, passe ou falhe): falhou, não faz nada, e enjoa; o enjoo segue fora da luta até o fim do bloco, como o da poção bebida fora dela.
- A cura (de poção, de feitiço e da seiva) segue a lei ao contrário e **nunca devolve mais que metade do PV máximo no dia**, tudo somado.
- **Quem caiu e recebe cura fica firme** (não morre no chão), mas não se levanta nesta luta.
- Na luta se bebem: cura, antídoto (tira o veneno até a categoria dele), Mana (4, 8, 12, 16), guarda (conta como amuleto da categoria até o fim da luta) e fúria. O veneno de lâmina se passa na arma fora da luta; a vigília e a quebra-maldição se bebem fora dela. Da bancada inteira (43.1): fôlego, cinza, sapo e coruja.
- **O veneno na lâmina:** a primeira vez que a arma tira sangue, a vítima perde por rodada um quarto do golpe, por 3 rodadas, com o −2 no acerto do veneno; numa lâmina acima da dose, um terço disso por degrau. A dose acaba ali.
- **A ferida funda** (a maior categoria que tirou PV desde o PV cheio) é contada em toda luta, com ou sem magia: o sangue e o veneno contam como Comum. É ela que a cura confere.

### 11.8 A peça encantada

O dono solta o feitiço gravado **uma vez por luta**, com as ações do feitiço e sem Mana. A peça vale como foco **um degrau abaixo** da categoria dela. A Conjuração é 2 por grau de quem gravou + metade do bônus de Afinidade do dono + o bônus desse foco. A peça que dorme (sintonia) não solta. O encanto solto volta ao estado (descarregado; carrega de novo fora da luta).

### 11.9 Os nove traços novos

| Traço | Na luta |
| --- | --- |
| resiste | a guarda contra a magia é o corpo inteiro (não 0,6), e a Firmeza leva o bônus inteiro dele |
| imaterial | a arma sem encanto e sem bênção conta uma categoria abaixo; o feitiço e a peça encantada contam inteiros; não vai ao chão nem é agarrado |
| amaldiçoa | a ferida que ele abre põe uma maldição da categoria do corpo, no passo 1 (volta ao estado) |
| lança | lança os feitiços dele pelo instinto, com o corpo de foco |
| sem vida | não sangra, o veneno não pega, não testa a coragem, não cansa, não faz a ação a mais; a zero de PV se desfaz |
| ossos | o corte e a ponta valem metade; o impacto, inteiro |
| dreno | recupera metade do que o golpe do corpo tira (o sopro também é golpe do corpo: drena de cada um que pega) |
| ardente | quem o golpeia de perto leva o fogo de volta (4 por degrau da categoria do corpo: o número do `devolve` fixo de antes, que fica só para o corpo que arde); a ferida que o corpo abre queima 5 rodadas |
| noturno | o escuro não tira nada do golpe, do tiro nem do feitiço que voa |

### 11.10 As fases do chefe

O chefe pode trazer fases. Ao cruzar o limiar do PV (por exemplo, abaixo de metade), ele muda uma vez por fase: ganha e perde traços, aprende feitiços, recobra Mana, dá o **brado** (os do lado dele ficam benzidos por 3 rodadas) e **ergue** mortos: até N dos mortos mais perto levantam do lado dele, como "sem vida", com metade do PV. O morto erguido é outro lutador, sem registro no mundo; o morto segue morto. A luta para e pergunta.

### 11.11 A luta para e pergunta, e as ordens

**Paradas novas:** o outro lado começa um feitiço longo · quem o jogador comanda fica preso, leva mau-olhado, tem a Mana atada, falha o medo, perde um feitiço, sofre retrochoque, leva uma maldição · a Mana de quem ele comanda cai abaixo de um terço · ele não tem Mana para o feitiço da ordem · o campo muda · o chefe muda de fase · um da casa cai e há cura ao alcance (a frase diz quem).

**Ordens novas, só para quem o jogador comanda** (quem ele comanda não lança, não bebe e não solta encanto sozinho):
- `lancar FEITICO [cheio] [em ALVO | casa N] [sempre] [osso] [neblina|lama]`: uma vez (depois volta a ordem de antes; se não havia ordem, quem lançou segura, e a luta pergunta: 40.8); com `sempre`, até a Mana acabar, o alvo cair ou vir outra ordem. Fora do alcance, anda até ele.
- `beber POCAO [em ALIADO]`: a poção (`cura`, `cura:1`, `antídoto`...).
- `usar [PECA] [em ALVO | casa N]`: solta o encanto.

A ordem é conferida antes de qualquer dado: o feitiço que a pessoa não sabe, o rito, o alvo do lado errado, a casa para quem não é de área, a poção que ela não leva ou que não se bebe na luta, o encanto que já saiu, e o feitiço que não faria nada agora (40.8): tudo é recusado com a frase.

**Os outros** (aliados e inimigos) seguem uma regra curta (`magia.escolhe`): a peça encantada quando vale; a poção de cura abaixo de metade do PV (nunca além do que o corpo aguenta); cura quem está abaixo de metade; protege, benze (só sem ninguém colado) e guarda; prende quem ainda vem chegando; a área só onde há dois inimigos ou mais e nenhum amigo; o resto, o maior dano que a Mana paga. Quem só fere de longe e não tem o que lançar espera a Mana voltar.

**O quadro** ganha, por pessoa, a Mana, o que canaliza e os estados com prazo; e a linha do campo. **A ficha** ganha a linha da magia (a Mana, o que sabe, a Conjuração, a Firmeza, o foco, o amuleto, o encanto), só de quem tem magia.

### 11.12 O que a luta devolve ao estado

Do lutador do mundo: a Mana que sobrou, as poções bebidas e as doses gastas, o elixir bebido, o encanto solto, a dose da lâmina, a maldição posta nele, o dom que decidiu um lance, a ferida funda, as poções e a cura do dia, a dívida do feitiço de pacto (grau 2 para cima: o nó soma 1), o enjoo e o desgaste do foco e do amuleto. Tudo num evento só.

**O que vem do mundo para a luta:** a bênção dada antes dela (`magia_mundo.py lancar bênção`: a luta que abrir até o fim do bloco seguinte tem a pessoa benzida), a poção de guarda bebida antes (vale amuleto da categoria dela até o fim do bloco), a pena do laço do druida e a pena das maldições. Quem vem de um cenário, fora do mundo, veste também foco e amuleto (`"foco": ["cajado", "Raro"]`, `"amuleto": "Raro"`).

### 11.13 As metas (o banco: `python3 provas.py 600`; só a magia: `python3 provas.py 600 magia`)
(Desde a fase 1b, com a escada do medo, os números andaram alguns pontos, e as 34 passam: a saída de agora em `dados/provas_saida.txt`.)

Nível 50, tudo Raro, quando não diz outra coisa. 600 lutas por meta no duelo e no grupo, mais onde a faixa é estreita.

| Meta | Faixa | Deu (a rodada final da integração) |
| --- | --- | --- |
| M1 mago contra mago | 44 a 56% | 48% |
| M2 mago contra o guerreiro com amuleto: longe, perto, colado | 28 a 45 · 12 a 28 · 4 a 16 | 43, 22, 14 |
| M3 sem amuleto, o mago ganha | 15 a 35 pontos | +24 e +20 |
| M4 o foco uma acima: longe, perto | 85 a 100 · 65 a 90 | 96 e 82 |
| M5 contra o amuleto uma acima · o conjunto uma acima | 2 a 18 · 0 a 8 | 10 e 1 |
| M6 nível 50, foco duas acima, contra nível 500: longe, perto | 65 a 92 · 15 a 40 | 84 e 26 |
| M7 o mesmo com o foco uma acima, de longe | 5 a 30 | 24 |
| M8 nenhum feitiço mata de PV cheio sem crítico entre iguais; mediana até 45% (a seta, 20%) | sim | sim (seta 16%, raio 39%) |
| M9 a Mana seca na rodada · a volta rende a mais | 6 a 10 · 25 a 50% | 8 · +36% |
| M10 o mago no grupo: sem área · com área · contra quem não tem amuleto | 40 a 55 · 52 a 70 · 75 a 92 | 52, 64, 82 |
| M11 o mesmo no corredor | 50 a 68 | 52 |
| M12 o clérigo na linha: campo, corredor; benzendo antes | 42 a 58 · 48 a 64 · 5 a 14 | 45, 52, +13 |
| M13 o druida · a bruxa | 45 a 62 · 42 a 58 | 51 · 52 |
| M14 a bruxa sozinha, de longe | 5 a 20 | 13 |
| M15 o longo sob uma flecha · duas | 15 a 35% · 25 a 50% | 34 e 46 |
| M16 com um guarda de escudo na frente | 3 pontos a menos ou mais | 5,5 a menos |
| M17 o retrochoque: comum, forçado | 0,1 a 0,5% · 8 a 12% | 0,27 e 9,65 |
| M18 o mago contra 8 · 12 soldados | 55 a 85 · 35 a 70 | 78 e 52 |
| M19 a pantera longe, perto; o trasgo | 35 a 60 · 0 a 12 · 30 a 55 | 47, 5, 42 |
| M20 cada traço novo, com e sem | 8 pontos ou mais | todos (de 9 a 74) |
| M21 o controle pega · calejado duas vezes | 55 a 75% · 25 a 40% | 66 e 30 |
| P1 a P4, P9 a poção e o veneno | as do projeto | todas passam |
| E1 a E3 a peça encantada | as do projeto | todas passam |
| e mais: as fases do chefe, a ordem, a pessoa comum, a luta que volta ao estado (a maga ferida bebe, vive, e a Mana, a poção e o foco voltam conferidos) | sim | sim |

**A bruxa no grupo** falhava com o mau-olhado do projeto (−2: 37 a 40%, faixa de 42 a 58). O projeto a mediu com um cajado que valia inteiro, e o cajado não é foco do pacto: com o talismã (× 1,0, sem aparar), ela ficava atrás. Medido, com 4.000 lutas por linha: o mau-olhado de −3 a põe em 42 a 43% (raspando a faixa); a sangria de 2d6 a põe em 43%, mas sozinha ela passa a 29% (a M14 pede até 20); o alcance da sangria e a ordem da regra curta, nada. **O mau-olhado passou a tirar 4** no acerto, na Defesa e na Conjuração: a bruxa no grupo dá 49 a 52%, e sozinha 13 a 14%. Dois chefes que lançam o mau-olhado passaram da faixa deles com isso e foram acertados (capítulo 15).

### 11.14 O que mudou do projeto, e por quê

- **O benzido dá +2 na coragem**, não +4: com +4, benzer os quatro antes da luta rendia 15 pontos, acima da meta (5 a 14).
- **Quem caiu e recebe cura não se levanta nesta luta** (fica firme, e a cura conta): o clérigo que levantava os caídos no corredor passava da faixa.
- **O preso do feitiço não troca de lugar** no corredor (o da perna presa segue como hoje).
- **Quem cai, vai ao chão, fica atordoado ou é agarrado perde o feitiço longo sem teste** (a regra do projeto, que a medida do projeto não tinha): a flecha corta mais feitiços do que o projeto dizia, e as metas M15 e M16 contam a concentração e o corte juntos.
- **A Firmeza leva o melhor entre o amuleto e metade da armadura**, na luta e fora dela (a base comum, `tabelas.firmeza`, levava o amuleto mesmo quando ele era menor: um amuleto Comum baixava a Firmeza de quem veste armadura Rara, também contra a maldição).
- **O mau-olhado tira 4, não 2** (acima: a bruxa no grupo).

---

## 12. A bancada da magia: a alquimia e o encanto (etapa da magia)

12.1 **Uma bancada só, quatro lugares.** A obra de vários dias é a da forja (capítulo 7): a matéria entra quando ela abre, os blocos somam de um dia para o outro, o ato para quando o corpo pede, e o teste sai uma vez, quando os blocos fecham. O que muda é a bancada e a mão:

| Ofício | A bancada (campo do lugar, 0 a 4) | O que faz | A escada da mão |
| --- | --- | --- | --- |
| forja, couro | `oficina` | arma, armadura, escudo | 50 · 150 · 375 · 1.000 blocos |
| alquimia | `botica` (panela, botica de vila, botica de cidade, laboratório, grande laboratório) | a leva de poção | a mesma |
| encanto | `runas` (pedra riscada, mesa de runas, oficina de runas, grande oficina, oficina mestra) | o foco, o amuleto, a gravação de um feitiço numa peça | a mesma |
| fé | `santuario` | o jornal do santuário (a prece, o voto e os ritos são do capítulo 14) | a das armas |

O teste é sempre o de passar (7.3): **2d20 + a maestria do ofício + Afinidade ÷ 10 + a bancada + o preparo, contra 28 + 6 por categoria.** O preparo são quatro, de +2 cada, até +8, cada um com alcance (a categoria mais alta a que serve): na alquimia, a receita, o ajudante, o fogo e a vidraria; no encanto, a receita, o ajudante, a tinta e a pedra. O DOM do ofício entra dentro do teto de +8 (capítulo 10). No encanto (o foco, o amuleto, a gravação), a soma ganha ainda o povo (o gnomo +3; o meio-orc −3: 19.1). Sem a bancada no lugar, a obra não abre.

12.2 **A leva.** Rende 2 doses do Comum ao Raro (bens, na carga: `cura:0`) e 6 elixires do Épico para cima (itens do Livro de Itens, contados no mundo; a leva pede matéria Rara e um NÚCLEO da categoria: um núcleo Épico vira seis elixires ou uma espada). Blocos pesados: 1, 3, 9, 27, 81, 243. Falhar por 1 a 4: sai uma categoria abaixo (a Comum sai aguada: 1 dose). Por 5 ou mais: a matéria some, e o núcleo também. De Mestre para cima a mão pede o feito: uma leva Épica nascida (Mestre), uma Única (Lendário).

12.3 **As nove receitas.** A matéria vai na categoria da leva. A receita custa 8 de preço de base na Comum (vezes 6 por categoria), dois terços do que valem as 2 doses; a quebra-maldição custa mais (14 na Comum, 54 na Incomum, 294 na Rara: as 2 de água benta valem 3 cada e não sobem com a categoria); o remédio, 6 (rende 1, que vale 8). Comprada na loja e vendida à loja, a leva não paga a matéria (a MG8). As dez da bancada inteira: 43.1.

| Poção | Matéria da leva | O que faz (fora da luta) |
| --- | --- | --- |
| cura | 4 de erva | devolve 1d8 × 6 × 3^(categoria da poção − categoria da ferida mais funda) de PV |
| antídoto | 3 de erva, 2 de osso | tira o veneno até a categoria dele (só serve na luta) |
| veneno de lâmina | 4 de peçonha (até o Raro) | passa-se na arma: a primeira ferida que ela abrir envenena (1 dose = 1 golpe); é crime nas vilas |
| Mana | 4 de erva | devolve 4 de Mana por degrau (Comum 4, Incomum 8, Raro 12) |
| guarda | 2 de osso, 3 de erva | até o fim do bloco, conta como amuleto da categoria dela (contra a maldição, o lugar maldito e a magia na luta que abrir nele) |
| fúria | 3 de erva, 2 de osso | +2 no acerto e −2 na Defesa por 5 rodadas (só serve na luta) |
| vigília | 4 de erva | tira 3 de sono e 2 de cansaço (uma por dia) |
| quebra-maldição | 2 de água benta, 3 de erva, 2 de osso | quebra a maldição de categoria menor; recua 2 passos a da mesma; segura 1 dia a maior |
| remédio | 3 de erva Comum (rende 1) | o bem que já existia: é o que gasta quem trata a ferida (capítulo 14) |

A **peçonha** é despojo novo do bicho de veneno (da categoria dele até a Rara); a **água benta**, o clérigo benze (capítulo 14).

12.4 **Beber fora da luta** (`alquimia.py beber cura:0 [alvo=ID]`; na luta é a ordem `beber`). Não gasta bloco. **Vigor ÷ 30 doses por dia, no mínimo 1**; cada uma além disso pede Vigor contra 27 + 4 por dose a mais: falhou, a poção se gasta, não faz nada, e a pessoa enjoa (−2 em todo teste até o fim do bloco, também numa luta que abrir nele). **A cura tem teto:** por pessoa e por dia, feitiço e poção somados nunca devolvem mais que metade do PV máximo. **A ferida mais funda** (`funda`) é a maior categoria que feriu a pessoa desde que ela esteve inteira; apaga quando o PV enche. Por isso a poção barata não serve em luta cara: a da categoria da ferida desfaz cerca de um golpe; uma abaixo, um terço disso. Dá-se de beber a quem está junto. O antídoto e a fúria fora da luta não fazem nada, e a poção de cura em quem está com o PV cheio também não (recusa, antes de gastar, como o comer sem fome).

12.5 **O veneno de lâmina** (`alquimia.py lamina [ARMA]`): uma dose na arma de corte ou de ponta; seca em um dia; numa lâmina de categoria maior que a dose, um terço por degrau. É crime nas vilas: a loja não o compra nem o vende (quem vende é a bruxa, de pessoa a pessoa). Um banho por arma: o óleo (43.1) o tira.

12.6 **O foco e o amuleto** se fazem no encanto, na mesa de runas, como a forja faz a adaga: a varinha (2 de madeira, 1 de osso), o cajado (4 e 1), o símbolo (3 de metal), o talismã (2 de osso, 1 de couro), o amuleto (1 de osso); do Épico para cima, matéria Rara e um núcleo. Blocos, teste e falha da forja. Consertam-se na mesa de runas (a mão de encanto, ou pago). Valem pela matéria que levam: o amuleto Comum, 10 de prata; a varinha, 30; o cajado, 50.

12.7 **Gravar um feitiço numa peça** (`encanto.py gravar ITEM FEITICO [para=DONO] [com=QUEM_SABE]`). A arma, a armadura ou o escudo (o foco e o amuleto já são magia). Quem grava sabe o feitiço, ou tem ao lado quem sabe; o encanto leva o grau de quem sabe (Iniciante 1 a Lendário 4). A **essência** da categoria da peça: até o Raro, 4 de osso e 2 de erva; do Épico para cima, um núcleo. Um terço dos blocos da forja (Comum e Incomum 1, Raro 3, Épico 9, Único 27, Lendário 81). O teste de passar (12.1) contra 28 + 6 por categoria da peça. Falhou por 1 a 4: grava um grau abaixo. Por 5 ou mais: a essência some e a peça perde 5 de durabilidade. **Por 10 ou mais, a peça sai MALDITA**, e é de onde vêm as peças malditas do mundo: quem a puser em uso pega a maldição, que só quebra devolvendo a peça à mesa de runas onde se gravou. Um encanto por peça; dois do Único para cima. Na luta (capítulo 11): o dono solta o feitiço uma vez, a peça vale foco um degrau abaixo, e volta a carregar 1 bloco depois. As únicas da gravação: 33.14.

12.8 **O jornal** da botica, da mesa de runas e do santuário paga o salário da mão (Iniciante: aprendiz; Treinado: oficial; Mestre: mestre), **dentro da mesma jornada de 2 blocos pagos por dia** que vale para o trabalhar e para o jornal da forja. Serviço de magia rende o que rende a forja: nenhuma renda nova.

## 13. As maldições (etapa da magia)

13.1 **O que é.** Um registro na pessoa: nome, categoria, **tipo** (míngua, chaga, azar, insônia, marca: o sinal que ela sente), **um relógio de 6 passos**, a **origem** (feitiço, bicho, lugar, peça, juramento), quem a rogou e a **condição** que a quebra. Não é estado de luta: é coisa de dias. É a única coisa desta etapa que mata fora da luta sem ser fome.

13.2 **O relógio.** Na virada de cada dia o mundo rola (o dado do mundo, oculto): **2d20 + a força da maldição contra a Firmeza do amaldiçoado.** A força é 2 + 4 por categoria (Comum 2, Incomum 6, Rara 10, Épica 14). A Firmeza é a da base comum (22, metade do bônus de Vontade, metade da maior maestria, metade do dom de tradição, e o melhor entre o bônus do amuleto e metade do da armadura do tronco: o amuleto fraco não tira o que a armadura boa dá). Venceu, anda um passo.

| Passo | Nome | O que faz |
| --- | --- | --- |
| 1 | a marca | nada em número |
| 2 | o peso | −1 em todo teste |
| 3 | a míngua | −2; a noite dormida não devolve PV |
| 4 | a chaga | −2; as feridas não saram; a Mana não volta fora da luta |
| 5 | o fim à vista | −4; cada virada tira 10% do PV máximo |
| 6 | a morte | morre na virada, com a causa escrita |

Das penas de maldição vale a pior; ela soma com a pena do corpo, em todo teste e na luta. **Quanto tempo dá** (medido, metade das vidas, ninguém fazendo nada): o guerreiro de amuleto Raro, maldição Rara (a categoria da guarda), 15 dias; o mesmo sem amuleto, 9; o aldeão sem amuleto, maldição Comum, 10. Nenhuma mata antes de 5 dias. O amuleto compra tempo; não cura. **O relógio anda para toda gente amaldiçoada**, o personagem ou não: o mundo não gira em torno dele.

13.3 **De onde vem.**
- **A peça maldita**, ao ser posta em uso: a maldição pega no passo 1 (a pessoa só sente um frio no braço), e **a mão não larga a peça** (não sai de uso, não se vende, não muda de mão) enquanto ela durar. Ela parece uma peça comum: só quem a lê sabe. **A loja não compra peça maldita**, nem a que ninguém pôs em uso: o mercador pega para avaliar e larga depressa, sem saber dizer por quê (é a única pista de graça; e assim a armadilha não vira prata).
- **O lugar maldito**: a cada bloco passado nele, o mundo rola a força dele contra a Firmeza de quem está; pegou, quebra quando a pessoa passa 7 dias sem pôr o pé lá.
- **O feitiço**: a praga da bruxa (capítulo 14).
- **O bicho que amaldiçoa**: a ferida que ele abre (a luta e as criaturas).
- **O juramento quebrado**: o voto do clérigo, a dívida da bruxa (capítulo 14).

13.4 **Como se quebra.**
1. **Cumprir a condição:** devolver a peça ao lugar dela (`maldicao.py devolver ITEM`, estando lá: a peça fica no chão, ainda maldita; quem sabe de onde ela é, porque alguém leu, e sai ao ermo dela levando-a, para na chegada, antes da procura: dá tempo de devolver); matar o bicho naquele ermo (quebra na hora, no acerto da caça); o perdão de quem rogou (`maldicao.py perdoa`), ou a morte dela; os 7 dias longe do lugar; a dívida zerada. O estado confere sozinho na virada (e o Mestre atesta o que ele não sabe conferir: cumprir o jurado, queimar o laço: `maldicao.py cumpre`).
2. **O rito do clérigo** (`maldicao.py rito ALVO quem=CLERIGO`): quem sabe quebrar-maldição (e não quebrou o voto), 1 bloco, 6 de Mana, uma tentativa por dia. **2d20 + metade dos dados da Vontade + Conjuração da fé contra 33 + a força + 2 por passo além do primeiro:** quem chega cedo se salva. Falhou por 5 ou mais: o clérigo leva a marca (a mesma maldição, no passo 1). O personagem ajudado paga, de pessoa a pessoa, um terço do preço de tabela da categoria (10, 60, 360, 2.160 de prata); o rito pela gente do mundo sai sem cobrança (14.7). O clérigo Mestre de símbolo Raro, na maldição Rara: 69% no passo 1, 61% no passo 2, 53% no 3.
3. **A poção quebra-maldição** só ganha tempo: a de categoria maior quebra; a da mesma faz recuar 2 passos; a menor segura 1 dia.
4. **O que não quebra:** dormir, comer, curar o PV, mudar de lugar (salvo a do lugar).

13.5 **O que a mesa mostra**, em três degraus de saber:
- **não sabe** (passo 1): nada;
- **desconfia** (do passo 2): "ALGO ESTÁ ERRADO: Maro acorda mais fraco do que deitou, e isto não é doença. Pesa: −2 em todo teste; a noite não devolve PV." Sem nome, sem categoria, sem prazo;
- **sabe** (alguém leu: capítulo 14): "MALDIÇÃO: a Mão Fria (Incomum, míngua), passo 3 de 6 (a míngua): −2 em todo teste; a noite não devolve PV. Desde o Dia 12. Veio da peça Adaga do Túmulo. Quebra: devolver Adaga do Túmulo ao lugar dela, na Capela Caída; ou o rito de um clérigo (60 de prata)."

O SÓ O MESTRE vê tudo de todos (a força, a Firmeza, a chance de andar amanhã, a condição) e a rolagem oculta de cada virada do personagem. **O que só o Mestre sabe não vai aos fatos do RETOMAR:** o evento do Mestre ou do gerador que põe o talento ou o dom de alguém, a peça ou o lugar maldito, o covil, ou a maldição que a pessoa ainda não sente vai ao SÓ O MESTRE do RETOMAR, com o texto dele. O segredo da entrada de uma etapa no save (quem desceu à estrada, quem acordou com o quê: 39.8) vai numa linha só, que diz onde ler o resto. O RETOMAR leva as maldições que o personagem sente. **O `turno.py fecha` recusa** o turno com maldição do personagem no passo 4 ou mais sem uma pergunta aberta sobre ela.

## 14. A magia no mundo: estudar, as tradições, a Mana, os ritos e os serviços (etapa da magia)

14.1 **Qualquer um aprende magia**, como se aprende uma arma (`magia_mundo.py estudar FEITICO com=PESSOA|escrito=ITEM|santuario|ermo`). Um feitiço se estuda em blocos leves, vezes o talento na tradição dele: o truque 3, o grau 1 6, o grau 2 18, o grau 3 54, o grau 4 162. Os truques da casa (o capítulo 39) se estudam sem tradição nenhuma: qualquer um os aprende de quem os saiba. Os blocos de estudo são treino da tradição: a maestria sobe pela tabela das armas (40, 160, 500, 1.500; de Mestre para cima, com um feito). **A fonte:** (quem criou o personagem não cobra o primeiro, e a lição se ganha na fala: 40.7) quem saiba o feitiço e queira ensinar (cobra o salário do grau de ofício dele por bloco, e só ensina dentro da jornada dele: 2 blocos por dia); um escrito que o ensine (de graça); um santuário (os feitiços da fé, a quem tem voto); o ermo do laço (os do verde, a quem tem laço e está num lugar ao pé desse ermo). Os seis de grau 1 de uma tradição somam 36 blocos: é quase o Iniciante.

14.2 **Uma tradição por pessoa.**

| Tradição | Como se entra | De onde vem a Mana fora da luta | O que custa |
| --- | --- | --- | --- |
| o mago (`arcano`) | estudando o primeiro feitiço | a regra geral (14.3) | o livro e as lições |
| o clérigo (`fé`) | o VOTO, num santuário (`magia_mundo.py voto lâmina\|pobreza\|socorro`) | só a PRECE: 1 bloco por dia; no santuário enche, fora dele volta a metade | quebrar o voto apaga a Mana e deixa uma marca (maldição de juramento, da categoria do santuário) |
| o druida (`verde`) | o LAÇO com um ermo vizinho (`magia_mundo.py laco ERMO`) | em dobro no ermo; a metade entre muros (cidade, masmorra) | a fartura do ermo do laço abaixo de 40% tira 2 da Conjuração; abaixo de 10%, 4 |
| a bruxa (`pacto`) | o PACTO, no escuro (madrugada ou noite): nasce devendo 1 | sozinha, só até a metade; o resto paga-se (`magia_mundo.py paga N pv\|divida`): 2% do PV máximo por ponto, ou 1 de dívida por 4 | a dívida sobe com o feitiço de grau 2 (+1), 3 (+2), 4 (+3) e a praga (a categoria mais 1); acima de Vontade ÷ 10, vira maldição nela (a Conta, que quebra quando a dívida zera) |

**Os votos:** da lâmina (não pôr em uso arma de corte nem de ponta: pôr é quebrar), da pobreza (na virada, a prata acima de 50 vai para o caixa do santuário), do socorro (não recusar cura pedida: a etapa 3). **A dívida** paga-se num rito de 1 bloco (`magia_mundo.py divida N pv|osso|erva`): 1 ponto a cada 5% do PV máximo, ou queimando 4 de osso ou de erva da categoria do foco.

14.3 **A Mana fora da luta**, por bloco: dormindo, um quarto da máxima; descansando, um oitavo; acordado e leve (ou parado), 1; no bloco pesado, nada. A tradição muda isto (14.2). A maldição do passo 4 não deixa a Mana voltar. **Quem não é o personagem recobra a Mana no descanso em casa** (5.14): quando volta à cena, cada dia inteiro que passou em casa vale 2 blocos dormidos e 4 parados (Anselmo, de Mana 0, volta com 14 dos 19 depois de um dia); o druida segue o lugar onde mora; a bruxa, sozinha, só até a metade; o clérigo de voto inteiro reza a prece do dia em casa (onde há santuário, enche; longe, volta a metade), e essa é a prece do dia. Gastar a Mana também é estar em cena: o dia já contado não enche de novo. A Mana máxima é (Afinidade + Vontade) ÷ 10 + a maestria da melhor tradição + o dom nela (a mesa mostra a que a pessoa conhece: sem o dom que ela ainda não viu).

14.4 **Lançar fora da luta** (`magia_mundo.py lancar FEITICO [alvo=ID]`; não gasta bloco): a **cura** (1d8 × 6 × 3^(a categoria do foco − a ferida mais funda), dentro do teto do dia; o foco de outra tradição rende uma categoria abaixo, e sem foco, Comum), a **bênção** antes da luta (a luta que abrir até o fim do bloco seguinte leva o benzido), a **seiva** (a cura dos blocos dormidos do dia seguinte vale em dobro). A cura em quem está com o PV cheio, ou já no teto do dia, é recusada antes de gastar a Mana; a segunda bênção ou seiva no mesmo bloco, em quem já a tem, também. Os de cena da segunda leva (40.2) também se lançam assim; o resto só muda número na luta. O feitiço custa a Mana da tabela; o de pacto de grau 2 para cima soma dívida, fora ou dentro da luta (a luta a devolve ao estado). (A conferência do Dia 59) **Quem jurou o Sangue no Feitiço** (31.6) não paga Mana no `lancar`, nem precisa dela: o feitiço abre uma ferida leve no braço, e a cura sai um degrau de dado acima (2d8); os ritos (14.5) seguem custando Mana, e a Mana dele só volta pela poção e pela prece. (O conserto E) **A luz da masmorra também é feitiço** (17.4): ele a sustenta sem Mana, com o sangue do braço, uma ferida leve por bloco em que ela arde (o grau acima não vale para ela: a luz não tem grau).

14.5 **Os ritos** (1 bloco leve cada):
- **a prece** do clérigo (uma por dia);
- **ler** (`magia_mundo.py ler maldicao|dom|peca`): quem sabe o feitiço ler, ou a fé de Treinado para cima; 2 de Mana. Lê toda maldição de alguém (passa a saber tudo), o dom de alguém (ele se mostra), ou uma peça (se é maldita, que maldição e o que a quebra; e os encantos);
- **quebrar a maldição** (capítulo 13): quem sabe o feitiço, ou o clérigo de mão de Mestre com o voto inteiro, num santuário (lê o rito no livro do altar). A maldição já lida diz quem o faz aqui, ou o mais perto;
- **a praga** da bruxa, pelo toque (`magia_mundo.py praga ALVO [tipo=]`): 6 de Mana; 2d20 + metade dos dados da Afinidade + a Conjuração do pacto, contra a Firmeza do alvo + 3 + metade do que o peso daria à Vontade dele (37.1); pegou, uma maldição da categoria do foco dela, que quebra com o perdão ou a morte dela; a dívida sobe pegue ou não;
- **a água benta** (`magia_mundo.py agua N`, num santuário): cada uma, 1 de erva Comum e 2 de Mana; até 3 por rito;
- **benzer a arma** (`magia_mundo.py benzer ARMA`, num santuário): 2 de Mana; por 7 dias ela conta inteira contra o que não tem corpo.

14.6 **Tratar a ferida** (`magia_mundo.py tratar PACIENTE`): o ofício `cura`. 1 bloco leve e 1 remédio (da carga do paciente, ou da de quem trata, que cobra o preço de base dele); um tratamento por paciente por dia; pede mão de cura de Iniciante (de Treinado, se há ferida grave). Soma 1 dia de repouso a todas as feridas do paciente: tratado todo dia, a ferida sara na metade do tempo. O dom da cura soma meio dia por grau, e se mostra no primeiro tratamento. As únicas de cura entram pela mesma ordem: `tratar PACIENTE tala|pele|ponto|pedra|reino|peste|sangue|sem_cobrar` (33.16).

14.7 **Os serviços, de pessoa a pessoa.** **Só o personagem paga serviço:** quem o ajuda cobra o preço da tabela (evento `servico`: a prata só muda de mão): ler 10 · a cura 3 por lance · a bênção 5 por pessoa · tratar 2 e o remédio · benzer a arma 5 · o rito de quebrar, um terço do preço de tabela da categoria · a lição, o salário de quem ensina. Outro preço combina-se com `paga=N` (um número inteiro, de 0 para cima: o negativo e o que não é número são recusados antes de tudo; a `compra` de pessoa a pessoa, com `preco=`, também). **Fora do pedido de quem bate à porta** (44.7), o que se faz pela gente do mundo, inclusive o que o personagem faz (benzer, curar, ler, tratar, quebrar a maldição de alguém da vila), sai sem cobrança, e o `paga=` de quem não é o personagem é recusado. A única renda que a magia dá a quem presta, fora o que o personagem pagar, é o jornal (12.8): o personagem clérigo que benze a vila inteira cinco dias seguidos não ganha nada com isso (a MG11).

14.8 **A magia no mercado.** As poções do Comum ao Raro são bens como os outros, com preço pelo estoque: a Comum vale 6 de prata, vezes 6 por categoria. A peçonha (2 de base, Comum) e a água benta (3) também. O povo gasta pouco: a vila de 400 quer 6 poções de cura, 2 antídotos, 1 vigília e 1 quebra-maldição Comuns, e 1 cura Incomum. **A loja não negocia o veneno de lâmina** (crime). O "vender tudo" não leva as poções nem a água benta (são de usar: vendem-se pelo nome). **O foco, o amuleto e o escrito** a loja negocia como peça (paga 40% do valor, mais a mão de comércio; ocupam o balcão como as outras peças, 8.8); o elixir não tem loja. **A parte da magia de um mercado abre-se à parte** (`mercado.py magia`, pelo Mestre ou pelo gerador): a botica do lugar faz para o povo as poções até a categoria dela (a de vila, só as Comuns: produção no consumo, prateleira no alvo); a prateleira tem cada poção que a loja negocia até uma categoria acima disso; a água benta e o quebra-maldição, onde há santuário; e amuletos, focos e um escrito na prateleira (a vila: 2 amuletos, 1 varinha, 1 símbolo e a Cartilha do arcano, que ensina seta e luz).

14.9 **Quem registra o quê** (o Mestre, ou o gerador da vila): `alquimia.py botica N`, `encanto.py runas N`, `magia_mundo.py santuario N`, `mercado.py magia`, `maldicao.py peca ITEM "Nome" CATEGORIA TIPO onde=LUGAR`, `maldicao.py lugar "Nome" CATEGORIA TIPO`, `maldicao.py poe ALVO "Nome" CATEGORIA TIPO CONDICAO`, e os preparos (`oficio.py preparo vidraria Comum "como" oficio=alquimia`).

### O banco de provas do mundo da magia (`provas_magia.py`; os números da rodada final da integração)

| Meta | O que se mede | Faixa | Medido |
| --- | --- | --- | --- |
| MG1 | a pessoa comum: dez dias de rotina com os módulos da magia ligados e desligados | o mesmo mundo | igual (estado e eventos) |
| MG2 | estudar: grau 1 em 6 blocos (Prodígio 3); o mestre só na jornada dele; o escrito de graça; as recusas | sempre | sim |
| MG3 | a Mana fora da luta, por tradição; a prece; a maldição do passo 4; quem volta à cena depois de um dia em casa (uma vez só) | a conta exata | sim (o mago de 16: 12 em casa) |
| MG4 | a maldição da categoria da guarda · a Comum num aldeão · a mais curta · o que o amuleto compra (com ele contra só a malha) | 10 a 25 · 7 a 14 · nunca antes de 5 dias · 3 dias ou mais | 15 · 10 · 5 · 6 |
| MG5 | o clérigo Mestre de símbolo Raro, na maldição Rara, passos 1 e 2 | 45 a 70% | 69% e 61% |
| MG6 | a poção da categoria · uma abaixo, em golpes médios entre iguais | 0,7 a 1,5 · até 0,5 | 1,05 · 0,36 |
| MG7 | o limite do corpo e o teto da cura do dia | sempre | sim |
| MG8 | quem compra a matéria e vende a leva, com a prateleira no alvo | o Leigo nunca ganha; a melhor mão, no máximo 6 | −3 · −1 |
| MG9 | o alquimista de loja (com botica; sem botica que produza; a teimosa, que faz a leva todo dia), 30 vilas; o guloso olha todo dia e faz quando paga (a conta da MG8) | 6 por dia (pior 12) nos 5 primeiros dias; 4 depois | 0 · 0 · −5,1 (a teimosa faz 25 levas por vida e perde) |
| MG10 | fazer foco e amuleto para a loja, 30 vilas | a mesma | 1,95 a 2,97 (pior 5,8) · 0 |
| MG11 | o serviço de magia: a jornada; a prata que só muda de mão; o preço torto; o personagem clérigo servindo a vila 5 dias | sempre; nunca mais de 12 por dia | sim; 0 por dia |
| MG12 | a peça maldita e o lugar maldito | sempre | sim |
| MG13 | gravar custa o que diz; a falha por 10 amaldiçoa a peça | sempre | sim |
| MG14 | a MESA pelos três degraus; o RETOMAR; o fecha que recusa no passo 4 | sempre | sim |
| MG15 | a prata e a matéria fecham; o núcleo perdido sai do Livro | sempre | sim |
| MG16 | o voto, o laço e a dívida | sempre | sim |
| MG17 | as recusas (com a poção e o feitiço de cura no PV cheio, a paga de quem não é o personagem, a paga negativa) | todas | sim (22) |

---

## 15. As criaturas (etapa da magia)

### 15.1 Dois jeitos de ser criatura

**O povo** (o goblin, o orc, o ogro, o homem-lagarto, o gigante; e os mortos que empunham: o esqueleto e o cavaleiro da cova) é **gente**. Tem a ficha de gente, com arma,
armadura e escudo de verdade, e por cima o corpo do povo: o tamanho (mexe no PV, na Defesa, no alcance da mão e em quantos batem nele de perto), os traços, a coragem e a pele
(o couro grosso do ogro e a escama do homem-lagarto valem como armadura onde a peça não cobre). Cada um tem um **posto**: o goblin de faca, o de lança e escudo, o de arco, o capataz;
o orc, o orc bruto (malho de duas mãos), o capitão. Vale a regra de ouro de sempre: conta a peça de quem bate contra a peça de quem apanha.

A peça do povo é **gasta e malfeita**. Na luta vale a categoria dela; morto o dono, não presta para vender como peça: é **sucata** (o despojo da espécie: o ferro da lâmina e o
couro da armadura, em matéria).

**A criatura de corpo** (o corpo-seco, o carniçal, a múmia, o fogo-fátuo, a alma penada, o espectro, o golem de barro, a gárgula, o elemental do fogo, a harpia, o lobisomem,
o senhor vampiro) é um **bicho**: o corpo é a arma e a armadura, com categoria (capítulo 6). Quem tem o traço **lança** sabe feitiços; o corpo é o foco, e o instinto é a mão.
O bicho que lança, lança enquanto não alcança o inimigo; ao alcance, usa o corpo.

As criaturas **não entram** na lista dos bichos do capítulo 6, e os traços novos **não entram** na lista fechada dos traços dos bichos: moram na página das criaturas. Assim as
provas da etapa 2 seguem iguais.

### 15.2 O bestiário (19 criaturas)

| Criatura | Grau | Categoria | É | Bando | Traços | O que se sabe |
| --- | --- | --- | --- | --- | --- | --- |
| goblin | F | Comum | povo, pequeno | 2 a 4 | noturno | miúdo, frágil e covarde; nunca anda sozinho; mora em toca e rouba de noite |
| corpo-seco | E | Comum | corpo | 1 a 3 | sem vida, agarra, noturno | lento e sem dor; quem ele agarra não recua |
| esqueleto | E | Comum | povo (espada e escudo) | 2 a 4 | sem vida, ossos, noturno | a ponta e o fio passam entre os ossos: pede maça |
| orc | D | Incomum | povo | 2 a 4 | noturno | forte e mal treinado: vale pelo que veste e pelo número |
| fogo-fátuo | D | Incomum | corpo, pequeno | 1 a 3 | voa, imaterial, lança (a seta) | a luz que chama para o fundo do brejo |
| alma penada | D | Incomum | corpo | 1 a 2 | sem vida, imaterial, apavora | o aço comum passa por ela quase sem ferir |
| homem-lagarto | D | Incomum | povo (escama) | 2 a 3 | | de lança e escudo, segura um vau |
| carniçal | D | Incomum | corpo | 2 a 4 | sem vida, veneno, matilha, noturno | come os mortos e caça em roda |
| harpia | D | Incomum | corpo (fera) | 2 a 4 | voa | vem de cima, em bando |
| golem de barro | D | Incomum | corpo | 1 a 2 | sem vida, resiste | guarda o posto e a magia escorre nele |
| gárgula | C | Rara | corpo | 1 a 2 | voa, bote | parece pedra até cair em cima de quem passa |
| ogro | C | Raro | povo, grande (couro grosso) | 1 a 2 | | o tronco alcança antes da espada |
| múmia | C | Rara | corpo | 1 | sem vida, agarra, apavora, amaldiçoa | a maldição da cova |
| espectro | C | Raro | corpo | 1 | sem vida, imaterial, dreno, amaldiçoa | bebe a vida de quem toca |
| lobisomem | C | Raro | corpo (fera) | 1 | regenera, amaldiçoa, noturno | a mordida deixa a maldição da lua |
| elemental do fogo | C | Raro | corpo | 1 | sem vida, ardente, resiste | quem bate de perto se queima |
| cavaleiro da cova | B | Épico | povo (montante, placa) | 1 | sem vida, noturno | um mestre de armas que não cansa |
| gigante | B | Épico | povo, enorme | 1 | | oito batem nele, mas o tronco pega a três casas |
| senhor vampiro | B | Épico | corpo, CHEFE | 1 | dreno, regenera, apavora, noturno, lança (medo, sangria) | de dia é menos |

Só criatura do folclore e da fantasia comum; nada que seja criação de um jogo ou livro.
`criaturas.py lista` mostra a tabela; `criaturas.py ver NOME` dá a ficha; `bichos.py ameaca NOME` (ou `criaturas.py ameaca NOME`) dá a frase.

### 15.3 Os traços novos (a frase de cada um)

A luta roda os nove (capítulo 11; os números no `tabelas_magia.py`). A frase que a mesa lê:
- **resiste**: o corpo guarda contra a magia inteiro (não só 60%), e a Firmeza leva o bônus inteiro do corpo.
- **imaterial**: não tem carne; arma sem encanto e sem bênção conta uma categoria abaixo (o golpe vale um terço); o feitiço e a peça encantada contam inteiros; não vai ao chão nem é agarrado.
- **amaldiçoa**: a ferida que abre põe uma maldição da categoria do corpo, no passo 1 (ela anda dia a dia até alguém a quebrar: capítulo 13). Cada criatura que amaldiçoa tem o seu molde
  (a múmia: a maldição da cova; o espectro: o frio; o lobisomem: a maldição da lua; o vampiro: a sede).
- **lança**: sabe feitiços (a lista vem na ameaça), com a Mana e a Conjuração do instinto e da categoria do corpo.
- **sem vida**: não sangra, o veneno não pega e não foge; não cansa, mas não faz a ação a mais; a zero de PV se desfaz.
- **ossos**: o corte e a ponta valem metade; o impacto, inteiro.
- **dreno**: recupera em PV metade do que o golpe do corpo tira.
- **ardente**: quem golpeia de perto leva o fogo de volta (4 por categoria do corpo, a contar do Comum); a ferida que o corpo abre queima 5 rodadas.
- **noturno**: o escuro não tira nada do golpe nem do tiro.

### 15.4 A ameaça lida antes

Antes da luta lê-se a ameaça, como a do bicho: o grau, a categoria, o tamanho, quantos são (e quanto o bando pesa para quem está sozinho), os traços com a frase de cada um, o que
se sabe, e se foge. O povo diz o que veste, posto por posto ("veste peças Comuns gastas e malfeitas: goblin: adaga, couro; goblin lanceiro: lança, couro, escudo..."), e a conta da regra
de ouro contra o que você veste. O morto que anda diz que não foge. Quem lança diz o que lança. Do **chefe** ninguém sabe de graça: o Mestre lê a frase dele (`criaturas.py ameaca CHEFE`)
quando a cena o põe à frente (o que lança, com quem vem, e como muda ferido).

### 15.5 O povo foge, se rende e não fica

O povo testa a coragem como gente (com a coragem do povo: o goblin −4, o orc +2). Abalado, foge ou se rende. **Quem se rende a quem fica com o campo sai da contagem do ermo** (vai preso,
ou é rematado: a cena decide), e o despojo dele é o de um morto. Caído o líder do bando (o capataz goblin, o capitão orc), o bando testa a coragem. O morto que anda não testa nada.

### 15.6 O despojo

- **O povo:** a sucata das peças, da categoria do bando (o goblin: 1 de metal e 1 de couro Comuns; o orc: 1 de metal e 1 de couro Incomuns), de metade ao inteiro, como o bicho.
  A peça do povo nunca vira peça de vender: assim um bando morto não enche a loja de espadas.
- **O corpo:** a tabela da espécie, como o bicho (osso, couro, carvão do elemental, pano da múmia; o ser de magia não deixa nada).
- **A peçonha:** todo bicho e toda criatura de veneno dá peçonha da categoria dele, até a Rara (a surucucu, a aranha-de-toca, o basilisco, a serpe, a hidra, o carniçal).
- **O chefe de corpo** (o senhor vampiro) dá núcleo, como todo chefe.
- **A prata** não sai do corpo de ninguém: é a que o bando juntou, e mora no tesouro da toca (16.2).

### 15.7 Os chefes mágicos

Cada um vem com os lacaios, lança (ou solta o encanto da peça), e muda de **fase** abaixo de uma fração do PV: a luta para e pergunta. As fases só usam o que a luta roda: ganhar e
perder traços, aprender feitiço, recobrar Mana, o **brado** (os do lado dele ficam benzidos por 3 rodadas: +2 no acerto e +2 na coragem) e **erguer** os mortos.

| Chefe | Grau | O que é | Lança | Fases | Lacaios |
| --- | --- | --- | --- | --- | --- |
| o xamã goblin | D | goblin do pacto, talismã e amuleto Incomuns, atrás da linha | mau-olhado, medo, sangria | abaixo de 50%: uiva (brado), recobra 3 de Mana | 2 goblins da guarda (põem o corpo na frente dele), o capataz, 4 de faca, 2 de lança, 2 de arco |
| o senhor da guerra orc | C | orc mestre de armas, machado Raro com o encanto do medo (uma vez por luta) | (o encanto) | abaixo de 50%: entra em fúria e urra (brado) | 2 orcs da guarda (Raros), 4 orcs, 2 orcs brutos |
| a bruxa do brejo | C | bruxa do pacto, talismã Raro | mau-olhado, medo, sangria, nó | abaixo de 40%: larga a pele de velha (a faca dela passa a amaldiçoar), recobra 6 de Mana | o trasgo, 3 fogos-fátuos Raros, 2 afogados (corpos-secos Raros) |
| o necromante | B | do pacto, talismã Épico, frágil, atrás dos mortos | sangria, nó, medo | abaixo de 70% e de 35%: ergue 3 mortos (dos dois lados) | o cavaleiro da cova (guarda), 6 esqueletos Raros |
| o senhor vampiro | B | criatura de corpo, CHEFE, atrás dos lacaios (lança de longe; ao alcance, usa o corpo) | medo, sangria | abaixo de 30%: a sede (cada ferida que abre amaldiçoa) | 3 carniçais, 3 lobos |

### 15.8 As medidas (o banco: `provas_criaturas.py`)

- **O bando contra o homem do degrau** (espada, malha, elmo e escudo da categoria, no nível de referência: o Comum 10, o Incomum 30): o bando que um homem do degrau enfrenta de igual
  para igual é de **quatro goblins** (o homem vence cerca de 54%) e de **dois orcs** (cerca de 44%). Contra três goblins ele vence 78%; contra três orcs, 10%. A faixa: de 35 a 65%.
- **O chefe com os lacaios contra quatro homens** do degrau em que vive (300 lutas cada, a rodada final): o xamã contra quatro Comuns, cerca de 53%; o senhor da guerra contra quatro Raros, 41%; a bruxa do brejo, 54%;
  o necromante contra quatro Épicos, 56%; o senhor vampiro, 45%. A faixa: de 30 a 70%. Com o mau-olhado de −4 (capítulo 11), a bruxa do brejo passava a 71% e o necromante a 76%: a bruxa
  ficou com dois afogados (eram três) e o necromante largou o mau-olhado (ergue, bebe a vida, ata a magia e gela a coragem). Menos cabeças não bastavam (o necromante com quatro esqueletos: 68%).
- **A patrulha goblin contra o guerreiro de nível 5 de peças Comuns** (o começo "guerreiro" da vila de teste: espada, escudo e malha, sem elmo), como a caça a dá (de dois a quatro, de
  faca; metade das vezes ele a vê primeiro): ele vence cerca de 73% e morre em cerca de 12%. A faixa: de 40 a 75%, e morre em 15% ou menos. Contra dois: 91% e 5%; contra quatro: 51% e 27%.
  **Uma observação para o jogador:** nesta luta, quem cai do lado que perde morre na metade das vezes (o teste de morte); por isso, para morrer em 15% ou menos, ele tem de vencer
  70% ou mais. A janela da meta é estreita (de 70 a 75%), e o goblin ficou miúdo e frágil para caber nela.


## 16. O covil e a vila de teste com a magia (etapa da magia)

### 16.1 O covil é contado ao lado da fauna

O covil é a toca de um povo num ermo (`lugar.covil`). **As cabeças dele SÃO a contagem da espécie no ermo** (`lugar.bichos.goblin`), ao lado da corça e do lobo: a patrulha que o
caçador encontra sai dela, e quem morre sai dela. O registro do covil guarda o resto: o nome, o teto, se o líder está de pé, o chefe que mora ali (ou nenhum), a fome, o último roubo,
os dias sem líder, os dias de toca cheia, e os dias até chegar um bando de fora quando ela se esvazia. **O covil não guarda prata:** o tesouro da toca é o estoque do ermo, contado como toda prata.

As criaturas que não são fera (o povo, o morto, o ser de magia) **não criam na virada da caça**: o bando de um covil cria pela vida do covil; os mortos de uma cova ficam os que são.

### 16.2 A vida da toca (todo dia, evento "covil", o mundo sozinho)

Os números são os do `tabelas_criaturas.COVIS`, um para cada povo:

| | a toca dos goblins | o acampamento orc |
| --- | --- | --- |
| come, por cabeça e por dia | 0,3 de comida | 0,6 de comida |
| rouba da vila vizinha | a cada 7 dias, com a chance de cabeças ÷ 20 | a cada 10 dias, com a chance de cabeças ÷ 12 |
| o que leva | 2 de comida por cabeça; a prata, uma vez em quatro (de 1 a 6, mais uma por quatro cabeças) | 3 de comida por cabeça; a prata, duas vezes em cinco (de 1 a 12, mais uma por quatro cabeças) |
| cria, bem comido | cabeças × 2,5% × o que falta para o teto, por dia; o teto, 16 | cabeças × 1,5% × o que falta para o teto; o teto, 12 |
| o líder caído | outro sobe em 7 dias | em 10 dias |
| o chefe | a toca com 12 ou mais por 30 dias seguidos ganha o xamã goblin | com 10 ou mais por 60 dias, o senhor da guerra |
| a toca vazia | espera 120 dias por um bando de fora, de 6 | 240 dias, por 4 orcs |
| o covil que o Mestre funda sem dizer quanto | 9 cabeças, 20 de prata no tesouro | 6 cabeças, 60 de prata |

1. **Come** primeiro do que juntou (a comida do estoque do ermo), depois da caça contada do ermo (a corça e o javali, pela fartura; o goblin também come ratazana). A fome sobe 1 no dia em que falta comida e desce 1 no dia farto.
2. **Rouba** com a chance da tabela, mais 10% por ponto de fome. O que rouba vai para o estoque do ermo: **o tesouro da toca.** A prata só muda de mão.
3. **Cria** devagar, bem comido (fome abaixo de 4), até o teto. **Definha** com fome (um a menos por dia, com a fome em 9).
4. **O líder e o chefe** como na tabela: caído o capataz, outro sobe; a toca cheia por muito tempo ganha o chefe; a toca vazia espera o bando de fora.

Medido (um ano sozinho, a toca da vila de teste): o bando chega ao teto (16) e não passa dele; a corça fica em 75 a 78 de 80, o javali em 38 a 39 de 40; rouba de 1.000 a 1.400 de
comida no ano (a vila produz 146.000) e de 40 a 110 de prata; o xamã sobe perto do Dia 62; a prata do mundo fecha.

### 16.3 A toca na caça

- `caca.py sair ERMO alvo=toca` procura a toca do bando: o rastro é 2 mais difícil que o da espécie, e a rolagem é **oculta** (ninguém sabe de graça se há toca, como no chefe).
- Achada, lê-se a frase da toca: de fora se contam poucos, um bando, muitos ou uma toca cheia; se há chefe, só se vê o sinal (os ossos pintados, o fumo doce). Depois, a ameaça do povo.
- A luta é com **todos os que estão lá**: o chefe e a guarda dele (se a toca tem chefe), o líder (atrás da linha) e o resto pelos postos (metade de faca, um quarto de lança, um quarto de arco).
  O chefe não é da contagem: mora no registro do covil.
- **Quem fica com o campo na toca leva o tesouro inteiro** (a prata e a comida do estoque do ermo), repartido entre quem lutou até o fim. Caído o líder ou o chefe, o covil fica sem ele.
- **O que cai no chão de um ermo com toca, o bando junta:** a carga e a prata de quem morre ali entram no tesouro da toca, e a mesa diz assim.

**Limpar um covil não é mina** (medido): a casa de três (o guerreiro de nível 5, Tomé e Rute), 60 dias ao lado da toca da vila de teste, saindo quando os três estão inteiros e
esperando quando alguém está ferido, tira cerca de **0,5 diária por dia de trabalho de cada um** (a melhor vida, cerca de 1,6), e morre alguém da casa em 1 ou 2 vidas de cada 12.
O primeiro assalto rende o tesouro (20 de prata, na vila de teste) e a sucata; os seguintes, quase só sucata, e o bando que fugiu volta devagar.

### 16.4 O Mestre funda um covil

`criaturas.py covil poe ERMO goblin [cabecas=N] [tesouro=N] [chefe=sim]` (ou `orc`): num ermo que já existe, por um evento "mestre" (o tesouro é prata que nasce, como tudo o que o
Mestre põe). `criaturas.py covil [ERMO]` mostra o covil (SÓ O MESTRE; a mesa traz a linha dele no SÓ O MESTRE).

### 16.5 A vila de teste com a etapa inteira

A vila nova (`vila_teste.py PASTA ... [inclinacao=CAMINHO]`) nasce com os talentos e os dons. Para **a vila que já existe** (o save de quem já joga):

```
python3 vila_teste.py magia PASTA [inclinacao=CAMINHO]
```

Acrescenta, **só por eventos, sem recriar nada** (e recusa rodar duas vezes):
1. **Os talentos e os dons** de quem ainda não foi rolado; o personagem com a inclinação, se o jogador escolher uma (só vale enquanto o talento dele não foi rolado). Tudo num evento só, do gerador: é segredo, e vai ao SÓ O MESTRE do RETOMAR, não aos fatos do turno.
2. **Anselmo, o mago velho** (nível 40, arcano Treinado: a luz, a seta, o escudo, prender, a lança de fogo; cajado Incomum, amuleto Comum).
3. **A botica da curandeira:** Pedra Rasa ganha a botica (1), e Nara a mão de Iniciante na alquimia. **A loja ganha a parte da magia** (`mercado.funda_magia`): as poções Comuns que a botica faz para o povo (cura, antídoto, vigília), as outras até a Incomum na prateleira, a água benta e o quebra-maldição (há santuário), e, na prateleira de peças, dois amuletos Comuns, uma varinha, um símbolo e a Cartilha do arcano.
4. **O santuário** (1) e **Lúcia, a clériga** (nível 35, fé de Mestre, voto do socorro: a cura, a bênção, o amparo, o castigo, quebrar maldição; símbolo Comum).
5. **Joana, a bruxa** da choupana na borda da Mata do Corvo (nível 30, pacto Treinado: o mau-olhado, o medo, a sangria, ler, o nó; deve 2; leva 3 doses de veneno de lâmina e erva).
6. **O Grande Dom de forja do Zeca**, o aprendiz, que ninguém leu (aparece quando decidir um teste na bancada, ou quando alguém o ler).
7. **A Cova Velha**, um ermo novo vizinho da vila (ruína, borda): 3 esqueletos e 2 corpos-secos, e **a Espada do Guardião** largada no chão (Incomum, maldita: a Mão Fria, míngua;
   quem a puser em uso pega a maldição, e a mão não a larga enquanto ela dura: tirar, trocar de arma e passar a outro são recusados com uma frase simples; quebra devolvendo-a à cova;
   a loja não a compra).
8. **A toca dos goblins** na Mata do Corvo: 8 goblins (teto 16), o capataz, 20 de prata no tesouro.

A prata que nasce: a das três pessoas novas (145) e o tesouro da toca (20). Nada mais muda: a gente, os itens e o tempo de antes seguem como estavam.

### 16.6 O que fica para depois

O covil não ataca a vila nem gente na rua (o roubo é contado, não jogado); o bando que fugiu não se junta a outro covil; os povos não comerciam; o necromante e a bruxa do brejo não
têm covil próprio na vila de teste (o Mestre põe quando quiser); masmorras, frentes e rivais são das etapas 5 e 6.

### 16.7 O que a etapa da magia não resolve (fica dito)

- **A gente do mundo procura o personagem pelo que ele sabe** (44.7: a febre, o mau-olhado, a casa, a marca). O voto do socorro segue sem quem peça. Os serviços de magia rendem a quem presta só o que o personagem pagar, e o jornal.
- **Quem vai junto não pede paga,** nem o mago velho: Anselmo (nível 40, arcano Treinado) vai à caça quando chamado e leva a parte dele, como Tomé e Rute (decisão da etapa 2); isto é da vila de teste: no mundo novo, o estranho se contrata (38.4). Com ele, a toca e a cova ficam bem mais fáceis.
- **A vila de teste não tem mesa de runas:** o foco e o amuleto se compram na loja; fazer e gravar pede que o Mestre ponha uma (`encanto.py runas N`).
- **O elixir** (a poção do Épico para cima) não tem loja: é contado, de quem o fez para quem o recebe.
- **O estado "cego"** quem o põe é o clarão, e os cinco feitiços de grau 4 (a queda de estrela, a porta da torre, o círculo santo, o velho do ermo e a fome da cova) são da segunda leva (40.2). As raízes não sabem o chão (a luta não tem terreno de terra).
- **As criaturas:** o lobisomem não pede prata e a mantícora e a quimera ficaram de fora (os traços "pede prata" e "atira" não estão na lista fechada); o chefe não foge com metade do PV (a fase "foge" não existe); o golem bate com a cauda da tabela dos bichos (1d10 de impacto), e a mesa lê "punho de barro"; o senhor vampiro só lança de longe (o bicho que lança usa o corpo quando alcança). O bando que foge não se junta a outro covil; o necromante e a bruxa do brejo não têm covil próprio.
- **A meta da patrulha goblin passa na beira** (vence 73%, o teto é 75; morre em 12,3%, o teto é 15): a janela desta luta é estreita, e o goblin ficou miúdo para caber nela.

---

## 17. As masmorras (etapa 4b)

### 17.1 A masmorra e a sala

**A masmorra é um lugar do mapa** (tipo `masmorra`), vizinho de uma vila ou de um ermo, a alguns blocos de caminho (`longe`). **À que só dá para um ermo se desce de qualquer vila encostada nesse ermo**, e o caminho até ele soma-se à ida e à volta (`masmorra.masmorras`, `masmorra._longe`; ET19): seis das oito do mundo novo são assim, e antes ninguém podia ir a elas. Por dentro ela tem **salas**, e cada sala é um lugar pequeno (tipo `sala`), ligado às outras por passagens (os `vizinhos` da sala, que valem para os dois lados). Por ser lugar, a sala usa as regras de sempre: quem mora ali está contado (`bichos`), a prata e os bens estão no estoque dela, a peça largada fica nela, e quem morre lá dentro deixa tudo na sala (junto do corpo: não é tesouro, 17.11).

Nenhuma sala é vizinha do que não é sala: a vila lista a masmorra, nunca uma sala dela (a mesa da caça nunca a confunde com um ermo). A masmorra não tem bichos nem matéria: quem mora está nas salas; quem vagueia, em `vagantes`.

| A masmorra guarda | O que é |
| --- | --- |
| o molde | cripta, mina, ruína, toca ou covil |
| os níveis | de 1 a 3 (ou mais); cada descida de nível soma uma categoria (nas criaturas, nas armadilhas, nas fechaduras e no tesouro) |
| a entrada | a sala onde se chega, no nível 1 |
| as portas | uma por passagem que tem porta: aberta, fechada, trancada (com fechadura), emperrada ou arrombada; de madeira, de ferro ou de pedra |
| o alarme | de 0 (quieta) a 5 (acordada) |
| quem vagueia | os que andam e não moram em sala nenhuma |
| a primeira limpeza | o dia, quem e o chefe, quando o chefe do fundo cai pela primeira vez |

| A sala guarda | O que é |
| --- | --- |
| a largura | 1 (corredor de um), 2 (sala estreita) ou nada (sala aberta): é a largura da luta |
| acesa | há fogo aceso: a luz é de todos |
| a categoria | a de quem mora ali (a do nível; a espécie de categoria maior fica na dela) |
| atento | quem mora ali dorme, está à toa ou alerta |
| as armadilhas | no chão, numa porta ou no que a sala guarda; escondida, achada, desarmada ou disparada |
| o que guarda | o baú, o sarcófago, o nicho (com fechadura ou sem); fechado, a prata e as peças da sala estão dentro |
| os segredos | as passagens escondidas: achada, vira passagem como as outras |
| o chefe | quem manda ali (um chefe das criaturas, ou um bicho chefe); o dragão mora no registro dele |
| o que ficou junto de um corpo | a parte do estoque que era de quem morreu ali (a carga e a prata dele): não se pega (17.11) |

### 17.2 Descer

A descida é como a saída de caça: **um ato aberto**, escrito em quem comanda (a descida) e em quem vai junto. Quem está na descida **está fora**: os atos da vila são recusados (come-se da própria carga, bebe-se a poção), a cama não vale, e o dia lá dentro não é dia de repouso para a ferida.

```
python3 masmorra.py ver                                     a masmorra vizinha (o que se diz dela), a descida aberta, o mapa visto, o que se faz daqui
python3 masmorra.py descer [MASMORRA] [com=ID,ID] [ordem=ID,...] [luz=tocha|feitiço|nada] [quem_luz=ID]
python3 masmorra.py ir SALA [escondido]                     1 lance (escondido 2; no escuro, o dobro)
python3 masmorra.py escutar SALA [quem=ID]                  1 lance; rolagem oculta
python3 masmorra.py procurar [quem=ID]                      2 lances; a tela diz uma rolagem oculta, haja o que houver (ou não haja nada)
python3 masmorra.py abrir SALA|guardado [chave|gazua|grampo|força] [quem=ID]     1 lance por tentativa
python3 masmorra.py desarmar [N] [quem=ID] · contornar [N] · disparar [N]       1 lance
python3 masmorra.py contornar SALA                          com gente na sala, sem ser visto: o grupo passa ao largo deles (2 lances; no escuro, o dobro)
python3 masmorra.py atacar [inicio=longe|perto|colado] [passagem [quebra]] · esperar · recuar [quebra]      (`quebra`: o "quebro" da Jura do Corpo de Pedra, 31.6)
python3 masmorra.py luta ["Nome: ordem"]                    a luta aberta (o ato.py luta roda); acabada, as contas saem sozinhas
python3 masmorra.py pegar [tudo|prata|ITEM] [quem=ID]       1 lance (quem fica com a peça paga a parte dos outros nela)
python3 masmorra.py descansar N [vigia=ID] · ordem ID,ID,... · luz [tocha|feitiço|nada] [quem=ID]      (sem dizer qual, só mostra)
python3 masmorra.py voltar · sair                           1 lance por sala até a entrada · a volta para casa
SÓ O MESTRE: masmorra.py mapa [MASMORRA] · gera MOLDE "Nome" [vizinho=LUGAR] [niveis=N] [cat=K] [longe=N] · larga "por quê"
```

`quem=ID` é quem comanda; dito de alguém que foi junto, é quem faz (procura, abre, desarma, escuta, pega), na descida de quem comanda.

### 17.3 O tempo: o lance e o bloco

O relógio só anda em blocos. Lá dentro cada ação custa **lances de 20 minutos**, e **doze lances fecham um bloco** pelo `ato.passa`, para o grupo inteiro (o esforço leve da procura de caça). O bloco que fecha é um bloco como os outros (a fome, o sono, o cansaço, quem cai no sono, a virada do dia), e mais: a tocha de quem leva a luz se gasta, o alarme cai, o treino do ladino conta, e o mundo rola o que vagueia.

| Ação | Lances |
| --- | --- |
| ir à sala vizinha | 1; escondido, 2; sem luz e sem quem veja no escuro, o dobro |
| escutar uma porta | 1 |
| procurar na sala | 2 |
| abrir, desarmar, arrombar | 1 por tentativa |
| contornar a armadilha do chão, dispará-la de longe | 1 |
| passar ao largo de quem mora na sala | 2; sem luz e sem quem veja no escuro, o dobro |
| pegar o que a sala guarda | 1 |
| a luta (o fôlego e a ferida amarrada, depois) | 1 |
| esperar escondido | 1 |
| tirar quem caiu no fosso | 1 |
| voltar | 1 por sala |
| descansar | blocos inteiros (o bloco aberto fecha antes) |

**Descer** é a ida (os blocos de `longe`); **sair** fecha o bloco aberto (o resto conta como bloco inteiro) e faz a volta. Medido (MA1, em 20 masmorras do gerador): N lances andam ⌈N ÷ 12⌉ blocos, mais a ida e a volta, e cada bloco gasta uma tocha.

### 17.4 A luz e o escuro

| | O que faz |
| --- | --- |
| a tocha | um bem da carga (a loja a vende). Arde um bloco: quando o bloco fecha, gasta-se uma de quem leva a luz. A última que começa a arder, a mesa avisa; acabada, a luz acaba (outra tocha de outro: `luz tocha quem=ID`) |
| o feitiço luz | 4 de Mana por bloco, de quem o sabe; sem Mana para o bloco seguinte, apaga. (O conserto E) Quem jurou o Sangue no Feitiço (31.6) o sustenta sem Mana, só se pedir (`luz=feitiço`, `luz feitiço`; sem dizer, não): cada bloco em que a luz dele arde abre uma ferida leve no braço, no evento do bloco ("o feitiço de NOME arde no sangue do braço"), e a Mana fica. A ferida não tira PV e não vira grave, mas soma −2 no golpe e na Conjuração a cada uma, sem teto, e só sara com 7 dias de repouso fora da masmorra |
| sem luz | quem não vê no escuro anda no dobro dos lances (o grupo anda no passo de quem não vê: ir, recuar e voltar), não procura, não abre fechadura e não desarma (arromba, sim); a luta tem o escuro (−4 no golpe, −8 no tiro) |
| quem vê no escuro | anda, procura, abre e desarma sem luz; na luta, o escuro tira dele só a metade do golpe (−2); no tiro e no feitiço que voa pesa inteiro (−8), como em todos (capítulo 19) |
| a sala acesa | a luz é de todos |
| a luz se vê | quem anda com luz tem −6 no andar escondido contra quem está no escuro |

Uma luz só serve a todos. Na luta, quem leva a tocha a larga no chão: a luz fica, e ninguém perde a mão do escudo. **No descanso a tocha não arde** (dorme-se no escuro; quem acorda acende de novo). Medido (MA2): o grupo da vila contra seis esqueletos numa sala aberta vence 77% com luz e 28% no escuro.

### 17.5 O grupo e a ordem de marcha

Quem vai junto é gente do lugar, viva e sem saída nem descida aberta (no mundo novo, a soldo ou dos seus: 38.4): entra nas lutas, passa os mesmos blocos e tem parte no que se pega. **A ordem de marcha** (muda a qualquer hora, sem lance) diz quem pisa primeiro (a armadilha do chão é dele), quem olha primeiro (a armadilha vista de passagem, a atenção) e quem fica na frente na luta; quem atira (o arco, a besta) vai atrás. Num corredor de um, a luta põe um atrás do outro, na ordem.

### 17.6 O encontro: quem vê primeiro

Quando o grupo entra numa sala com gente (ou gente chega a ele), a descida **para e conta o que se vê**. **O bloco que fecha no caminho fecha antes de o grupo olhar a sala nova:** se quem vagueia chega nesse bloco, acha o grupo ali, com quem mora na sala; é um encontro só, com uma atenção só (a surpresa rolada fica), e a mesa diz quem chega e quem já estava ali.

1. **O grupo anda escondido** (`ir SALA escondido`): o grupo anda no passo do mais barulhento. Rola quem anda pior escondido (o dado do ladino, capítulo 18: 2d20 + os dados e o bônus da Agilidade + a manha − a armadura do tronco − a luz) contra **20 + a Percepção do melhor vigia da sala, que não rola (37.1)**, +4 se estão alertas, −6 se dormem (o morto não dorme). Rolagem oculta. Passou: o grupo **vê primeiro** (no escuro, sem ninguém que veja nele, só ouve: sabe que há gente, não quantos). Escolhe: atacar (eles perdem o primeiro turno; a luta começa perto, colada, ou longe numa sala aberta), esperar escondido (1 lance), **mexer na sala sem ser visto** (47.3) ou recuar sem ser visto.
2. **Não escondido, ou falhou**: eles notam o grupo. Se estão alertas (ou o alarme está em 2 ou mais), ou são de emboscada (a gárgula, a aranha), quem vai na frente testa a atenção (2d20 + os dados e o bônus da Percepção + a manha contra 20 + a Agilidade deles, que não rola; oculta): falhou, **o grupo é surpreendido**. À toa, ninguém é surpreendido.
3. **A porta fechada** com gente atrás: quem está do outro lado ouve, e a luta começa colada.
4. **Puxar para o corredor**: quem não foi pego desprevenido e entrou vindo de um corredor de um pode esperar na boca dele (`atacar passagem`): a luta é na largura do corredor, e eles vêm um a um. O grupo segura a boca até a ordem do jogador (47.1).

Na masmorra, o vigia e quem embosca também não rolam (20 + `passivo`, sem o +3 das dificuldades fixas). Na média do bestiário das criaturas, o Leigo que anda escondido de quem está à toa passa: Agilidade 40, 34% (era 50); **50, 53% (54)**; 60, 73% (58); 70, 88% (63). Notar a emboscada: Percepção 50, 46% (52); 70, 81% (60).

**Recuar**: sem ser visto, ninguém vem atrás. Visto, as feras e o povo vêm atrás pela índole da espécie (a tabela da caça); o morto lento não sai da sala dele e, na luta, não passa de 4 casas da porta (3.20). Quem vem atrás chega na sala de trás, e a luta abre ali. **Na sala da entrada, com gente que chegou até o grupo, recuar é sair da masmorra:** quem não viu o grupo e o morto lento ficam; quem vem atrás fecha a saída, e a luta abre ali; quem larga essa luta sai da masmorra. **O dragão acordado vem sempre**: a luta abre na sala para onde o grupo recuou (fora da casa dele: ferido, o que voa pode fugir pelo ar). (A conferência do Dia 59) **Diante de quem apareceu, recuar quebra a Jura do Corpo de Pedra** de quem a jurou no grupo (quem comanda ou quem vai junto), e o `atacar passagem` também (é recuar à boca): a descida para e pergunta antes de qualquer lance, "(a) quebro: `masmorra.py recuar quebra` (ou `atacar passagem quebra`) · (b) fico: `masmorra.py atacar` (ou `esperar`, se não o viram)"; com o "quebro", a jura quebra no evento do recuo (31.6). O recuo da armadilha achada não é fuga: não pergunta.

**O dragão que dorme** (capítulo 20): entrar na câmara dele é andar escondido contra a vigília dele (e não contra o vigia da sala). Passou, o grupo vê primeiro (atacar com ele dormindo, pegar um punhado, esperar, recuar). Não passou, ou entrou sem se esconder: **ele acorda, não é surpreendido, e a luta abre ali, perto, antes de qualquer fuga.** O punhado que falha faz o mesmo.

Do chefe ninguém sabe de graça: a mesa o nomeia quando a cena o põe à frente, e o Mestre lê o que se sabe dele (no SÓ O MESTRE). Medido (MA3): ver primeiro leva o grupo de 76% a 87%; ser surpreendido o derruba a 44%. Medido (MA18): o bloco que fecha na entrada rola uma atenção só, e a surpresa rolada fica.

### 17.7 A luta lá dentro

A luta é a do `ato.py luta`, com as paradas de sempre. A masmorra só monta o cenário: o grupo na ordem de marcha (quem comanda, no comando; quem atira, atrás), a largura da sala, a luz ou o escuro, a surpresa, o chefe (dos chefes das criaturas, sem os lacaios: a guarda é quem mora na sala), o dragão (capítulo 20) e quem mora ali. **Na sala onde o dragão mora, o lado dele não tem saída** (ele luta até morrer; fora da casa dele, o que voa pode fugir ferido: capítulo 20).

**As contas**, num evento só, quando a luta acaba:
- quem morreu sai da contagem da sala (o caído é rematado por quem ficou com o campo; o povo rendido sai como o morto);
- **quem fugiu some no escuro**: sai da sala e passa a vaguear pela masmorra;
- **o despojo pela categoria de quem morreu** (a matéria na categoria dele, até a Rara), em partes iguais entre quem lutou até o fim;
- o chefe que cai deixa a sala; o chefe que é povo deixa a sucata das peças dele (o guardião da cripta: metal e osso Comuns); do Épico para cima, deixa o núcleo;
- o chefe do fundo que cai pela primeira vez é **a primeira limpeza** (o dia, quem e o chefe ficam escritos na masmorra);
- a luta soma 1 no alarme; e soma 1 lance.

**Na sala onde o dragão mora** (em qualquer molde), o lado dele não tem saída (luta até morrer, a resposta E3 a) e a luta tem o tempo da casa dele: a água do brejo, o escuro das grutas (que o grupo não tira com a tocha). As contas do dragão são as do capítulo 20.

Quem perde o campo recua à sala de trás (e quem viu pode vir atrás). Com o alarme em 4 ou mais, **quem está numa sala vizinha vem** ver o barulho: chega logo depois da luta (nunca no meio dela).

### 17.8 As armadilhas

**A armadilha bate como uma arma da categoria dela** (a conta do aço): o dano é dado × 4 × o valor da categoria ÷ a proteção da parte que ela pega (o material contra o golpe; a parte nua conta um terço). O crítico é o da luta. A zero de PV, morre quem levou mais da metade do PV num golpe; quem não, cai e fica com 1. A ferida e a grave são as da luta.

| Armadilha | O golpe | Quem pega | Como se escapa | Barulho |
| --- | --- | --- | --- | --- |
| dardo | 1d6, ponta | quem pisa ou quem abre | o acerto: 2d20 + 6 + o bônus da categoria contra a Defesa sem escudo | não |
| lâmina | 1d10, corte | quem passa | o acerto | não |
| fosso | 2d6, impacto, nas pernas (da Incomum para cima, estacas: ponta); quem cai fica no fundo (1 lance para tirar) | o primeiro da fila | Agilidade contra 23 + 6 por categoria | +1 |
| pedra | 2d8, impacto (cabeça 3 em 10) | quem passa | Agilidade contra 23 + 6 por categoria | +1 |
| gás | 1d6 pela guarda (o amuleto, ou 0,6 da armadura do tronco) | todos | Vigor contra 23 + 6 por categoria: passou, a metade | não |
| runa | 1d8 pela guarda; da Incomum para cima, amaldiçoa (a marca da runa, da categoria dela; quebra com 7 dias sem pôr o pé na sala) | quem pisa | o acerto contra a Firmeza | +1 |
| alarme | nada | ninguém | | +2 |

**Achar**: quem vai na frente olha de graça ao entrar na sala (o chão) e ao chegar à porta, 6 mais difícil (oculta, e a tela só diz o que ele viu: nenhuma linha avisa que havia algo); **procurar** é a rolagem inteira (2d20 + os dados e o bônus da Percepção + a manha contra 23 + 6 por categoria; oculta). A armadilha do que a sala guarda só se acha procurando.

**A do chão achada para o grupo** à entrada da sala. Resolve-se assim: **desarmar** (2d20 + os dados e o bônus da Agilidade + a manha, contra o número da diferença entre a categoria dela e a da gazua (18.2); sem gazua, um degrau abaixo do Comum; falhar por 5 ou mais a dispara em quem desarmava), **contornar** (1 lance, sem teste; o fosso num corredor de um pede pular, cada um), **disparar de longe** (1 lance; faz o barulho dela) ou voltar. A da porta: desarmar, disparar de longe, ou abrir assim mesmo (ela pega quem abre). A do baú: desarmar, ou abrir e levar. Cada armadilha dispara uma vez. Achada, a do chão nunca mais pega o grupo por descuido.

Medido (MA7, a conta do aço): o dardo Comum nunca mata quem está de PV cheio sem crítico; o dardo Raro mata na hora metade das vezes quem veste peças Comuns; em quem veste malha Rara tira perto de 11% do PV.

### 17.9 As portas e as fechaduras

| Porta | O que faz |
| --- | --- |
| aberta, arrombada, ou sem porta | passa-se |
| fechada | abre-se ao passar, de graça; quem está do outro lado ouve |
| trancada | a chave (sem teste), a gazua ou o grampo (a conta da fechadura), ou a força |
| emperrada | só a força |
| de ferro ou de pedra | escutar através dela é mais difícil (29 contra 25 da madeira; os mortos, que não respiram, mais 6) |
| só para miúdos | só passa o grupo todo de corpo miúdo |

**A chave** é uma peça do Livro de Itens (não gasta, não se vende): abre sem teste a porta ou o guardado que ela diz. **Arrombar** é 2d20 + os dados e o bônus da Força contra o número da diferença entre a categoria da porta e a da arma de impacto em uso (18.2; o ombro conta um degrau abaixo do Comum); cada tentativa é 1 lance e soma 1 no alarme; falhar por 5 ou mais gasta 1 da arma. **A gazua** que falha por 5 ou mais perde 1 de durabilidade. Abrir e desarmar de verdade contam para o feito do ladino (capítulo 18). **Escutar** diz silêncio, algo se mexe (os mortos), ou vozes de poucos ou de muitos, nunca o número.

### 17.10 O alarme, o que vagueia e o descanso

**O alarme** (0 a 5): a luta +1; cada tentativa de arrombar +1; a armadilha que faz barulho +1 (o alarme, +2). Cai 1 a cada bloco sem barulho; na virada do dia volta a 0. **Com 2 ou mais**, quem mora lá está alerta (+4 na Percepção, e arma a emboscada: a atenção de quem vai na frente). **Com 4 ou mais**, quem está numa sala vizinha vem, depois da luta.

**O que vagueia**: a cada bloco que fecha lá dentro, o mundo rola (oculto) **1 em 6, mais 10 pontos por ponto de alarme**. Saindo, um bando dos `vagantes` da masmorra chega ao grupo (sai da conta da masmorra e entra na sala); quem vai na frente testa a atenção. O ninho (a sala com `teto`) não recebe da própria espécie mais do que comporta: de quem vagueia ou vem pelo barulho, entram os que cabem, e o resto fica onde estava.

**O descanso lá dentro** (`descansar N`): dorme-se no chão, ali (o sono e o cansaço baixam como no chão; o PV volta pouco: para sarar, a vila). Cada bloco rola o que vagueia: **com quem vigia** (que não dorme naquele bloco), o grupo não é surpreendido; **sem vigia, é**. Não se dorme com gente de pé na sala. Medido (MA12): a chance por bloco bate a conta (16%, 27%, 37%, 47% com o alarme de 0 a 3).

### 17.11 O tesouro, e o que se pega

**O tesouro é prata que já existe**, posta pelo gerador uma vez (evento do gerador); depois, só muda de mão. A masmorra perde a que o grupo leva, e ganha a dos mortos que caem nela (que já existia).

**Pegar** (1 lance) leva o que está à vista: a prata e os bens do estoque da sala e as peças sem dono que estão nela. **A prata e os bens repartem-se em partes iguais entre quem está na descida naquela hora** (o que sobra da divisão vai, uma unidade a cada um, a começar por quem comanda); **a peça fica com quem a pega** (quem comanda, sem dizer), **e quem a pega paga, ali mesmo, a cada um dos outros a parte dele nela**: o que a loja de casa daria hoje pela peça a quem é Leigo em comércio (40% do valor, com o balcão e a prateleira como estão), dividido por quantos estão na descida. Paga-se da prata que se tem, com a que se acabou de pegar; **sem ela, a peça segue na sala**, e outro do grupo pode pegá-la pagando (`pegar ITEM quem=ID`). A chave e o núcleo não têm parte; sozinho, não se paga nada. Com o guardado fechado, a prata e as peças estão dentro dele: abre-se antes. Não se pega nada com gente de pé na sala.

**O que ficou junto do corpo de quem morreu ali não é tesouro** e não muda de mão sozinho (cena do Mestre, como na caça): as peças dele ficam soltas junto do corpo, e a carga e a prata, que a morte põe no estoque da sala, ficam escritas à parte (`do_morto`). Não entram no "Dentro:" do baú, o `pegar` não as leva, o tesouro do dragão não as conta, e o estoque não as larga sem o Mestre: no evento da cena, ele as solta antes de as tirar do estoque (`["lugar", SALA, "do_morto.prata", "soma", -N]`, e depois o `["estoque", SALA, "prata", "soma", -N]`). A mesa as mostra: "No chão, junto de um corpo: ...". Medido (MA17): o que Tomé levava fica na capela, o "Dentro:" e o pegar são só o tesouro, e a peça cuja parte não se paga segue ali.

| O gerador põe | Comum | Incomum | Raro | Épico | Único |
| --- | --- | --- | --- | --- | --- |
| prata em cada sala de tesouro (2 a 4 por nível) | 20 | 80 | 320 | 1.280 | 5.120 |
| peças | 1 a cada 3 salas do nível, da categoria dele; a da sala escondida e a do chefe, uma acima; uma em seis, maldita | | | | |
| poções | 1 ou 2 por nível, da categoria | | | | |
| núcleo | | | | o do chefe do fundo | o do chefe do fundo |

Medido (MA4): a casa da vila que vive 60 dias ao lado da cripta tira dela bem menos que uma diária por pessoa e por dia, e depois da primeira limpeza quase nada.

### 17.12 A memória: a sala limpa fica limpa

| O que | Volta? |
| --- | --- |
| o morto que anda | só se o chefe da masmorra está vivo: ele ergue **um a cada 10 dias**, até o que cada sala tinha; morto o chefe, nunca mais |
| o bicho que cria (o rato) | pela regra da caça, na sala que tem o ninho (o teto): o casal de fora, e depois a cria, até o teto |
| quem fugiu de uma luta | já vagueia pela masmorra (17.7) |
| **um bando de fora** | quando o nível fica sem quem mande (sem chefe vivo e sem morador que não seja bicho que cria), **120 dias depois** chega um bando da lista do molde (na cripta, goblins), sem tesouro: traz só o que é dele |
| o chefe | morto, morto |
| o tesouro levado | **nunca** |
| a armadilha disparada ou desarmada, a porta arrombada | ficam como ficaram |
| o alarme | cai 1 por bloco sem barulho; na virada, volta a 0 |

### 17.13 O mapa é segredo

**A MESA, com a descida aberta** (seção "A masmorra"): onde o grupo está e o que se vê, a luz (quem leva, quantas tochas, quantos lances faltam para o bloco fechar), o alarme em palavras, o grupo na ordem de marcha com o PV, **o mapa que o grupo viu** (as salas, as passagens e as portas; a sala que ninguém viu é "uma passagem"), o que há para pegar, as armadilhas achadas, e o que dá para fazer daqui. Sem descida, a mesa não ganha linha nenhuma.

**O SÓ O MESTRE**: com a descida aberta, o mapa inteiro, sala por sala (quem mora, quantos, se dormem; as armadilhas; as portas e as fechaduras; o tesouro; os segredos; o chefe; as chaves); sem ela, uma linha por masmorra vizinha. As rolagens ocultas (escutar, procurar, a de passagem, o andar escondido, a atenção) vão ao SÓ O MESTRE com o número; à mesa sai só "rolagem oculta".

**O que o personagem sabe mora nele** (o mapa de cada masmorra que ele viu): o herdeiro não sabe o mapa do morto. **O evento que cria a masmorra é segredo** (vai ao SÓ O MESTRE do RETOMAR). O RETOMAR leva a descida aberta. Medido (MA14): a mesma descida, com e sem o chefe atrás da porta, dá o mesmo texto até a porta abrir.

### 17.14 Os moldes e o gerador

| Molde | Salas por nível | Níveis | Quem mora | Armadilhas | O chefe do fundo | O bando de fora |
| --- | --- | --- | --- | --- | --- | --- |
| cripta | 4 a 8 | 1 a 2 | esqueleto, corpo-seco, carniçal, alma penada, múmia, espectro; ratazana nos ninhos | dardo, lâmina, runa, gás | o guardião da cripta (Comum e Incomum); o necromante (do Épico) | goblins |
| mina | 6 a 12 | 1 a 3 | aranha, trasgo, golem de barro; goblins e orcs; ratazana nos ninhos | fosso, pedra, alarme | o xamã goblin; o senhor da guerra | goblins, orcs |
| ruína | 8 a 16 | 1 a 3 | esqueleto, gárgula, golem de barro, fogo-fátuo, harpia | todas | a bruxa do brejo; o necromante | goblins, orcs |
| toca | 5 a 10 | 1 a 2 | goblins, orcs, homens-lagarto, ogro | fosso, alarme | o xamã goblin; o senhor da guerra | goblins, orcs |
| covil | 3 a 6 | 1 | ninguém além do dono | nenhuma | o dragão da categoria do fundo (capítulo 20: do Incomum ao Lendário); no Comum, a serpe; do Mítico para cima, a hidra | |

`masmorra.py gera MOLDE "Nome"` (SÓ O MESTRE) faz uma masmorra inteira pelo dado do mundo, num evento do gerador (segredo): a entrada; um caminho até a escada (no último nível, até a porta de ferro trancada do fundo); de 1 a 3 salas de lado; no primeiro nível (e a cada 3), uma sala escondida. Quem mora sai da lista do molde, só espécies da categoria do nível ou abaixo; os corredores saem pela fração do molde. Medido (MA1): os cinco moldes nascem inteiros, e o gerador é segredo do Mestre.

### 17.15 A Cripta da Cova Velha (a vila de teste)

Os mortos da Cova Velha subiam de algum lugar: sob o mausoléu quebrado há uma escada. A cripta tem 7 salas num nível só, Comum, a 1 bloco de Pedra Rasa, com o guardião no fundo. O povo diz que "os mortos da Cova Velha subiam de uma escada, debaixo do mausoléu quebrado"; o resto é do Mestre.

```
[1] a escada (corredor de um) ── porta de madeira, fechada ── [2] o corredor dos nichos (corredor de um): 2 corpos-secos; um dardo Comum no chão
[2] ── [3] o ossário (sala aberta): 3 esqueletos; 10 de prata na tigela
[2] ── [4] a capela (sala de 2): 4 ratazanas dormindo (o ninho); o baú das oferendas (fechadura Comum, um dardo Comum nela): 25 de prata, a maça, uma poção de cura, a chave de ferro
[3], [4] ── [5] os degraus (corredor de um): uma runa Comum no chão
[5] ── porta de ferro, trancada (fechadura Incomum; a chave de ferro a abre) ── [6] a câmara do guardião (sala de 2): o guardião da cripta e 2 esqueletos;
        o sarcófago (fechadura Comum): 30 de prata e o escudo do guardião (Incomum); uma passagem escondida (Incomum) para
[7] o nicho escondido (corredor de um): 15 de prata e a gazua Incomum
Vagueiam: um corpo-seco e três ratazanas. A prata da cripta: 80.
```

**O guardião da cripta** (um chefe novo, `tabelas_criaturas.CHEFES`): o cavaleiro da cova na categoria da cripta (Comum), de montante e placa velha, nível 25, mão de Treinado; abaixo de metade do PV bate o pé, dá o brado e ergue até dois mortos da sala; a guarda são os dois esqueletos da câmara. Vivo, ergue de novo um morto a cada 10 dias.

**Entra por `masmorra.na_vila(E)`** (o `vila_teste.py fantasia` a chama): um evento do gerador, que é segredo; recusa a segunda vez, e recusa a vila sem a Cova Velha (a etapa da magia). A prata nova é 80.

Medido (MA6, o robô de verdade pelo `masmorra.py`, 150 vidas por linha, até 20 dias; desce quando todos estão inteiros; o guarda na frente; recua abaixo de 30% do PV; o prudente não abre a porta do fundo com alguém abaixo de 75%):

| Quem desce | Limpa a cripta | O Maro morre |
| --- | --- | --- |
| Maro, Tomé e Rute, prudentes | 95% | 5% (3 de cada 7 mortes na câmara do guardião) |
| os três e o Quim na frente (ele procura e desarma; atrás na luta) | 99% | 1% |
| o Maro sozinho | 0% | 98% |

A cripta não é para o Maro sozinho. Com Tomé e Rute é dura e justa: o fundo mata, a capela de ratos alertas morde, e quem põe o guarda na frente e descansa antes do chefe vive.

### 17.16 Os ganchos

- **O covil do dragão** (capítulo 20): a sala do covil leva o registro do dragão; a masmorra monta a luta com `dragoes.monta` (o lado dele sem saída, o tempo da casa: `dragoes.cena_em_casa`), faz as contas com `dragoes.depois_da_luta`, e a vigília dele é o número contra o qual o grupo anda escondido (`dragoes.vigilia`). O gerador põe o dragão na câmara do fundo do covil com `dragoes.poe` (o tipo pelo lugar, `dragoes.tipo_do_lugar`; a idade pela categoria, `dragoes.idade_da_cat`; o tesouro até `dragoes.tesouro_teto`; as peças guardadas na câmara; um nome da página `tabelas_dragoes.NOMES`). O jovem ataca a vila vizinha; do adulto para cima, nenhuma vila (nesta etapa, nenhum dragão adulto cobra tributo).
- **A mesa fora da descida:** o "Aqui" da MESA ganha uma linha quando o lugar tem masmorra vizinha ("Perto daqui: a Cripta da Cova Velha, a 1 bloco: dizem que ...", `masmorra.perto`); a seção da masmorra, essa, só aparece com a descida aberta. O `masmorra.py ver` diz o que **costuma morar** em lugar daquele tipo e daquela fundura (o molde e a categoria do primeiro nível, nunca o que há nas salas), com a conta do menor bando de cada um contra o personagem sozinho; e a missão de limpar, no quadro, manda ver isso antes (`masmorra.costuma_morar`; ET19).
- **O ladino** (capítulo 18): todo teste de manha é o `manha.testa`; o treino na masmorra (no máximo 1 por bloco, de quem andou escondido, escutou, procurou, abriu ou desarmou) é o `manha.treino`; o feito é o `manha.feito`.
- **Quem vê no escuro** (capítulo 19): `povos.ve_no_escuro`.
- **A janela do mundo, os rivais e a história** (etapas 5 e 7): a primeira limpeza fica escrita na masmorra; o gerador recebe a origem (o texto) e a prata do orçamento da história.

---

## 18. O ladino (etapa 4b)

### 18.1 O 17º caminho: a manha

O ofício do ladino é um caminho só, a `manha`: andar escondido, escutar, achar e desarmar armadilha, abrir fechadura, e a mão na bolsa (47.4). É uma mão só para tudo isso, como a caça é uma mão só para o rastro e a carcaça: dois ou três caminhos fariam o ladino pagar três escadas pelo que o guerreiro paga numa. A manha tem talento e dom como os outros 16 caminhos (capítulo 10), e qualquer povo pode aprendê-la.

### 18.2 A conta do ladino

Todo teste do ladino é o dado do jogador (`teste.py`): declarado antes, rolado uma vez, escrito no turno. Rola 2d20 (o 20 rola de novo e soma), mais os dados e o bônus do atributo (37.1), mais a pena do corpo, mais a mão de manha (Iniciante +2, Treinado +4, Mestre +6, Lendário +8), mais o dom escondido, mais o bônus do povo (no máximo +10 por teste: 19.7), mais o nó da árvore que dá manha (37.2), mais a única da classe (33.16) e, no andar escondido, o pé de gato (31.8), contra um número.
**A mesa e o dado somam o mesmo** (`manha._a_mais`): a chance que a mesa mostra é a do dado que rola, e só deixa de fora o dom que a pessoa ainda não viu (18.6).

| Teste | O atributo | A mão soma? | Contra |
| --- | --- | --- | --- |
| andar escondido | Agilidade | sim | o número de quem vigia (a masmorra e o dragão fazem a conta dele) |
| escutar | Percepção | sim | a porta de madeira 25; a de ferro ou de pedra 29; mais 6 se do outro lado há mortos (não respiram) |
| achar | Percepção | sim | 23 mais 6 por categoria do que está escondido (a armadilha, a passagem, o fundo falso) |
| abrir a fechadura (a gazua) | Agilidade | sim | o número da diferença entre a categoria da fechadura e a da gazua (a tabela de baixo) |
| desarmar a armadilha | Agilidade | sim | a mesma conta da fechadura, com a categoria da armadilha |
| arrombar | Força | não | o número da diferença entre a categoria da porta e a da arma de impacto em uso (a tabela de baixo) |
| notar a emboscada | Percepção | sim | o número dos que emboscam (a masmorra faz a conta) |

O número pela diferença de categoria (`tabelas_manha.GAZUA_PESO` e `ARROMBAR_PESO`):

| A diferença | A gazua e o desarmar | Arrombar |
| --- | --- | --- |
| a ferramenta uma acima | 22 | 19 |
| a mesma categoria | 30 | 27 |
| uma abaixo | 39 | 35 |
| duas abaixo | 61 | 52 |
| três abaixo (e assim por diante) | 83 (+22) | 69 (+17) |

### 18.3 A gazua é a arma; a fechadura é a armadura

O item decide também aqui: conta a diferença de categoria, e nem a mão nem o dom valem uma categoria de gazua. A gazua é uma peça do Livro de Itens, com categoria e durabilidade (Comum 10, Incomum 20, e assim por diante). Não se veste: vai na guarda, e o teste usa a melhor gazua inteira que a pessoa leva. Sem gazua (o grampo, a ponta da faca), conta um degrau abaixo do Comum.

| Quem (a conta exata; entre parênteses, a de antes) | A gazua da mesma categoria | Uma acima | Duas acima | Três acima |
| --- | --- | --- | --- | --- |
| o Leigo de Agilidade 50 | 50% (62) | 19% (29) | 1% (10) | 0% (4) |
| o Leigo de 60 | 73% (66) | 37% (32) | 3% (12) | 0% (5) |
| o Leigo de 82 | 97% (74) | 79% (40) | 10% (15) | 1% (5) |
| o Iniciante de 70 | 93% (77) | 67% (44) | 6% (18) | 0% (6) |
| o Treinado de 80 | 99% (86) | 90% (57) | 17% (26) | 1% (9) |
| o Mestre de 90 | 100% (93) | 99% (70) | 39% (36) | 3% (13) |
| o Lendário de 100 | 100% (97) | 100% (80) | 68% (48) | 7% (20) |

Como ler: a mão boa abre a fechadura do par sem susto, e a de uma acima quase sempre; duas acima ainda tranca, menos para o Lendário. Continua sendo a gazua que decide.

### 18.4 Achar e arrombar

Achar não tem ferramenta: é o olho (23 + 6 por categoria). A Percepção 50 de Leigo acha a coisa escondida Comum em 79% (77), a Incomum em 55% (52), a Rara em 31% (29); o Treinado de 60, em 98% (91), 88% (74) e 69% (48). Arrombar é a Força e a arma de impacto em uso (a maça, o martelo, o malho); sem ela, o ombro conta um degrau abaixo do Comum, e a mão de manha não soma. Com a arma da categoria da porta · uma abaixo · duas abaixo: Força 40, 40%, 15%, 2% · **50, 64%, 31%, 4%** (62, 29, 10) · 60, 83%, 53%, 7% · 70, 94%, 74%, 15% · 80, 99%, 90%, 30% · 90, 100%, 97%, 51%. Cada tentativa de arrombar faz barulho (a conta do alarme é da masmorra).

### 18.5 Falhar feio

Abrir, desarmar ou arrombar que falha por 5 ou mais entorta a gazua (ou gasta a arma de arrombar): perde 1 de durabilidade, e a zero ela quebra e não conta mais. Desarmar que falha por 5 ou mais dispara a armadilha em quem desarmava. Falhar por menos não acontece nada: tenta-se de novo, no tempo da masmorra. A quem tem o Casaco Vazio, a falha pergunta antes de valer (33.16).

### 18.6 O dom da manha: "a mão leve"

Soma +1 (o Dom) ou +2 (o Grande Dom) nos testes em que a mão soma (andar escondido, escutar, achar, abrir, desarmar, notar a emboscada); não no arrombar, que é força bruta. Fica escondido como todo dom: entra no dado, não entra na conta que vai à mesa, e se mostra no teste que ele decidiu ("sem o dom, não passava").

### 18.7 O povo no teste

Cada povo pode somar num teste do ladino (o passo leve, o olho bom, o faro da pedra, a mão miúda), até +10 num teste (a etapa do Dia 310: era +2, e o jogador pediu que o povo pese). Os números de cada povo estão no capítulo dos povos (19.7); o humano não soma nada.

### 18.8 A mão sobe fazendo

A escada da manha é a das armas, vezes o talento:

| Talento | Iniciante | Treinado | Mestre | Lendário |
| --- | --- | --- | --- | --- |
| Comum | 40 blocos | 160 | 500 e o feito | 1.500 e o feito |
| Jeitoso | 27 | 107 | 334 e o feito | 1.000 e o feito |
| Prodígio | 20 | 80 | 250 e o feito | 750 e o feito |

- **O feito.** De Mestre para cima, os blocos não bastam: o Mestre pede abrir uma fechadura ou desarmar uma armadilha Rara de verdade (não no treino); o Lendário, uma Épica. A maior categoria que a pessoa já abriu ou desarmou fica marcada nela; quem já tinha os blocos sobe no mesmo passo em que faz o feito.
- **Na masmorra.** Cada bloco que fecha lá dentro em que a pessoa andou escondida, escutou, procurou, abriu ou desarmou soma 1 bloco de treino de manha (no máximo 1 por bloco, como a procura da caça).
- **Em casa.** `manha.py treinar N`: com uma gazua (a fechadura velha, o passo macio no pátio), bloco pesado, como o treino de arma. Sem gazua inteira, não há o que treinar, e o comando recusa antes de gastar o tempo.
- **O teto do talento** vale aqui como em todo caminho: o Negado não passa de Iniciante; o Lerdo, de Mestre.
- Quanto leva: o Iniciante em 20 dias de 2 blocos de treino (o Jeitoso, 14); o Treinado em 80; o Mestre, uns 250 dias e o feito.

### 18.9 O golpe pelas costas (a resposta E1 a)

Quem tem a manha de Treinado ou mais dá, na primeira rodada, contra o lado que foi surpreendido, o primeiro golpe de corpo a corpo da luta com +4 no acerto e os dados rolados 3 vezes ("pelas costas"). Não derruba, e vale uma vez por luta. A luta de quem não tem a manha de Treinado é a de sempre, dado por dado. Medido (4.000 lutas, semente fixa; nível 50, o ladino de espada e couro Raros contra o gêmeo de espada, malha e escudo Raros, colados, o gêmeo surpreendido): o ladino vence 43,3% com o golpe e 30,8% sem ele, cerca de 12 pontos, perto do que vale o Grande Dom; e quem tem a espada uma acima vence 85,1% mesmo pego pelas costas. O item segue decidindo.

### 18.10 A gazua e a tocha na loja

| | A gazua | A tocha |
| --- | --- | --- |
| o que é | peça do Livro de Itens (ferramenta de serralheiro: ter não é crime) | bem, na carga e no estoque |
| quanto vale | pela matéria, como a adaga: Comum 10, Incomum 60, Rara 360 de prata | 1 de prata de base; o preço sai do estoque, como o dos outros bens |
| a loja compra | como peça: 40% do valor, mais a mão de comércio; a gazua ocupa o balcão como as outras peças | como bem: 60% do preço, mais a mão de comércio |
| o povo gasta | | uma tocha a cada 100 pessoas por dia (a vila de 400 queima 4 por dia e quer 120 no estoque) |

- A tocha arde um bloco na masmorra (a conta de quem a gasta é da masmorra, capítulo 17). O "vender tudo" não leva a tocha: ela é de usar, como a poção (vende-se pelo nome).
- **A chave** (a que abre uma porta ou um baú da masmorra) a loja não compra nem vende: abre uma porta só, e ninguém paga pela chave de uma porta que não conhece.
- A parte da masmorra de uma loja abre-se à parte, onde há masmorra perto (`mercado.py masmorra`): a tocha no alvo, com o povo fazendo a que gasta, e a gazua na prateleira (na vila, uma Comum; na cidade, duas Comuns e uma Incomum). A loja de sempre não muda.

### 18.11 A forja da gazua e da armadura miúda

A gazua se forja na oficina como a adaga: 1 de metal da categoria; 1 bloco pesado a Comum, 3 a Incomum, 9 a Rara; do Épico para cima, metal Raro e um núcleo (a lei da forja); o mesmo teste e a mesma falha da forja (capítulo 7). Conserta-se na bancada como as outras peças, e não se ajusta (não é peça de vestir). A armadura também se forja para o corpo miúdo (o pequenino, o gnomo): `oficio.py forjar armadura MATERIAL CATEGORIA talhe=miúdo` (ou `para=ID`: sai no corpo de quem vai vesti-la), com a mesma matéria e o mesmo teste; a que já existe se recorta no ajuste (capítulo 19).

### 18.12 O Quim, o ladino da vila de teste

O sobrinho do Lino, que abre trinco, anda calado e acha o que os outros não veem: nível 14, a manha de Iniciante (os 40 blocos que explicam a mão), adaga e couro Comuns, uma gazua Comum, 10 de prata; nasce com o talento e o dom rolados (só o Mestre sabe). Entra na vila de teste junto com a tocha e a gazua na loja, quando a etapa entra na vila (`vila_teste.py fantasia`), por eventos do gerador, sem recriar nada; a segunda vez, recusa. É quem o jogador chama para ir na frente na cripta: medido com o Quim de verdade (a MA6, 150 vidas), o grupo prudente com ele limpa a cripta em 99% e o Maro morre em 1%; sem ele, 95% e 5%.

### 18.13 O furto

Ligado na etapa do Dia 310: a regra está no capítulo 47 (47.4 e 47.5). A base é a que estava escrita (contra 20 mais a Percepção da vítima e o degrau de 3 da régua nova; 1d6 vezes 1 mais metade do grau; o triplo ou 3 dias); o que faltava era o freio, e ele é o alerta da vila: sem ele o ladino de começo tirava uns 34 de prata por dia.

### 18.14 As metas (o banco: `provas_manha.py`; o `provas_mundo.py` também o roda)

| Meta | Faixa | Medido |
| --- | --- | --- |
| MA8 a gazua pelo item: o leigo de Agilidade 60, a gazua da mesma categoria, uma acima, duas acima; o Mestre, duas acima | 55 a 75%; 20 a 40%; até 15%; menos de 40% | 73%, 37%, 3%; 39% (a conta exata; e 6.000 tentativas com o dado de verdade, que caem a até 5 pontos dela: o dado varia de uma rodada para outra). A tabela do projeto A (abrir, achar, arrombar) bate a um ponto, linha por linha |
| MA9 a gazua na loja não é mina: o robô ferreiro de loja com a gazua na lista do que forja e na prateleira, em 30 vilas | no máximo 6 de prata por dia nos 5 primeiros dias (no pior caso, 12), e 4 por dia até o Dia 30 | 4,8 por dia (o pior caso, 4,8), e cerca de 1 depois (o dado da forja é o de verdade: varia um pouco de uma rodada para outra). A tocha e a gazua compradas e vendidas de volta perdem (a tocha, metade); a chave não se vende; a prata fecha |
| MA10 o ladino aprende fazendo | 40 blocos fazem o Iniciante (o Jeitoso 27, o Prodígio 20); o Mestre pede o feito; o bloco da masmorra dá 1; o treino em casa pede gazua | sempre: 40, 27 e 20 blocos no robô que treina em casa; a Rara faz o Mestre, a Épica o Lendário; o Negado para em Iniciante |
| MA11 o golpe pelas costas | mais 5 a 15 pontos contra o gêmeo; a arma uma acima vence 80% ou mais | mais 12,5 pontos (43,3% contra 30,8%); a espada Épica vence 85,1% |

O banco confere também: a mesa e o dado somam o mesmo, em cada teste do ladino, na fuga do bicho (9.8) e no rastro (9.3); o dom escondido entra no dado e só se mostra quando decide; o povo nunca soma mais que o teto; a gazua quebrada não conta; o grupo anda no passo do mais barulhento (a malha tira 3, a luz mais 6); a gazua e a armadura miúda na forja; o Quim e a loja numa vila nova e numa cópia do save do jogador (a prata nova é a dele, 10); as recusas com a frase, antes de mudar qualquer coisa; a MESA de quem não tem manha nem gazua sai igual; a renda do furto na faixa dos ofícios.

### 18.15 Os comandos

| Comando | O que faz |
| --- | --- |
| `python3 manha.py ver [ID]` | a mão do ladino: o grau, os blocos, o feito, a gazua, e a chance de cada teste hoje (só olha) |
| `python3 manha.py chance TESTE CATEGORIA` | só olha: a chance de achar, abrir (gazua), desarmar ou arrombar contra a categoria, com a ferramenta que você leva |
| `python3 manha.py treinar N` | N blocos de treino em casa, com uma gazua (bloco pesado) |
| `python3 manha.py furtar [NOME] [ver]` · `multa` · `cepo` · `recado` · `olheiro` · `achado` · `devolve` | a mão na bolsa e o dia sem prata (47.4 a 47.6) |
| `python3 oficio.py forjar gazua CATEGORIA` | a gazua na oficina, como a adaga |
| `python3 oficio.py forjar armadura MATERIAL CATEGORIA talhe=miúdo` (ou `para=ID`) | a armadura do corpo miúdo (ou a do corpo de quem vai vesti-la) |
| `python3 mercado.py masmorra ["como foi"]` | o Mestre abre a parte da masmorra da loja: a tocha e a gazua |

Os testes do ladino na masmorra (escutar, procurar, abrir, desarmar, arrombar, andar escondido) se fazem pelos comandos da descida (capítulo 17), que chamam a conta daqui. A linha de Estado: a manha aparece no Treino e na ficha da pessoa; o "Você" da MESA mostra a mão do ladino e a chance de cada teste só para quem tem a manha, o treino dela ou uma gazua.

### 18.16 O que fica para depois

Abrir fechadura na vila, as casas e a loja de noite (etapa 3); a gente do mundo que contrata ladino ou guia; o ladino na caça (o passo macio atrás do bicho: a caça segue a de hoje, com o rastro dando o "viu primeiro"); a armadilha que se arma de novo.

---

## 19. Os povos do personagem (etapa 4b e a etapa do Dia 310)

### 19.1 Seis povos, cada um o melhor numa coisa e o pior noutra (a etapa do Dia 310)

O humano, o anão, o elfo, o meio-orc, o pequenino e o gnomo. **A lei:** cada povo é claramente O MELHOR dos seis numa coisa, e claramente O PIOR noutra, e nenhum é o melhor escolhido para tudo. A lei velha (a soma dos atributos igual à do humano, e nenhum povo acima do Grande Dom) saiu a pedido do jogador. Fica uma trava: **a arma uma categoria acima ainda decide**, contra qualquer povo; e, de peças iguais, nenhum duelo contra o humano (de espada, de adaga ou de arco) passa de 68% nem cai de 30%.
Quem não tem o povo escrito (a gente de antes, o save antigo) é humano comum: luta e trabalha como sempre, e não ganha a pressa do humano, que é de quem nasce escolhendo o povo. **O povo não se troca depois de nascer.** A gente viva de outros povos guarda os atributos que tem gravados; o que o povo soma fora dos atributos vale nela na hora. Ficam de fora: o meio-elfo, os povos das criaturas como personagem e todo povo de jogo ou livro.

| Povo | A vantagem | A desvantagem |
| --- | --- | --- |
| **humano** | **A SEGUNDA INCLINAÇÃO E A PRESSA.** Escolhe dois caminhos, e o segundo vale como caminho forte (19.5); a experiência e as marcas de habilidade rendem 25% a mais | **NENHUM DOM DE SANGUE.** Nenhum atributo acima, nenhum traço, cego no escuro, a vida curta |
| **anão** | **A FORJA E A MINA.** +4 em cada uma das três partes de trabalho da obra de metal (a Matéria, o Processo e a Técnica); +12 ao tirar metal; +2 em achar a armadilha e a passagem na pedra; vê no escuro; resiste a veneno | **LENTO.** A menor Agilidade de todos (age tarde, apanha mais); −4 ao fugir; −4 ao colher erva; −3 na Conjuração do verde |
| **elfo** | **O TIRO E O OLHO.** A maior Agilidade e a maior Percepção; no arco e na besta, +3 no acerto e +20% no dano; +4 no rastro; +2 em achar a armadilha e a passagem escondida; vê no escuro; a vida mais longa | **FRÁGIL.** O menor Vigor de todos (o PV), e pouca Força: a arma e a armadura pesadas lhe pesam |
| **meio-orc** | **A FORÇA E A FÚRIA.** A maior Força; ferido abaixo de metade do PV, +2 no acerto e +20% no dano, de perto; +2 em arrombar; vê no escuro | **A GENTE DESCONFIA.** O menor Carisma; −4 em todo pedido a gente de outro povo; a opinião de quem o conhece vale 2 a menos no pedido e no ensino (entre os seus, não); a loja cobra 10% a mais; −3 na soma do encanto |
| **pequenino** | **SEM MEDO E SEM SER VISTO.** A maior Sorte; +8 em andar escondido; +8 ao fugir (do bicho e na estrada); coragem +4 | **MIÚDO.** A menor Força; a arma pesada lhe pede 10 de Força a mais; a armadura de gente grande não lhe serve até um ferreiro a ajustar |
| **gnomo** | **O ENCANTO E O MECANISMO.** A maior Afinidade; +3 na soma do encanto; +4 de Mana; +10 em abrir fechadura e em desarmar armadilha; vê no escuro | **FRACO DE BRAÇO.** Pouco PV e pouca Força; −6 ao tirar metal e madeira; a armadura de gente grande não lhe serve até um ferreiro a ajustar |

- **A desconfiança** (o meio-orc) são duas contas, e a oferta e o pedido dizem as duas: **−4 em todo pedido** a gente de outro povo, conheça-o ela ou não; e **−2 na opinião de quem o CONHECE** (quem tem um laço com ele, ou guarda alguma memória dele), no pedido e no ensino. O desconto come a opinião boa, até zero: quem gosta pouco dele o atende como um estranho, e nunca pior.
  Quem não o conhece não tem opinião para descontar: o estranho cobra só os 4, e o mestre que nunca o viu ensina-o como ensinaria um humano. Entre gente do mesmo povo nenhuma das duas pesa: um meio-orc ouve outro sem ela. (`povos.mod(p, 'fala', com=)`, `povos.opiniao`, `povos.conhece`.)
- **O teto da Lendária** (7.3) vale para o anão como para todos, e é nele que morde: no topo do topo (tudo no máximo, as ferramentas Lendárias), ele tira a Lendária em 89% onde o melhor humano tira 81%. Abaixo do topo o anão não perde nada: os +4 por parte valem inteiros.
- **A fúria** é do braço: vale no golpe de perto, e não no tiro nem no feitiço. A luta a diz uma vez, quando começa.
- **A arma pesada** é a da tabela das armas: o machado, o martelo, o montante, a alabarda e o malho.

### 19.2 Os números de cada povo

| Povo | Força | Agilidade | Vigor | Vontade | Percepção | Afinidade | Os seis novos | Traços | Coragem | Corpo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **humano** | 0 | 0 | 0 | 0 | 0 | 0 | | | 0 | gente |
| **anão** | +5 | −15 | +10 | +10 | 0 | 0 | Carisma −5 | vê no escuro, resiste a veneno | 0 | gente |
| **elfo** | −15 | +15 | −15 | 0 | +15 | +5 | | vê no escuro | 0 | gente |
| **meio-orc** | +20 | 0 | +5 | 0 | 0 | −10 | Inteligência −10, Carisma −15 | vê no escuro | 0 | gente |
| **pequenino** | −20 | +10 | +3 | +5 | +3 | 0 | Sorte +15 | | +4 | miúdo |
| **gnomo** | −15 | +5 | −8 | 0 | 0 | +20 | Inteligência +10 | vê no escuro | 0 | miúdo |

A soma das linhas não é mais zero. Quem nasce tem os atributos do berço (ou do começo, ou do molde) mais os do povo, e são esses que ficam gravados: o povo não soma de novo em conta nenhuma. Os seis novos ganham os do povo quando se rolam, ao nascer. Ninguém fica abaixo de 5 num atributo por causa do povo. O que o povo soma fora dos atributos (a tabela de 19.1) entra por um ponto só no código, `povos.mod(p, gancho, ...)`, e a oferta, o `ver` e a mesa são escritos dos mesmos números.

### 19.3 Os traços do povo

(uma lista fechada, à parte dos traços dos bichos e da magia: não ligam a luta de magia).
- **Vê no escuro.** Na luta, de perto, o escuro pesa só a metade: −2 no golpe, e não −4. **No tiro e no feitiço que voa, o escuro pesa inteiro**, como em todos (−8): vê-se o vulto de perto, não o alvo de longe. Fora da luta, anda, procura, abre e desarma sem luz (a regra da masmorra, capítulo 17); o grupo em que todos veem no escuro dispensa a tocha. Com a tocha acesa ninguém tem o escuro, e o traço não soma nada.
- **Resiste a veneno.** O veneno que entra (do bicho, da criatura, da lâmina) tira por rodada a metade do que tiraria.
- **A coragem** (um número, não um traço): soma no teste de coragem, como a do povo das criaturas. O pequenino tem +4. Só aparece diante do que apavora (o dragão, a hidra, a alma penada) e dos sustos da luta.

O lutador leva os traços, a coragem e o nome do povo (`povo_p`; o humano não o leva), de onde a luta tira o que o povo soma nela: o tiro do elfo, a fúria do meio-orc, a arma pesada do pequenino, a Conjuração do verde do anão e a Mana do gnomo. **Na luta, o corpo miúdo é do tamanho de gente:** uma vaga no corredor, quatro batem nele, o PV de gente (o tamanho pequeno dos bichos, posto em gente, venceria o gêmeo só 30% das vezes: seria castigo, não traço).

### 19.4 O corpo e a armadura

A armadura é feita para um corpo, o **talhe**: a de gente (sem marca) ou a miúda (do pequenino e do gnomo). **A armadura de outro corpo não serve até ser ajustada:** vestir é recusado com a frase "A armadura de malha Comum é de gente grande: não serve no corpo de Pipa. Um ferreiro a ajusta (`oficio.py ajustar ITEM para=ID`)." O ajuste de hoje resolve (1 bloco e o teste de sempre: o Bento, Treinado, ajusta uma peça Comum contra 22): o ajuste que acerta **recorta a peça para o corpo de quem a pede**, para os dois lados (a de gente vira miúda; a miúda vira de gente). **A arma e o escudo não têm corpo:** o requisito de Força já cobra (o pequenino paga com a espada e mais com o malho; a adaga e o arco pedem Agilidade). As peças do começo do personagem miúdo já nascem miúdas.

### 19.5 Os caminhos fortes, o contra e a segunda inclinação

Cada povo de fora do humano tem **dois caminhos fortes** e um contra. **No caminho forte o dado do talento rola três vezes e vale o melhor, e ali ninguém nasce Lerdo nem Negado.** No contra, rola duas vezes e vale o pior. A inclinação que cai num caminho forte soma mais um dado (melhor de quatro); no contra, as duas se anulam. **A segunda inclinação do personagem humano vale como um caminho forte**, no caminho que ele quiser: é a vantagem dele. Os outros caminhos rolam como sempre, com a mesma chave do dado do mundo.

| Povo | Caminhos fortes | Contra |
| --- | --- | --- |
| humano | o da segunda inclinação, à escolha | |
| anão | a forja, a coleta | o verde |
| elfo | o arco e a besta, o verde | as armas de peso |
| meio-orc | as armas de peso, as armas de haste | o encanto |
| pequenino | a manha, o comércio | as armas de haste |
| gnomo | o encanto, o arcano | as armas de peso |

| | Negado | Lerdo | Comum | Jeitoso | Prodígio | Jeitoso ou melhor |
| --- | --- | --- | --- | --- | --- | --- |
| uma vez | 2% | 10% | 76% | 10% | 2% | 12% |
| a inclinação (melhor de dois) | 0,04% | 1,4% | 76,0% | 18,6% | 3,96% | 22,6% |
| **o caminho forte** (melhor de três) | 0% | 0% | 68,1% | 26,0% | 5,9% | **31,9%** |
| o caminho forte e a inclinação (melhor de quatro) | 0% | 0% | 60,0% | 32,3% | 7,8% | 40,0% |
| o contra (pior de dois) | 3,96% | 18,6% | 76,0% | 1,4% | 0,04% | 1,4% |

### 19.6 A vida longa

Nesta etapa **a idade só se escreve:** quem nasce agora (o personagem) tem a idade de adulto do povo mais um d10 (o dado do mundo); o save antigo fica sem idade (não se sabe). O ano que passa, a velhice e a morte de velho são da etapa 7. Ninguém vivo passa do máximo do povo (o gravador recusa, o `valida` acusa).

| Povo | Adulto aos | Velho aos | Vive até |
| --- | --- | --- | --- |
| humano | 16 | 60 | 90 |
| anão | 30 | 200 | 300 |
| elfo | 80 | 500 | 800 |
| meio-orc | 14 | 50 | 75 |
| pequenino | 25 | 80 | 130 |
| gnomo | 35 | 250 | 400 |

### 19.7 O povo no ofício do ladino

(capítulo 18). O povo soma no teste da manha, e nunca mais que 10 num teste (era 2: a lei velha). O humano não soma nada.

| Povo | Soma |
| --- | --- |
| anão | +2 em achar a armadilha e a passagem na pedra (a cripta, a mina, a ruína; na toca e no covil, não) |
| elfo | +2 em achar a armadilha e a passagem escondida |
| meio-orc | +2 em arrombar |
| pequenino | +8 em andar escondido |
| gnomo | +10 em abrir fechadura e em desarmar armadilha |

### 19.8 A gente do mundo

Cada lugar pode dizer de que povos é a gente dele (`povos`: a fração de cada povo, somando até 1; sem o campo, toda humana); cada pessoa com nome guarda o dela. A proposta para o gerador da região (etapa 7; aqui é chute, na página: `tabelas_povos.GENTE`): a capital 80 humanos em 100 (6 anões, 5 pequeninos, 4 meio-orcs, 3 elfos, 2 gnomos); a cidade da serra 65 anões; a vila da floresta funda 65 elfos; as tocas da colina 60 gnomos; a aldeia da fronteira dos orcs 25 meio-orcs; a vila do campo 14 pequeninos; os 40 rivais (etapa 5) 70 humanos. A loja de cada lugar põe na prateleira as armaduras dos corpos da gente dele, na proporção (etapa 7).

### 19.9 O personagem escolhe o povo ao nascer

, junto com a inclinação: `python3 vila_teste.py PASTA povo=anão` (a vila nova). Nasce com os atributos do começo mais os do povo, os traços, a idade de adulto do povo mais um d10, os caminhos fortes e, se o corpo é miúdo, as peças do começo miúdas. **A segunda inclinação é só do personagem humano**, e vale como um caminho forte (19.5). **O Maro segue humano:** o save não tem o campo, e o comando que acrescenta a etapa não toca nele.

### 19.10 A vila de teste ganha a gente de outros povos

(`povos.na_vila`, parte do `vila_teste.py fantasia`; só por eventos do gerador, sem recriar nada; recusa entrar duas vezes):
- **Durva**, anã, ferreira de passagem (nível 34; forja e martelo Treinados; martelo e armadura de couro Incomuns; 40 de prata; 112 anos). Vai junto se a chamam, como Tomé, e vê no escuro.
- **Brasco**, meio-orc, guarda de caravana de passagem (nível 26; malho Treinado; malho e malha Comuns; 30 de prata; 31 anos). Passou por Vau Seco e viu o que o dragão deixou (capítulo 20).
- **Ilvena**, elfa, caçadora de passagem (nível 38; arco e caça Treinados; arco Incomum, adaga Comum, couro Incomum; 25 de prata; 240 anos).
- **Nena Ramalho**, pequenina, faz o pão da pousada e mora na vila (nível 9; coleta Iniciante; 12 de prata; 44 anos).
- **Pedra Rasa ganha a sua gente:** em cada 100, 88 humanos, 8 pequeninos, 2 anões e 2 meio-orcs.
- **Na prateleira:** uma armadura de couro miúda, uma de malha miúda e um elmo miúdo de malha, todos Comuns.

Os talentos e os dons dessa gente saem pelo dado do mundo, com os caminhos fortes e o contra do povo (ninguém sabe o que tem). A prata que nasce: a das quatro pessoas (107).

### 19.11 A mesa

**Na criação**, a oferta (`cria.py ofertas`, e a MESA de quem ainda não nasceu) dá de cada povo a frase, a vantagem (+), a desvantagem (−), os números dos doze atributos, os caminhos fortes, o contra e até quando vive. No **Você**, o personagem com o povo e a idade escritos ganha uma linha com os dois lados, curtos ("Do povo dos humanos, 23 anos. A segunda inclinação e a pressa: a experiência rende 25% a mais; as marcas de habilidade rendem 25% a mais."); o humano de antes, sem o campo, não ganha linha nenhuma. O pedido diz "−4 do povo (meio-orc: a gente desconfia)" na conta e, quando quem ouve o conhece, mais uma parcela: "−2 do povo (meio-orc: a opinião de quem o conhece vale menos)"; a loja, "10% porque a loja desconfia de você"; a gravação, "o povo +3". Em **Quem está aqui**, como antes: a gente de outro povo diz o povo no começo do que ela é, e uma linha à parte diz todos os de outro povo que estão ali. O povo não tem segredo: nada vai ao SÓ O MESTRE.

### 19.12 Os comandos
```
python3 povos.py lista              a oferta dos seis: a vantagem, a desvantagem, os números, os caminhos fortes
python3 povos.py ver POVO           um povo inteiro: a oferta, e o que cada traço, o corpo e a vida querem dizer
```

### 19.13 As metas

(o banco: `python3 provas_povos.py [N]`, com 4 × N lutas por linha, de semente fixa). CO1 a CO4 e PO6 a PO8 seguem como eram. PO1 a PO5 foram reescritas com a lei nova; PO9 a PO13 são novas.

| Meta | O que se mede | Faixa | Deu |
| --- | --- | --- | --- |
| CO1 | a pessoa comum: a MESA, o lutador e a ficha com e sem o módulo dos povos | igual | igual |
| CO2 | as cinco lutas de semente fixa, com a gente feita pelo caminho dos povos | número por número | iguais |
| CO3 | o humano que nasce pelo povos.nasce: atributos, talentos e dons | iguais aos de hoje | 22 nascimentos, todos iguais |
| CO4 | o save numa cópia: abre, o Maro é humano; a gente nova só se acrescenta | campo por campo; recusa duas vezes | sim |
| PO1a | cada povo contra o humano de peças iguais: espada, adaga e arco, de dia e no escuro, níveis 5, 20 e 50 | de 30 a 68% (era de 40 a 60%) | anão de 45,9 a 60,8% · elfo de 33,4 a 63,2% · meio-orc de 52,2 a 66,6% · pequenino de 32,4 a 58,2% · gnomo de 32,2 a 49,2% (1.200 por linha) |
| PO1b | o caminho forte de arma: o elfo no arco; o meio-orc na maça, no martelo e no malho | de 55 a 68% | elfo de 57,8 a 60,4% · meio-orc de 58,7 a 63,2% |
| PO1c | a arma pesada (o malho) na mão do elfo, do pequenino e do gnomo | até 35%, e 5 pontos ou mais abaixo da espada | de 16,5 a 30,8% |
| PO2 | cada povo contra o humano com a mesma arma uma categoria acima | até 30% (era até 15%) | o pior caso, o elfo no arco: 25,4%; os outros, até 16,0% |
| PO3 | o anão contra a aranha-de-toca | 3 pontos ou mais acima do humano, até 95% (era até o Grande Dom mais 2) | 87,7% contra 79,0% |
| PO4 | os atributos: os do começo mais os do povo; o lutador igual à pessoa gerada | sempre (era a soma zero) | 252 nascimentos, todos certos |
| PO5 | os caminhos fortes, 20.000 nascimentos por povo | Jeitoso ou melhor de 29 a 35%, nunca Lerdo; o contra, Lerdo ou pior de 20 a 25%; o resto como sempre | de 31,5 a 32,3%; nenhum Lerdo; o contra de 21,9 a 23,0% |
| PO6 | o corpo: a recusa, o ajuste, a arma e o escudo | sempre | sim |
| PO7 | o pequenino de nível 50 diante do que apavora | foge até 6% | a conta: 3,75% (o humano, 13,75%), contra o pavor de 28; medido contra o dragão jovem da serra, 4,2% (desde a fase 1b, com o pavor do jovem 29, 5,2%) |
| PO8 | a idade: ninguém passa do povo; o personagem nasce adulto | sempre | sim |
| PO9 | cada povo é o melhor na coisa dele, com o peso velho e o novo do atributo | 10 pontos de chance, ou 10% do número, sobre o segundo | a obra de metal do anão 84 contra 63% · a flecha do elfo 1,55 vez a do humano · o rastro 70 contra 48% (peso novo: 88 contra 51%) · o golpe do meio-orc 1,27 vez · a fuga e o passo escondido do pequenino 84 contra 53% (94 contra 77% na fuga, 94 contra 83% no passo) · o encanto do gnomo 70 contra 48%, a Mana 16 contra 11, a fechadura 86 contra 53% (90 contra 77%) · a experiência do humano 1,25 vez, as marcas 1,25 vez |
| PO10 | cada povo é o pior na desvantagem dele, nos dois pesos | 10 pontos, ou 10%, sob o penúltimo (na loja, o que paga mais caro) | a fuga do anão 26 contra 48% (15 contra 51%) · a erva 32 contra 48% · o PV do elfo 71 contra 85 · o pedido do meio-orc a quem não o conhece 32 contra 48% (34 contra 51%; a quem o conhece, mais 2 a menos na soma) · o malho do pequenino 0,41 vez, contra 0,63 · o metal e a madeira do gnomo 20 contra 40% (12 contra 23%) |
| PO11 | os ganchos ligados nos comandos de verdade | a diferença é a da página, em 24 pontos (o pedido ao estranho, a quem o conhece e a um dos seus; o ensino de quem o conhece e de quem não) | todos |
| PO12 | a oferta do nascimento | os dois lados, os números, os caminhos fortes, e nada do que ele soma por dizer | sim |
| PO13 | o save do mundo novo, numa cópia | `valida` limpo; ninguém fora da faixa; alguém de cada povo nasce nele | 182 vivos, 27 de outros povos, nenhum fora |

### 19.14 O que mudou do contrato, e por quê

Os números do contrato da etapa (`projeto/etapa_310/DESENHO.md`, seção 4) eram o ponto de partida. Medidos, estes mudaram:
1. **A obra de metal do anão: +4 por parte, e não +2.** A Agilidade −15 lhe tira 3 da Técnica, e a Sorte do pequenino dá 6 no Acaso: com +2 por parte, o anão passava o pequenino por pouco. Com +4, tem 84% onde o segundo tem 63%.
2. **O tiro do elfo: +3 no acerto e +20% no dano, e não +1.** Com +1, o arqueiro elfo, de PV curto, perdia do humano no arco.
3. **A fúria do meio-orc: +2 no acerto e +20% no dano, só de perto, e não +1 e +10%.** Com a metade, a arma de peso ficava em 52 a 57%.
4. **O elfo com Vigor −15, e não −12:** com −12 ele e o gnomo quase empatavam no menor PV.
5. **A fuga e o andar escondido do pequenino: +8, e não +4; a gazua e o desarmar do gnomo: +10, e não +4; a coleta de metal do anão: +12, e não +4; a do gnomo: −6, e não −3.** Com o peso novo do atributo, 15 pontos de Agilidade ou 20 de Força valem de 8 a 11 num teste: com +4, o elfo, que não tem dom de ladino, fugia e se escondia quase tão bem quanto o pequenino.
6. **O gnomo ganhou Agilidade +5** (a mão fina) e **o pequenino, Vigor +3** (de espada, no nível 5, ele estava rente aos 30%).
7. **O texto não promete o que o código não faz.** O furto na vila existe desde o Dia 310 (47.4).
8. **A arma pesada fica fora da faixa dos 30 a 68%** na mão do elfo, do pequenino e do gnomo (de 17 a 31% contra o humano): é a desvantagem deles, medida na PO1c. O caminho forte do elfo mede-se no arco; a besta pede Força, e com ela ele fica perto do humano.

### 19.15 O que fica de fora

(dito): o meio-elfo; o personagem de povo das criaturas; o preconceito entre os outros povos (só o meio-orc paga a desconfiança); o ano que passa e a velhice (etapa 7); a loja que põe na prateleira as armaduras pela gente do lugar (etapa 7; a vila de teste ganha as três miúdas à mão); na peça igual (8.8), a loja conta a armadura miúda e a de gente como iguais (o feitio não olha o corpo: é pequeno, e fica dito); o herdeiro de outro povo (etapa 6: o herdeiro de um elfo pode ser um bisneto).

---

## 20. Os dragões (etapa 4b)

### 20.1 Três tipos, pelo lugar onde vivem

O dragão não segue esquema de cores: o tipo é o lugar onde ele vive. O dragão, o verme e a serpe são da fantasia comum e do folclore.

| Tipo | Onde vive | O sopro | Os traços do tipo | Ferido (a fase) | Em casa |
| --- | --- | --- | --- | --- | --- |
| **o dragão da serra** | serra, ruína alta | o fogo | voa | abaixo de 30% do PV: **no covil, desce ao chão em fúria** (deixa de voar; fica ardente: quem o golpeia de perto se queima, e a ferida que ele abre queima); **fora do covil, foge pelo ar** | ao ar livre |
| **o verme do brejo** (sem asas) | brejo | o bafo podre | veneno (o golpe envenena) | abaixo de 50%: **enrosca na lama** (passa a agarrar quem está colado) | na água (pesa para os dois lados) |
| **o dragão das grutas** (sem asas) | caverna, ruína funda, o fundo da masmorra | a brasa e a fumaça | noturno (o escuro não lhe tira nada), agarra | abaixo de 50%: **bebe o sangue de quem prende** (o golpe que fere o faz recobrar PV) | no escuro |

O sopro do verme não envenena: só o golpe do corpo envenena, como em todo bicho de veneno.

### 20.2 Cinco idades, uma por grau

| Idade | Anos | Grau | Categoria do corpo | Tamanho | Nível | PV | Traços da idade |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **filhote** | até 30 | D | Incomum | médio | 30 | 147 | sopro |
| **jovem** | de 30 a 150 | C | Raro | grande | 80 | 480 | sopro, apavora |
| **adulto** | de 150 a 500 | B | Épico | enorme | 110 | 817 | sopro, apavora, couraça |
| **velho** | de 500 a 1.000 | A | Único | enorme | 160 | 1.100 | sopro, apavora, couraça, resiste |
| **ancião** | mais de 1.000 | S | Lendário | enorme | 220 | 1.337 | sopro, apavora, couraça, resiste |

O corpo é a arma e a armadura, com a categoria da idade: o filhote morde e arranha (garra e presa); do jovem em diante, garra, bocarra e cauda, uma a cada golpe. A escama vale como malha. Os atributos (Força, Agilidade, Vigor, Vontade, Percepção, Afinidade): o filhote 70, 80, 70, 50, 70, 40; o jovem 120, 70, 150, 60, 75, 45; o adulto 140, 70, 150, 80, 85, 50; o velho 160, 70, 200, 90, 90, 55; o ancião 180, 70, 240, 100, 90, 60.
São quinze dragões ao todo (os três tipos nas cinco idades): `python3 dragoes.py lista`. **O ancião tem os números do dragão do capítulo 6**, com o tipo, a fase e o resiste. O dragão do capítulo 6 segue na página dos bichos, como estava.

### 20.3 Na luta

**O dragão é um bicho:** a luta o roda com os traços que já tem (o sopro, o voa, o apavora, a couraça, o resiste, o veneno, o agarra, o noturno), e vale a regra de ouro de sempre: conta a categoria da arma contra a da escama. O sopro pega o grupo inteiro a até 4 casas, a cada duas rodadas, sem aparo.
**O filhote é bicho de verdade:** ferido, testa a coragem e pode fugir; encurralado, luta até o fim. **Do jovem para cima, o dragão é chefe:** não foge pelo susto, e só a fase o tira da luta. **O pavor do jovem é 29** (o dos outros que apavoram, 28: `tabelas_dragoes.PAVOR`; a parte 2, fase 1b: a escada do medo segura no acuado quem antes quebrava, e o grupo de 4 do degrau passava a vencer o jovem da serra em 76-77%, fora da faixa da DR2; com o 29, 71-72%).

**A fase (o dragão ferido).** Quando o PV cai abaixo da fração do tipo, o dragão muda (a tabela de 20.1), e a luta para e pergunta.
**A fuga do que voa (a resposta E3 a do jogador).** O dragão da serra ferido, **fora do covil**, foge pelo ar: precisa estar no ar (não no chão, não agarrado, não num corredor) e ter por onde sair. Sai sem levar golpe, e a luta para e pergunta. **No covil ele não tem por onde sair** (defende o ouro) e a fase vale como fúria: luta até morrer. O dragão que fugiu volta ao covil com o PV que tinha, **dorme até sarar** (10% do PV por dia de sono) e **lembra de quem o feriu**. O verme e o dragão das grutas não voam: nunca fogem.

**O covil não ajuda o grupo contra o dragão.** Num corredor ele luta apertado e não voa, mas bate menos gente num bicho só: contra o dragão se luta na câmara aberta.

### 20.4 O corpo e o coração

| Idade | O corpo (o despojo: de metade ao inteiro, como todo bicho) | O coração |
| --- | --- | --- |
| filhote | 4 de comida, 3 de couro Incomum, 2 de osso Incomum | não |
| jovem | 10 de comida, 5 de couro Raro, 4 de osso Raro | não |
| adulto | 8 de couro Raro, 6 de osso Raro | **um núcleo Épico** |
| velho | 10 de couro Raro, 8 de osso Raro | **um núcleo Único** |
| ancião | 12 de couro Raro, 10 de osso Raro | **um núcleo Lendário** |

O verme do brejo dá, além disso, peçonha (1 Incomum no filhote; 2 Raras do jovem para cima). A matéria segue a regra de sempre (a categoria do bicho, até a Rara), e sai na categoria de quem morreu.
**O coração é o núcleo do dragão**, com o nome dele ("o coração do Tição"), contado no Livro de Itens, e não se vende em loja. **Só do adulto para cima**, porque a escada da forja só pede núcleo do Épico para cima. **O dragão morto não volta** e o dragão não cria (não há ovo nesta etapa): os corações de um mundo são os dos dragões que ele tem.

### 20.5 O covil e o tesouro

**O covil** é uma sala de masmorra (o molde covil: a boca, as galerias e a câmara do tesouro, aberta, onde ele voa e sopra) ou um ermo, com o dragão morando ali.
**O tesouro** é a prata e os bens guardados no lugar, e as peças guardadas nele (de quem morreu ali, há muito). O que ficou junto do corpo de quem morreu agora, na sala do covil, não é tesouro (17.11). **É prata que já existe:** o gerador da história a tira dos lugares que o dragão saqueou e a põe no covil, e depois ela só muda de mão. O tesouro não se refaz, a não ser pela vida do dragão, que tira dos lugares (20.6).

| Idade | A prata (até, na conta da prata do mundo) | Peças | A melhor peça |
| --- | --- | --- | --- |
| filhote | nada | nenhuma | |
| jovem | 1% | 2 a 3 | Rara |
| adulto | 3% | 3 a 5 | Épica |
| velho | 6% | 4 a 6 | Única, se houver sem dono |
| ancião | 10% | 5 a 8 | Lendária, se houver sem dono |
| **todos os covis juntos** | **25% da prata do mundo** | | |

**Morto o dragão, quem ficou com o campo leva:** o corpo, a prata e os bens em partes iguais entre quem lutou até o fim; as peças do tesouro e o coração com quem comanda. Sem ninguém com o campo, o coração fica no chão, junto do corpo, e o tesouro fica onde está.

### 20.6 A vida do dragão (o mundo sozinho, todo dia)

| Idade | Dorme depois de comer | O ataque (de noite) | O tributo (por estação, da vila dele) |
| --- | --- | --- | --- |
| filhote | de 10 a 20 dias | não ataca vila: caça no ermo | |
| jovem | de 20 a 40 dias | come 30 de gado, leva de 5 a 20 de prata, mata de 0 a 1 | não cobra |
| adulto | de 30 a 60 dias | 60 de gado, de 20 a 60 de prata, de 0 a 3 mortos | 3% da prata da vila |
| velho | de 90 a 180 dias | 120 de gado, de 50 a 150 de prata, de 1 a 5 mortos | 5% |
| ancião | de 300 a 400 dias | 200 de gado, de 100 a 300 de prata, de 2 a 8 mortos | 8% |

1. **Dormindo:** nada acontece; o ferido sara 10% do PV por dia.
2. **Acordado:** do adulto para cima, se a vila dele ainda não pagou a estação, ela paga o tributo (a prata sai da vila e entra no tesouro), e ele come no ermo. Sem tributo (o jovem), ou sem prata para pagar, **ataca de noite**: o gado é comido (sai da comida da vila), a prata vai para o tesouro, e morre gente do povo da vila. Depois, dorme.
3. O acaso é o do mundo; a prata só muda de mão.

**Nesta etapa nenhum dragão adulto mora perto de vila:** o tributo seca a prata da vila, e nada a repõe antes da etapa 3. Medido: um ano do jovem ao lado de uma aldeia de 120 dá de 12 a 13 ataques; o povo vai de 120 a perto de 112, a prata da aldeia de 600 a perto de 450, e o tesouro cresce o mesmo tanto que a aldeia perde.

### 20.7 Roubar o tesouro de quem dorme

É a cena da masmorra (capítulo 17): o grupo escondido na câmara do dragão que dorme. Cada **punhado** custa um lance e é mais um teste de andar escondido (o do mais barulhento, o dado do ladino, capítulo 18), em rolagem oculta.
- **O punhado** é a sexta parte da prata que havia no covil quando o dragão adormeceu. Acabada a prata, é uma peça guardada (a que a mão alcança).
- **A vigília do dragão** (o número contra o qual se anda escondido): **27 + a Percepção dele, que não rola (37.1), + 2** (ele dorme leve sobre o ouro), **e mais 2 a cada punhado já tirado no mesmo sono** (o ouro mexido o inquieta). O filhote começa em 42; o jovem, em 43; o adulto, em 47; o velho e o ancião, em 48 (antes: 29, 29, 30 e 31). O ladrão Treinado de Agilidade 80 tira o primeiro punhado do jovem em 4 de 5; o Treinado de 50, em 1 de 5: quem não é ligeiro não rouba dragão.
- **Falhou: ele acorda**, não é surpreendido, e age antes de qualquer fuga pelas galerias: na masmorra, a luta abre ali, perto, sem a escolha de recuar. Quem entra na câmara sem passar pela vigília (escondido e falhou, ou sem se esconder) também o acorda, com a luta ali. **Acordado, ninguém rouba:** o ladrão é visto, e quem recua tem o dragão atrás (a luta abre na sala de trás, fora da casa dele).
- Quem rouba não sabe o quanto falta para ele acordar (a rolagem é oculta; o número fica com o Mestre).

**O ladrão robô** (o ladino Treinado de couro, Agilidade 80, no escuro, entra uma vez por sono, tira um punhado e sai; se acorda o dragão, luta de verdade): ao lado do jovem, morre no ano em 87 a 93% das vidas e tira uns 1,2 de prata por dia de vida; ao lado do adulto, morre em 95 a 99% e tira uns 4,5 por dia de vida, perto da diária. **É aposta, não renda.**

### 20.8 O que se conta, e o que só o Mestre sabe

**Na MESA, em "O que se conta":** de cada dragão que a gente dali conhece, o boato do último ataque, sem número e sem tesouro. Exemplo: "Conta-se que o Tição, um dragão jovem da serra, mora na Serra Fria, e que há 6 dias levou gado de Vau Seco. Vau Seco fica longe daqui." Passados 60 dias do ataque, a pousada só conta que ele mora lá. Quem conhece um dragão é a vila que ele ataca e os lugares a que a fama dele chega.
**No SÓ O MESTRE:** cada dragão do mundo, com o PV, até quando dorme, a vigília, os punhados do sono, o tesouro (a prata e as peças), a vila, os ataques e de quem ele lembra.
**A ameaça** (`dragoes.py ameaca TIPO IDADE [arma=CAT] [armadura=CAT]`) é a frase do chefe: ninguém a sabe de graça; o Mestre a lê quando a cena põe o dragão à frente. Ela diz o grau, o tamanho, o corpo, os traços, a fase, o que dá morto e a conta da regra de ouro.

### 20.9 Os comandos

```
python3 dragoes.py lista                                  os quinze dragões
python3 dragoes.py ver TIPO IDADE                         a ficha de luta, o corpo, o coração e a ameaça
python3 dragoes.py ameaca TIPO IDADE [arma=CAT] [armadura=CAT]
python3 dragoes.py mede TIPO IDADE NÍVEL CATEGORIA [homens=4] [lutas=200] [covil=sim|nao] [dorme=sim] [arma=CAT] [armadura=CAT]
                                                          a régua, em lutas de ensaio (nada é guardado)
python3 dragoes.py covil [LUGAR]                          SÓ O MESTRE: o dragão, o sono, o PV, o tesouro, a vila, a vigília
python3 dragoes.py covil poe LUGAR TIPO IDADE "Nome" [vila=LUGAR] [tesouro=N] [dorme=DIAS]
                                                          o Mestre funda um covil (vai ao SÓ O MESTRE)
```
(TIPO: serra, brejo, grutas. IDADE: filhote, jovem, adulto, velho, ancião.)
Na masmorra, quem monta a luta da câmara é o `masmorra.py`: o dragão entra com o PV de agora, acordado ou dormindo, na sala onde mora não tem por onde sair (em qualquer molde), e a luta tem o tempo da casa dele. O covil do gerador (`masmorra.py gera covil "Nome"`, SÓ O MESTRE) põe na câmara do fundo o dragão da categoria dela, com o tesouro e as peças. A frase da ameaça é a mesma pelos dois caminhos (`bichos.py ameaca dragão-da-serra-jovem` lê o `dragoes.ameaca`). No fim da luta, as contas do dragão saem sozinhas (o morto, o fugido, o corpo, o coração, o tesouro).

### 20.10 A vila de teste: o Tição, longe (a resposta E4 a do jogador)

O comando da vila de teste com a etapa inteira acrescenta, só por eventos, sem recriar nada (e recusa rodar duas vezes):
- **Vau Seco**, uma aldeia de 120, com mercado (600 de prata), ao pé da serra. **Fica longe:** não é vizinha de Pedra Rasa, e não há estrada daqui até lá.
- **A Serra Fria**, o ermo do covil, vizinha de Vau Seco (a 6 blocos de caminho).
- **O Tição**, dragão jovem da serra, de 60 anos, que dorme mais 20 dias sobre o tesouro: **300 de prata, a Lâmina de Vau Seco** (uma espada Rara, de quem o enfrentou por último) **e um escudo Incomum**. O último ataque a Vau Seco foi há 6 dias, e a pousada de Pedra Rasa conta.

**O Maro não o alcança:** o Tição é a ameaça que se conta e não se caça no nível 5. Quando acorda, ataca Vau Seco, e a pousada conta de novo. A prata que nasce: a de Vau Seco (600) e o tesouro (300).

### 20.11 As medidas (o banco: `provas_dragoes.py`)

As lutas são as do motor, em ensaio; o grupo é o homem do degrau das criaturas (espada, malha, elmo e escudo da categoria, no nível de referência: Incomum 30, Raro 50, Épico 90, Único 120, Lendário 150), com Vontade 80 do Épico para cima.

| Meta | O que se mede | Faixa | Medido |
| --- | --- | --- | --- |
| DR1 | o filhote (foge ferido) contra um homem do degrau, cada tipo em casa | de 40 a 65% | de 52 a 63% (ele foge em 20 a 31%) |
| DR2 | do jovem ao ancião, em casa, no covil, contra 4 do degrau | jovem 50 a 75; adulto 45 a 70; velho 25 a 50; ancião 5 a 25 | jovem 57 a 70; adulto 53 a 64; velho 32 a 41; ancião 12 a 18. **Com a escada do medo (fase 1b): o jovem da serra ia a 76% (fora da faixa; sem a escada, 73% em 1.000 lutas); com o pavor do jovem 29 (20.3), jovem 57 a 74 (a serra, 71-72% em 1.000 lutas); adulto 55 a 69; velho 35 a 43; ancião 9 a 17** |
| DR3 | o ancião contra 6 do degrau | de 65 a 90% | de 78 a 84% |
| DR4 | o conjunto uma acima; uma abaixo | 90% ou mais; 10% ou menos | 100%; 0% |
| DR5 | um homem do degrau sozinho contra o jovem ou maior | até 5% | de 0 a 0,5% (ele morre em mais da metade) |
| DR6 | o jovem da serra no covil contra 4 de nível 50 Raros; com a arma Épica; tudo Incomum | de 55 a 80%; 90% ou mais; até 5% | 70% (0,46 morto por luta; morre alguém em 33%); 96%; 0% |
| DR7 | a fase para a luta; no covil nunca foge; fora dele, o da serra foge | sempre; nunca; de 60 a 95% | sempre; nunca; 71% |
| DR8 | dormindo (ele perde o primeiro turno) | 5 pontos ou mais | 10 pontos (81% contra 70%) |
| DR9 | o PV de agora; o morto, o corpo, o coração; o fugido | sempre | sempre |
| MI1 | a prata do mundo em cada passo (pôr o dragão, um ano, a luta, o tesouro, a venda) | a mesma (o tesouro conta uma vez, quando nasce) | fechou |
| MI2 | o corpo e o tesouro do jovem vendidos em Pedra Rasa | a loja paga até a caixa; o preço cai a cada venda; a peça que a caixa não paga é recusada | 847 de prata (a caixa de 2.000 vai a 1.153); o couro Raro de 111 a 42; a malha Épica recusada |
| MI3 | o dragão morto não volta | um ano depois, sem dragão e sem prata nova no covil | sim |
| MI4 | o ladrão robô, um ano ao lado do jovem e do adulto | morre em 80% ou mais; tira até 6 de prata por dia de vida | de 87 a 93% e de 95 a 99%; 1,2 e 4,4 a 4,7 |
| MI5 | um ano do jovem ao lado de uma aldeia de 120 | perde até 10% do povo e até metade da prata; o tesouro cresce o que a aldeia perde | 12 ataques; 120 a 112; 600 a 447; o tesouro de 300 a 453 |
| MI6 | os covis juntos | até 25% da prata do mundo | 9% na vila de teste |

**Como ler:** o jovem é a primeira caça de dragão de um grupo de veteranos, e mata um em cada três grupos que o enfrentam. Uma categoria na arma muda tudo; uma abaixo, é morte certa. Quanto mais velho, mais ele pede gente além da peça: o ancião é a calamidade (quatro heróis Lendários morrem quase todos; seis vencem quatro vezes em cinco).

### 20.12 O que fica para depois

- O ovo e o dragão que cria; o dragão que fala, negocia ou lança feitiços; montar dragão; o dragão aliado.
- O sopro que envenena (o verme envenena só pelo golpe; o bafo dele não envenena, e a serpe segue como é).
- A caça num ermo com dragão (o `caca.py` não o encontra: o dragão de ermo só entra na luta pela mão do Mestre ou pelas funções do `dragoes.py`).
- O dragão como frente e calamidade (etapa 6): o jovem que ataca é uma frente pronta; o que fugiu ferido volta e lembra de quem o feriu; o ancião acordando é calamidade.
- O dragão que envelhece na história e o gerador da região, com quantos dragões há e onde (etapa 7). O tributo que drena as vilas pede a prata nova da etapa 3.

---

## 21. A região e a estrada (etapa final)

O mundo novo é uma REGIÃO: 16 lugares de povo (a capital de uns 4.000, 2 cidades de 1.500, 5 vilas de 400, 5 aldeias e 3 postos de 120), 6 ermos com bichos e matéria
contados, 8 masmorras e 24 estradas. Os números moram no `tabelas_regiao.py`; o contrato, no `projeto/ETAPA_FINAL.md`. O mundo sem região (a vila de teste, o `ensaio/`)
não tem nada deste capítulo e joga como antes.

**21.1 A estrada é um lugar** (`tipo: "estrada"`): liga dois lugares de povo (`ponta`), leva de 1 a 6 blocos (`longe`), tem o perigo que o povo conta (1 tranquila,
2 de assalto às vezes, 3 perigosa), os salteadores contados nela (`bando`), o ermo por onde passa (`passa`) e pode estar FECHADA (por uma frente). O que cai nela fica nela;
quem morre nela fica nela. A estrada não é vizinha de ninguém (a caça nunca a lista).

**21.2 A viagem** (`viagem.py ir DESTINO [com=ID,ID]`): andar a estrada bloco a bloco, esforço leve, com quem vai junto. Enquanto a viagem está aberta (`marca.viagem`),
a gente está NA ESTRADA: os atos da vila são recusados, come-se da carga, dorme-se no chão (`viagem.py acampa N`). Viagem, saída de caça e descida nunca juntas.

**21.3 O encontro**, a cada bloco, pelo acaso do mundo: a chance é a base do perigo (2%, 5%, 9%) mais 1,2% por salteador na estrada, vezes 1,5 de noite. Quem aparece sai da
conta real: os SALTEADORES (de 2 a 5, do nível do perigo; pedem pedágio: 4 de prata por cabeça de quem viaja, mais 1 por salteador) ou, num terço das vezes, um BICHO do ermo
por onde a estrada passa. Diante do encontro: `pagar` (a prata vai para o bando: o estoque da estrada é a bolsa dele), `atacar` (a luta do `ato.py luta`, com paradas) ou
`fugir` (2d20 + os dados e o bônus da Agilidade contra 23 + quantos são; falhando, a luta abre com quem viaja surpreendido). A fuga soma o povo (o pequenino +8; o anão −4: 19.1).

**21.4 As contas da luta na estrada**: o salteador morto sai do bando; a bolsa dele (a parte da prata da estrada que era dele) vai a quem ficou com o campo, em partes iguais;
o bicho morto sai da conta do ermo, e o despojo vai à carga. Quem perde o campo é roubado (os salteadores levam metade da prata de cada vivo) e volta ao lugar de onde saiu.

**21.5 O povo em número**: cada lugar tem o povo (`pop`), a produção e o consumo da etapa 2. Com o celeiro abaixo de 8 dias de comida, o povo começa a sair para o vizinho mais
farto (meio por cento por dia), um faminto pode virar salteador nas estradas do lugar, e nasce a FRENTE DA FOME; sem comida nenhuma, morre um por cento por dia. A produção
acompanha o povo que fica.

**21.6 O comércio entre lugares** (os mercadores, em número): por estrada aberta e sem bando grosso, quando o preço de um bem do outro lado passa de 1,35 vezes o daqui, uma
parte do estoque daqui vai para lá, e a prata faz o caminho de volta, no preço do meio. Nada nasce: a comida, o metal, o sal andam de onde sobram para onde faltam.

**21.7 A guarda** (em número) de cada lugar patrulha as estradas dele: às vezes tira um salteador.

## 22. A gente com nome: a memória, o querer, a notícia e a caixa (etapa final)

**22.1 A memória**: cada nomeado guarda até 12 fatos com peso (de −5 a 5): de quem, o quê, quando (`gente.lembra`). Passando de 12, sai o de menor peso (entre iguais,
o mais velho). A OPINIÃO de alguém sobre outro é a soma dos pesos dele sobre o outro (de −10 a 10), e os porquês são os três fatos de maior peso. A MESA mostra o que a
gente do lugar lembra do personagem. Os laços (pai/mãe, filho/filha, irmão/irmã, cônjuge, aprendiz, mestre, jurado, amigo, rival, inimigo) moram em `lacos`.

**22.2 O querer da semana**: no primeiro dia de cada semana, cada nomeado quer uma coisa do papel dele (`tabelas_regiao.QUERER`), e o querer vira ato com efeito: o ferreiro
forja para a loja (o metal sai do estoque, a peça entra na prateleira, a loja paga 40%), o caçador caça (a contagem do ermo cai, a carne e o couro entram), o guarda patrulha
(o bando cai; às vezes ele morre na emboscada), o senhor cobra o imposto e paga a missão contra a frente, o ladino furta (e, com única, escapa mais), o velho conta a história (uma linha da crônica vira
notícia)... Querer que não cabe (falta a matéria, falta a prata) não acontece.

**22.3 A notícia**: todo evento que importa nasce como notícia num lugar de povo e anda UMA ESTRADA POR DIA, pelas estradas abertas; do quarto salto em diante é BOATO ("dizem
que..."); some 90 dias depois de nascer. O personagem só lê o que chegou aonde ele está (a MESA mostra as 6 mais novas). A JANELA DO MUNDO chega a todo lugar no mesmo dia:
a primeira limpeza de uma masmorra, a peça Única ou maior que nasce, a Lenda que morre, a frente que acaba, o torneio.

**22.4 A caixa de entrada**: o que toca o personagem chega como pedido com prazo (`{de, pede, prazo, opções, padrão}`). Só escreve quem tem motivo no estado (o ferreiro com
menos da metade do metal que a loja quer ter, o parente com fome...). Cabem 7; o oitavo força o mais velho. VENCIDO O PRAZO, VALE O PADRÃO, sempre com custo (quem pediu lembra
que você calou, −2; o cliente vai ao rival). `caixa.py pergunta XID` abre a pergunta do turno ligada ao pedido; o `turno.py fecha` recusa fechar com pedido vencendo hoje ou
amanhã sem pergunta ligada; `caixa.py responde XID LETRA` cumpre a escolha do jogador.

## 23. As missões (etapa final)

Cada lugar de povo tem um QUADRO (a capital aguenta 6 missões abertas; a cidade, 4; a vila, 2; a aldeia e o posto, 1; a missão de perto do personagem, 44.2, não conta nas vagas). Quem tem motivo põe a missão e paga da bolsa dele
(até 60% dela): o caçador contra os bichos que rondam, o mercador que quer escolta, o senhor e o capitão contra a frente que ameaça as terras deles, contra a masmorra ao lado.
Os tipos: CAÇA (matar N de uma espécie num ermo: conta pelo registro, nos eventos em que quem tomou estava), ENTREGA (levar N de um bem a quem pediu), LIMPAR (a masmorra até o
chefe do fundo), MATAR (o dono da frente), ESCOLTA (levar alguém até um lugar, vivo) e INVESTIGAR (abrir o que a frente esconde). Qualquer um cumpre: o personagem e os rivais.
**LIMPAR contra a horda da toca** (a frente que se barra pelo covil; o alvo é a espécie, não um lugar; a conferência do Dia 59): "limpar a toca dos goblins do Souto das Águas, até não sobrar
goblin ali" (o chefe não precisa morrer: sem cabeças na toca, ele cai ou foge com ela, e some na virada; a junção ao jogo). Está cumprida quando o dono da frente caiu (a toca sem cabeças) ou a frente foi barrada, **e** quem tomou (ou o grupo dele, nos eventos em que ele estava) tomou parte: matou
da espécie desde que tomou, ou estava no evento em que o chefe ou as cabeças da toca caíram. O rival não a toma (a conta dele não tem a toca como alvo: medido, com o rival tomando-a,
uma frente a mais do Dia 1 era barrada em todo ano, e o banco do ano, o AN6, saía da faixa).
Tomar só se toma no quadro (o do lugar, ou o de uma vila encostada no mato da missão: 44.2; `missoes.py toma MID`); cumprida (`missoes.py entrega MID`), a paga sai da bolsa de quem pediu, a fama sobe e quem pediu lembra (+3).
A MISSÃO CONTRA A FRENTE, cumprida, tira um passo dela; cumprida com a frente no zero, a barra. Quem toma e não cumpre no prazo perde 1 de fama, e quem pediu lembra (−2). A que já não cabe no prazo, indo na hora, o `toma` recusa e diz a conta (`toma MID mesmo` vai assim).

## 24. A corrida: os rivais, o ranking, o torneio, o leilão (etapa final)

**24.1 Os 40 rivais**: aventureiros nativos, de novatos (nível 5 a 12) a três Lendas vivas (120 a 200, com as Lendárias), em 6 guildas e soltos. Doze deles são de magia, das quatro tradições (o capítulo 39). Disputam a mesma escada, pela
mesma regra. POR SEMANA escolhem um plano: a missão do quadro, a masmorra que ninguém limpou, o chefe do ermo (o núcleo), a forja do núcleo, o descanso (se estão feridos), ou a
caça para viver; cada um só aceita o que a ousadia dele deixa (a chance mínima: novato 25%, oficial 33%, veterano 50%, Lenda 60%) e escolhe o de maior valor esperado.
A guilda vai junto (até 4 da mesma casa).

**A masmorra é rara para eles** (`rivais.chance_descida`, `RIVAL['desce']`; RG17): na semana em que escolhe, o bando só pensa em descer em 1,5% das vezes, e pela chance de chegar ao fundo, nível por nível; no mundo todo,
umas duas das oito por ano. À porta de cada nível, se a chance caiu abaixo de 0,8 da ousadia dele, volta inteiro. (Antes, duas salas com o mesmo bicho quebravam a conta: o bando aceitava a missão com 98% e morria
sempre, e em alguns mundos acabavam 30 dos 40 num ano.)

**24.2 A conta rápida** (`conta.py`): longe do personagem, a luta não roda rodada a rodada: a chance de vencer sai de uma curva (o tempo que cada lado leva para derrubar o
outro, pela regra de ouro do triplo por categoria; a diferença de categoria; quantos são; a defesa; a mão; a força; e os traços que pesam: o sopro, o veneno, o regenera...),
AFINADA CONTRA O `luta.py` em 1.500 casos de 48 lutas cada: erra uns 5 pontos em casos novos (a meta: menos de 8). Quem perde a luta da conta pode morrer (70% vezes o quanto
a luta era ruim; quem vai junto, 60% disso) ou sair ferido; MORRE DE VEZ, e o que levava fica onde caiu (a guilda recolhe o corpo e as peças; o solto, o povo acha na semana).
A caça para viver também mata (por semana: novato 0,8%, oficial 0,5%, veterano 0,3%, Lenda 0,1%).

**24.3 A escada dos rivais**: limpando a masmorra, levam o tesouro (a prata livre das salas e as peças guardadas) e, do chefe do Épico para cima, o núcleo; matando o chefe
do ermo (a serpe, a hidra, o dragão), o núcleo dele. Com o núcleo e 40% do preço da obra na mão, levam-no ao mestre ferreiro da capital (forja 6): a peça sai inteira em
60% (cada categoria acima do Épico, vezes 0,75), uma categoria abaixo em mais 25%, e senão o núcleo se perde; a obra leva 3 elevado à categoria dias (o Épico, 27) e custa 8%
do valor da peça. A cada estação entra gente nova (metade dos que faltam para 40), com a prata que a família dá.

**24.4 O ranking** sai toda semana: a fama mais 5 por categoria da melhor arma e da melhor armadura em uso. **O torneio do rei**, no dia 150 de cada ano, na capital: os 8
do ranking em chave, um contra um pela conta rápida; o vencedor leva 20 de fama e o prêmio da bolsa do senhor da capital. **O leilão da capital**, a cada estação: o que é
Único ou maior e os núcleos que os rivais guardam sem usar vão a lance; o personagem dá o dele com `rivais.py lance ITEM PRATA` (vale se ele estiver na capital no dia).

## 25. O medo: as frentes, a calamidade, a morte e o herdeiro, o diretor (etapa final)

**25.1 As frentes**: 13 no Dia 1 (4 ameaças: o bando da estrada, a horda da toca, os mortos da cripta, o dragão jovem; 4 ambições: a casa que quer a coroa, o cartel do
metal, o culto, a guilda que corre atrás da masmorra funda; 2 faltas sorteadas entre a seca, a mina que alaga, a praga do gado e a falta de sal; 2 mistérios: os sumiços e as
luzes; e a calamidade). Cada uma tem dono, meta e um RELÓGIO DE 6 PASSOS; cada passo faz efeito em número (`tabelas_regiao.FRENTES`: o estoque, a prata, o povo, a
estrada fechada, o bando, os bichos, a produção, a morte de alguém com nome, a missão posta, a fama) e manda o SINAL pela notícia. Por semana, 2d10 + a força da frente
contra 17 + a resistência do lugar (+1 a cada 20 da guarda; 3 a menos nos dois primeiros passos). O passo 6 é o DESFECHO, sem volta. O chão faz nascer outras: o celeiro
abaixo de 8 dias faz nascer a FOME.
**A pressão (o jogador, Dia 329):** a frente que passa 8 semanas sem andar ganha +1 de força na 8ª semana e mais +1 a cada semana parada, até andar; aí zera. O passo para trás
(a missão cumprida contra ela) também conta como andar. Vale para todas, a calamidade também. Antes, num lugar de muita guarda, uma frente podia parar para sempre (0% ou 1% por semana).
**25.2 Barrar uma frente**: o dono que cai (a pessoa, a toca vazia, o chefe morto, o dragão morto, a criatura caçada), a masmorra limpa, ou as missões contra ela (cada uma
tira um passo; a que é cumprida com a frente no zero a barra). Investigar (`frentes.py investigar FID`, um bloco: 2d20 + os dados e o bônus da Percepção + manha contra 25 + 2 por categoria)
abre um campo oculto por vez (o relógio, o dono, a meta, o centro); o rival que a investiga a EXPÕE (aí ela perde um passo, e o quadro passa a pedir o dono).
**25.3 A calamidade**: o dragão ancião dorme no covil sobre a peça Mítica; a frente dele rola a cada 28 dias; no passo 6 ele acorda e passa a cobrar do lugar mais perto.
**25.4 A morte, o herdeiro e o nêmesis**: a vida é uma só. Em vida, `cria.py herdeiro PID` nomeia quem segue (um parente, aprendiz ou jurado, vivo). Morto o personagem,
`cria.py herda` passa o jogo ao herdeiro: a cadeira do jogador, a casa, as peças do morto que o matador não levou (a família recolhe), e a memória dos outros pela metade
("é do sangue de..."). Não herda o nível nem a mão. Quem matou fica com o que o morto vestia e vira a frente NÊMESIS da casa. Sem herdeiro vivo, o jogo recomeça com um
estranho no mesmo mundo (`cria.py reabre` abre as perguntas de novo; `cria.py ofertas`).
**25.5 O diretor** (`diretor.py`) só escolhe até 3 frentes que podem entrar em cena no dia (as que andaram nesta semana e as mais adiantadas, a até 2 estradas do personagem)
e dois fatos do mundo que não tocam o personagem; depois de uma queda (ferida grave nos últimos 3 dias, ou o PV abaixo de um terço) prefere a ambição e o mistério à ameaça.
NÃO GRAVA NADA: o banco prova que o mundo sai idêntico com ele e sem ele. Fica no SÓ O MESTRE.

## 26. A história e o mundo gerado (etapa final)

**26.1 A história** (`historia.py`, uma função pura da semente): de 400 a 1.000 anos, ano a ano. Os reinos (o de hoje e de 1 a 3 que caíram); as casas nobres (6 a 9), com a
linhagem inteira (quem mandou, de quando a quando, como morreu) e as que caíram (sem herdeiro, ou na guerra); as guerras (1 a 3 por século: quem contra quem, o lugar saqueado,
quem venceu, as peças tomadas); as pestes e as fomes; as lendas mortas (o feito, onde morreram, a peça que deixaram) e as três LENDAS VIVAS; as PEÇAS ALTAS (12 Épicas, 4 Únicas,
3 Lendárias, 1 Mítica) com a CADEIA DE DONOS ano a ano (a mão segura de 6 a 45 anos e passa: herança, guerra, compra, roubo, o corpo; às vezes se perde numa masmorra e alguém
a acha); a ORIGEM de cada masmorra; e a CRÔNICA (umas 300 linhas: o Mestre lê inteira no `mundo.json`; a gente conta pedaços).
**26.2 O gerador** (`gera.py PASTA [semente=N]`): o mapa (os lugares longe e perto do centro; a árvore mais curta de estradas e as mais curtas que faltam até 24), os ermos, a
história, as masmorras (do Épico para cima, só as peças da história: o raro é contado), os mercados (com a prateleira pelo tamanho; a capital tem Raras), a gente com nome
(uns 190: o papel, a casa, o povo pela fração do lugar, a família, o talento e o dom, as peças), os 40 rivais e as 6 guildas, os dragões (o jovem que cobra e o ancião que
dorme), os covis, as peças altas a quem a história manda, as frentes, as missões e as notícias do Dia 1. O mundo nasce inteiro em menos de 1 segundo. Os nomes saem do
`nomes.py` (os do humano são da terra; os dos outros povos, sílabas do motor; o que bate num nome famoso da fantasia, ou num palavrão, é trocado).
**26.3 O banco do ano** (`provas_ano.py`): o mundo anda 364 dias sem personagem em 20 sementes (uns 20 segundos cada), e as metas do PROJETO são medidas: a conta fecha,
os rivais (de 4 a 12 mortes, as peças altas em mãos vivas, o ranking que troca), a primeira Épica nova (dia 40 a 110), as frentes (3 a 8 desfechos, 2 a 5 barradas), o grão
(0,6 a 2,2 da base, a fome em 20 a 60% dos mundos), o tempo e a semente; e os robôs (o parado, o afoito, o mudo). A semente que reprova não vira save: o mundo de verdade
(`motor10/mundo/`) é a semente 5, a primeira que passou em todas as faixas.

## 27. A criação do personagem (etapa final)

O personagem nasce num mundo que já é velho, DENTRO DE UMA CASA. `cria.py ofertas` mostra os 6 povos (cada um com a vantagem, a desvantagem, os números dos doze e os caminhos fortes), os BERÇOS (até 11), cada um com as três BUILDS dele (27.1), tirados do mundo (a forja de uma vila, os
caçadores de uma aldeia, a casa da guarda, a casa de comércio da capital, o santuário que cria um enjeitado, a casa nobre que manda num lugar, a torre do mago, a casa da bruxa, a do druida, a botica e a rua: o lugar, o chefe da família,
os parentes vivos, o que se leva) e os 17 caminhos da inclinação. As perguntas ficam abertas no turno (`cria.py perguntas`): 1 o povo, 2 o berço, 3 a inclinação, 4 a build, 5 a segunda inclinação
(só do humano, que a diz sempre: um caminho, ou "5r", nenhuma) e 6 o veio da única (à escolha: 33.17); o nome, o jogador diz por extenso. `cria.py nasce "1a.2c.3e.4b.5h" nome=NOME`: o personagem nasce pelo dado do mundo, uma vez: nível 5, os atributos do berço
(soma 340) mais os do povo, e o dado troca 5 pontos entre dois pares; o talento e o dom com a inclinação; a idade de adulto do povo mais 1d10; as peças, a prata (que sai da
bolsa de quem cria o personagem e, o que faltar, do caixa do lugar: nada nasce; a oferta e a pergunta do berço dizem a de hoje) e a carga do berço; a mão de Iniciante no ofício da família, com o treino que a explica; os laços com a família (dos dois lados) e a memória dela ("é do meu
sangue"). O povo que não é o da família nasce de criação. A MESA da criação mostra a oferta enxuta (27.2) antes de o personagem existir; a inteira é o `cria.py ofertas`.

### 27.1 A build do nascimento

Quem nasce escolhe também **a build**: três por berço (a, b, c), 33 ao todo. A build diz a arma (ou o foco), **duas técnicas de luta** que servem a ela (em dez builds, três: 42.7), os feitiços, se é mágica, e **uma classe Comum** (Recebida), com a habilidade única da classe.

- **É presente, e tem conta.** As duas técnicas nascem no Aprendiz e não gastam ponto da árvore (`marca.nascenca = {build, nos, tec}`; `arvore.pontos` não conta esses nós). A que vem de um nó de degrau I deixa o nó comprado, e o degrau II do ramo já abre. As duas **ocupam vaga**: no nível 5, 2 das 4. A habilidade que a classe dá não ocupa, como sempre.
- **O que a build não muda:** os atributos do berço, o lugar, a família, a tradição. A mão soma o que a do berço somava (4 pontos de Iniciante em dois caminhos, ou 2 num só), e o que se leva vale o que o berço dava, com no máximo uma peça Comum a mais (até 25 de prata de diferença): quem pede arma ou escudo a mais sai com menos prata.
- **A prata do berço** sai primeiro da bolsa de quem cria o personagem (o chefe do berço) e, o que faltar, do caixa do lugar; nada cria prata (`cria.prata_do_berco`). A oferta (a inteira, a curta, a de um berço) e a pergunta do berço dizem a prata que ele VAI levar hoje, pela mesma conta do nascimento; se é menos do que o berço daria, dizem "(a casa está apertada: daria N)". A linha de cada build diz o que ela muda no que o berço leva: as peças, a prata, a carga, os feitiços.
- **A primeira build de cada berço** é a do berço de sempre (a mão, as peças, os feitiços); só a da botica troca a mão na coleta pela da adaga, para nascer sabendo usar a arma. Quem não diz a build NÃO nasce com ela calado: o `cria.py nasce` recusa e diz o que falta (27.2).
- **A desvantagem é dita:** cada build traz na oferta o ponto fraco dela e a fraqueza da classe; o berço diz como começa na luta (forte, no meio, abaixo do meio, fraco), pela medida. Duas são **de ofício** (a Erva Ruim e a Faca e Frasco): na luta, a mais fraca das três do berço.

Medido (600 lutas por linha, o humano de nível 5, o robô dos dois lados), contra o mesmo berço como nascia antes (a arma dele, sem técnica nem classe) e contra o guarda de antes:

| Berço | Build | A arma | As técnicas | A classe | contra o berço de antes | contra o guarda de antes |
| --- | --- | --- | --- | --- | --- | --- |
| forja | a) **Quebra-Escudo** | martelo | Golpe de Quebra · Empurrão | Maceiro | 49% | 14% |
|  | b) **Muralha** | martelo e escudo | Tranco de Luta (nó) · Pele de Ferro | Guarda-Linha | 60% | 36% |
|  | c) **Ferreiro de Batalha** | malho, de duas mãos | Tranco de Luta (nó) · Giro do Malho | Malhador | 63% | 25% |
| caça | a) **Tocaia** | arco, com uma adaga de reserva | Mira Firme (nó) · Pé de Lebre · Bote da Tocaia | Mateiro | 54% | 39% |
|  | b) **Seta Ligeira** | arco, com uma adaga de reserva | Tiro Andando · Flecha de Brasa | Seteiro | 56% | 40% |
|  | c) **Espera de Javali** | lança e escudo | Guarda de Ponta · Gancho | Curtidor | 51% | 44% |
| guarda | a) **Muro de Espada** | espada e escudo, em malha | Corte Fundo (nó) · Riposta | Guarda-Linha | 56% | 59% |
|  | b) **Alabarda da Ronda** | alabarda, de duas mãos, em malha e elmo | Guarda de Ponta · Estocada Longa · Varrida | Piqueiro | 59% | 59% |
|  | c) **Maça da Ronda** | maça e escudo, em malha | Guarda de Bigorna (nó) · Golpe de Quebra | Maceiro | 54% | 60% |
| mercador | a) **Faca de Balcão** | adaga | Passo Fantasma · Guarda de Bigorna | Tropeiro | 62% | 13% |
|  | b) **Espada de Escolta** | espada | Corte Fundo (nó) · Arco de Aço | Pelejador | 48% | 11% |
|  | c) **Cobrador** | maça | Golpe de Quebra · Empurrão | Maceiro | 59% | 14% |
| templo | a) **Mão que Fecha** | maça | Mão que Estanca (nó) · Guarda de Bigorna (nó) · Dedo no Nervo | Erveiro | 57% | 18% |
|  | b) **Martelo do Altar** | maça e símbolo da fé | Golpe de Voto (nó) · Empurrão | Benzedor | 52% | 15% |
|  | c) **Porta do Santuário** | lança e escudo | Manter à Distância (nó) · Guarda de Ponta | Guarda-Linha | 59% | 25% |
| nobre | a) **Duelista da Casa** | espada Incomum (a da família) e escudo, em malha | Corte Fundo (nó) · Passo Fantasma | Pelejador | 50% | 88% |
|  | b) **Montante da Casa** | montante Incomum (o da família), de duas mãos, em malha e elmo | Riposta · Passo Fantasma | Esgrimeiro | 56% | 91% |
|  | c) **Lança de Torneio** | lança Incomum (a da família) e escudo, em malha | Manter à Distância (nó) · Estocada Longa | Lanceiro | 66% | 92% |
| torre | a) **Voz da Torre** | cajado e magia | Mana Curta (nó) · Pé de Lebre · Dardo de Mana | Conjurador | 57% | 54% |
|  | b) **Riscador da Torre** | cajado e magia | Corrente (nó) · Pé de Lebre · Sinal de Amarra | Riscador | 55% | 49% |
|  | c) **Lâmina e Faísca** | adaga e varinha | Corrente (nó) · Passo Fantasma | Guarda-Linha | 53% | 45% |
| bruxa | a) **Sangue Pago** | talismã, magia e adaga | Rito de Veia (nó) · Mana Curta (nó) | Selador | 62% | 44% |
|  | b) **Erva Ruim** (de ofício) | talismã, magia e adaga | Mana Curta (nó) · Pé de Lebre · Cobrança | Erveiro | 50% | 33% |
|  | c) **Faca da Encruzilhada** | adaga e talismã | Rito de Veia (nó) · Passo Fantasma | Gumeiro | 53% | 40% |
| druida | a) **Casca e Espinho** | cajado e magia | Guarda de Bigorna · Pé de Lebre | Silvano | 63% | 62% |
|  | b) **Flecha do Ermo** | arco | Tiro Firme · Pé de Lebre | Seteiro | 56% | 33% |
|  | c) **Mão de Folha** | cajado e magia | Mão que Estanca (nó) · Corrente · Cipó de Espinho | Erveiro | 56% | 52% |
| botica | a) **Faca e Frasco** (de ofício) | adaga | Corte Fundo (nó) · Pé de Lebre · Dose Ruim | Destilador | 54% | 6% |
|  | b) **Flecha de Botica** | arco, com uma adaga de reserva | Flecha de Brasa · Tiro Firme | Seteiro | 58% | 24% |
|  | c) **Foice Curta** | adaga | Passo Fantasma · Pé de Lebre · Dedo no Nervo | Erveiro | 55% | 10% |
| rua | a) **Faca de Beco** | adaga | Corte Fundo (nó) · Passo Fantasma | Esgueiro | 60% | 16% |
|  | b) **Flecha do Telhado** | arco, com uma adaga de reserva | Tiro Andando · Tiro Firme | Seteiro | 56% | 31% |
|  | c) **Duelista de Taverna** | espada | Teima · Passo Fantasma · Areia nos Olhos | Pelejador | 48% | 17% |

As faixas, escritas antes de medir: contra o berço de antes, a de luta de 50 a 72%, a de ofício de 30 a 72%; contra o guarda de antes, até 75%. A última não servia para a casa nobre, que com a arma Incomum da família já vencia o guarda de antes em 86 a 90%: para ela a conta é "no máximo 7 pontos acima do que já fazia". O item segue decidindo: a build dá de 0 a 16 pontos no berço dela; a arma da família dá 40.

No piso da faixa, e dito sem enfeite (a medida da junção, com as únicas já na luta; 600 lutas por linha, ±4 de ruído): o Quebra-Escudo, a Espada de Escolta, o Duelista da Casa, o Montante da Casa, o Duelista de Taverna e a Erva Ruim (esta, de ofício) ficam perto do empate com o berço de antes (de 46 a 56%, conforme a rodada). As duas técnicas delas trocam o jeito de lutar, não a conta do duelo: o Montante e a Espada de Escolta pagam o escudo, o Quebra-Escudo só rende contra quem veste ferro, e quem gasta vaga no Pé de Lebre ou no Passo Fantasma compra a saída com vida, que o duelo de robô não mede. A tabela acima é a dessa medida. A palavra do berço sobre a força na luta (forte, no meio, abaixo do meio, fraco) também é a dela: o druida, que com as únicas mede 49% contra o guarda (a média das três builds dele), é "no meio".

**O berço do druida** nasce com Afinidade 60, o que o cajado dele pede, e Vontade 50 (a soma é a de todo berço, 340). As três linhas dele na tabela vêm de uma medida própria (2400 lutas por linha, ±2). O dado do nascimento ainda troca 5 pontos entre dois pares de atributos: um druida humano em quatro nasce com a Afinidade abaixo de 60 (−1 no cajado, raro −2), e a MESA o diz ("falta atributo").

### 27.2 As perguntas e a criação reaberta

- **As perguntas, hoje:** 1 o povo · 2 o berço · 3 a inclinação · 4 a build · 5 a segunda inclinação (só o humano) · **6 o veio da única (à escolha: 33.17)**. O nome vai por extenso. Cada código se lê **pela pergunta daquele número**, e não pela posição: "4b.3c.1b.2a" vale, e o caderno de antes da build (em que a 4 era a segunda inclinação) também se lê certo.
- **O nascimento não completa calado:** sem o povo, o berço, a inclinação ou a build, o `cria.py nasce` recusa e diz o que falta (**a 6 é a única que se pode calar**). O humano diz também a 5: um caminho que não seja o da 3, ou "5r" (nenhuma); se repete o caminho, a recusa diz a saída. Quem não é humano e respondeu a 5 nasce, e a saída diz que ela ficou de lado. A resposta livre (`turno.py livre 1 "anão"`) vale, e o que se diz por extenso no próprio nasce (`povo=`, `berco=`, `inclinacao=`, `build=`, `inclinacao2=`, `veio=fundo|largo|leve|comum`) vale por cima do caderno. **O nome é de um só entre os vivos:** o de quem já vive é recusado (na luta cada um tem um nome só dele), como é o que a ordem da luta não lê (os dois-pontos, a palavra "grupo"); a recusa sugere o segundo nome. No caderno que só tem as cinco (aberto antes do veio, e a 6 do turno é outra pergunta), pergunta-se o veio junto com o nome: `python3 cria.py nasce nome=NOME veio=fundo`; o SÓ O MESTRE da criação lembra.
- **Os códigos num turno, o nome no outro:** enquanto ninguém nasceu, o `turno.py fecha` devolve as perguntas da criação às abertas, na frente, de 1 a 6, e o SÓ O MESTRE do RETOMAR diz o que o jogador já respondeu e como repetir (`turno.py responde "1a.2c.3e.4b"` e `cria.py nasce nome=NOME`). O que o nasce trocou, ou deixou de lado, a MESA e o RETOMAR dizem como nasceu ("peso (antes: forja)"). As respostas são de quem nasceu: se ele morre no mesmo turno, não passam ao próximo (é o `cria.py herda`, ou o `cria.py reabre`).
- **A letra é conferida:** os berços saem do acaso do dia e do bloco. Se a pergunta do berço que o jogador leu já não é a de hoje (o relógio andou, ou a etapa entrou no meio), o nascimento recusa e manda ao `cria.py reabre`; a MESA da criação avisa no SÓ O MESTRE. A build respondida de outro berço também é recusada.
- **O voto, o laço e a dívida do berço:** a saída do nascimento e o "Você" da MESA dizem qual é, o que proíbe e o que custa quebrar (`magia_mundo.compromisso_diz`). O voto do Martelo do Altar sai no dado do nascimento: o da lâmina ou o do socorro (a oferta diz os dois).
- **De uma vez ou em duas:** a oferta (`cria.py ofertas`) já traz as três builds embaixo de cada berço, para responder tudo numa mensagem só. A MESA da criação traz a oferta ENXUTA (menos de 13 KB: os povos inteiros, cada berço e cada build numa linha; dito o berço, as três builds dele por inteiro); a inteira fica no `cria.py ofertas`, a curta no `cria.py ofertas curto`. Se o jogador diz primeiro o berço, a pergunta 4 passa a mostrar, no caderno, só as três dele (`cria.py ofertas berco=LETRA` dá as mesmas três).
- **`cria.py reabre`** (o mundo em curso em que o personagem morreu): ele deixa a cadeira do jogador, as perguntas da criação que estavam abertas saem, as de hoje se abrem de 1 a 6 e as outras perguntas do turno vêm depois, sem se perder. Nada rola, o relógio não anda. Com personagem vivo, recusa. O próximo nasce com o número seguinte (`eu_3`, no save do jogador). O comando imprime a oferta curta e as perguntas.
- **O marco da etapa:** no save que ainda não a recebeu (sem o marco `entrada/310`), `cria.py perguntas`, `reabre` e `nasce` recusam e mandam ao `python3 etapa310.py entrada`; o mundo do `gera.py` já nasce com o marco.

## 28. Os efeitos de item e a base da luta (a parte 2, fase 1b)

O contrato é o `projeto/etapa_efeitos/DESENHO.md` (seções 3 e 4; o detalhe, `projeto/etapa_efeitos/desenho/D1_luta_e_efeitos.md`). Os números moram no `tabelas_efeitos.py` (nenhum número de efeito fora dele); o `efeitos.py` mostra (28.10). **A luta sem nada novo é a de antes, dado por dado, salvo a escada do medo** (28.6): a meta B0 roda as mesmas lutas no motor de antes e no de agora, com a escada desligada, e elas saem iguais.

### 28.1 Como se lê

| Categoria da peça | A força mais alta que cabe | Pontos de vitória |
| --- | --- | --- |
| Comum | fraco | até 5 |
| Incomum, Rara | normal | até 10 |
| Épica, Única | forte | até 20 |
| Lendária, Mítica, Primordial | apelão | até 40 |

- **Os pontos de vitória** são o quanto o efeito põe acima dos 50% no duelo de iguais (nível 50, tudo Raro, começando perto, a mão típica do nível; o duelo espelhado, cada lado começando metade das vezes). A régua tem a folga de 1 nas bordas.
- **Efeito de NÚMERO** (21): um valor por categoria, cada um dentro da faixa dela. **A peça nunca guarda o número:** ele sai da categoria que ela rende agora (a sob medida na mão de outro rende uma abaixo; a que dorme na sintonia tem os efeitos dormindo; a quebrada não tem efeito nenhum). Na peça fica só a chave (`{"chave": "gume"}`, e `"cheio": true`, e na Caçadora `"contra": "bicho"`).
- **O CHEIO** (7.15) põe o valor da categoria de cima, e se mede na faixa de cima (o Gume cheio de uma Rara é o da Épica, +30%, e cabe nos 20 da Épica). A Primordial cheia fica na Primordial. O de regra não tem cheio.
- **Efeito de REGRA** (26 nesta fase; o poder de lenda, a Sede e o vidro, os outros 3 dos 29 do contrato, são da fase 5): força fixa; só entra da porta para cima (fraco da Comum, normal da Incomum, forte da Épica, apelão da Lendária; o degrau emprestado da ferramenta abre um degrau, 7.14). **A força de cada um é a que o banco mede (28.11), nos dois sentidos** (o EF2 confere o piso e o teto de todo efeito que tem cenário): **a Luz é forte e a Aparadora é normal** (o contrato as punha no fraco); **a Desforra, o Atar, o Escudo que Conta e a Guardiã são fracos** (o contrato punha a Desforra no normal e os outros três no forte), e **o Domínio é forte** (o contrato o punha no apelão). O DESENHO 12.3 registra a leitura; o Mestre confirma ou manda voltar (a volta é afinar a regra de cada um, e os números estão lá).
- **Onde vale:** cada efeito diz as peças em que cabe (a arma, a armadura, o escudo, o foco, o amuleto). No arco e na besta valem os de arma, menos o Fôlego, a Varredura e a Tempestade, que são de perto. O Devolve só pega quem golpeia de perto. O bicho não tem peça: o corpo dele não leva efeito.
- **Quem escolhe:** o dono, na forja, um evento por escolha (`oficio.py efeito ITEM CHAVE [cheio] [contra=TIPO]`; sem CHAVE, a lista do que cabe, com o número da categoria); a receita do jogador (`oficio.py receita arma gume,critico,certeira`; a Caçadora, `cacadora:bicho`) escolhe por ele nas obras que nascem com efeitos; a gente do mundo escolhe sozinha pelo papel (o guerreiro: Gume, Crítico, Certeira; o guarda: Couraça, Guarda, Devolve; o caçador: Caçadora contra o bicho, Gume, Sangria; o mago e o sacerdote: Chama, Foco Certeiro) ou, sem papel de luta, pelo jeito do ferreiro (7.16). O **Pesa** é defeito (não se escolhe); o `critico_19` e o `sangra` de antes também não (28.9), e o Crítico não entra na peça que já tem o `critico_19` (os dois são um efeito só: P5).

### 28.2 A pilha: o dano é uma conta só, no fim
- **P1.** dano = o de hoje (dado × 4 × valor da arma ÷ proteção × força) × (1 + PEÇAS) × (1 + TÉCNICA) × (1 + DOM) × ESTADOS × (1 − COURAÇA), para baixo uma vez. **PEÇAS:** o Gume e a Caçadora (contra o tipo dela), somados, até +100%; no feitiço, a Chama. **ESTADOS:** o alvo EXPOSTO ×1,5, quem bate AMOLECIDO ×0,75 (um de cada). **COURAÇA:** a do alvo, em curva, até 75%; no feitiço, a Guarda Mágica. A TÉCNICA (até +40%) e o DOM (até +60%) chegam nas fases 2 e 3.
- **O TETO DA PILHA:** o golpe com tudo o que é novo nunca tira mais que **7 vezes** o mesmo golpe pela regra de hoje, com os mesmos dados (no crítico, o crítico de hoje). O script corta e diz: "o teto da pilha segura o golpe".
- **P2. Os dados:** a arma rola o MAIOR entre o crítico (2 vezes), o golpe especial de hoje (o fecho) e o Golpe do Fim (4): nunca somam, nunca mais de 4. O crítico segue cortando a proteção pela metade.
- **P3. Os fixos novos:** acerto (a Certeira, a Desforra), Defesa (a Guarda do escudo), Firmeza (o amuleto), Conjuração (o Foco Certeiro) e coragem (a Coragem, metade da Robusta, o Escudo que Conta) somam **até +8 cada**; a resistência à carga, até +16. O de hoje fica fora (o corpo, a mão, o talento, o líder, a matilha, o benzido). As penas novas de Defesa no alvo não somam entre si: vale a pior.
- **P4. Em curva:** duas couraças somam 1 − (1 − a) × (1 − b) (duas de 25% cortam 44%); teto 75%. Ninguém é imune por efeito.
- **P5. O mesmo efeito de duas fontes vale o maior** (a Couraça de duas peças de armadura, o corpo e o elmo, não soma: vale a maior); efeitos diferentes do mesmo grupo somam (o Gume e a Caçadora). A Perfura e a mira na fresta são um efeito só: vale o maior, e a proteção nunca cai abaixo de um terço. **O salvamento de 1 PV é um só por dia**, venha de onde vier.
- **P6. O crítico** vale a melhor faixa entre as fontes, nunca melhor que 17/7 (a faixa é a face alta de um dado e o mínimo do outro: a de hoje, 20/11; o Crítico pela categoria, de 20/9 a 17/7; o Golpe do Fim, 17/11 e os dados 4 vezes).
- **P7.** Toda cura (a Vampira, a Regenera, a poção, o feitiço) cabe no teto do dia: metade do PV máximo (11.7).
- **P8. O golpe extra** (o Segundo Golpe, a Ceifadora, a Varredura, a Tempestade e o golpe livre de hoje) não puxa outro golpe extra e põe metade da carga (no mínimo 1).
- **P9.** O estado tem potência fixa, e o prazo soma até 3 rodadas (contando a de agora); o % nunca soma. **Aplicar de novo é numa rodada nova:** o mesmo estado, no mesmo alvo, soma prazo uma vez por rodada (somando a cada golpe, quem bate 3 ou 4 vezes no turno deixava o alvo exposto o tempo todo).

### 28.3 Os estados novos e os filetes de sangue
- **EXPOSTO:** leva +50% no dano de golpe e de feitiço; pelo Expõe, até o fim da rodada; pela Escancara, até o fim da seguinte. **AMOLECIDO:** faz −25% de dano, até o fim da rodada seguinte. Os dois não tiram ação e não têm calejo: o freio é a potência fixa e o "um de cada" da pilha.
- **ATADO** (o Atar, pela carga de mana): o nó de hoje (a Mana não volta; cada feitiço custa 1 a mais), 2 turnos. A carga de mana só enche numa luta de magia, em quem tem Mana (o golpe do Atar em quem não lança não diz nada nem calejeia).
- **SANGRANDO, EM FILETES.** O **filete da ferida** é o sangue de hoje (3.12: um quinto do golpe por 3 rodadas; 5 se grave ou se a arma tem a Sangria Comum), um só, o maior. **Só os efeitos abrem filetes a mais:** a Sangria da Incomum e da Rara abre um filete que se renova (o mesmo filete fica com o maior tanto e o maior prazo); a da Épica para cima, e a Brasa, abrem filetes que somam. **Até 3 filetes, contando o da ferida**; o quarto toma o lugar do mais fraco. Quem não tem vida não sangra (a Sangria não o pega), mas a Brasa queima; a água apaga o fogo, e o amparo da fé estanca todos, como hoje.
- **ATAR** (a ordem `atar [ALIADO]`): 1 ação, em si ou num aliado colado; corta o filete mais forte (o da Sangria da Lendária para cima não se ata: corta o próximo). Quem o jogador não comanda ata a si quando o sangue que se ata (a ferida e os filetes que se atam) tira 5% do PV por rodada e não há inimigo colado: o filete que não se ata não o faz parar para atar.

### 28.4 Os efeitos de NÚMERO (21)

| Efeito | Peça | Com | Inc | Rar | Épi | Úni | Len | Mít | Pri | O que faz |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gume (`gume`) | arma | 10% | 15% | 20% | 30% | 40% | 50% | 75% | 100% | dano a mais (PEÇAS) |
| Certeira (`certeira`) | arma | 1 | 2 | 2 | 3 | 4 | 5 | 6 | 8 | acerto a mais |
| Crítico (`critico`) | arma | 20/9 | 20/7 | 20/6 | 19/11 | 19/9 | 18/9 | 17/9 | 17/7 | a faixa do crítico (de hoje, 20/11) |
| Caçadora (`cacadora`) | arma | 10% | 15% | 20% | 30% | 40% | 50% | 75% | 100% | dano a mais contra o tipo escolhido na forja (bicho, morto, povo, gente, dragão); soma com o Gume |
| Vampira (`vampira`) | arma | 15% | 25% | 35% | 50% | 60% | 75% | 90% | 100% | cura essa parte do dano que tira (no teto do dia) |
| Sangria (`sangria`) | arma | a ferida, 5 r | 1/5 × 2 r | 1/5 × 3 r | 1/5 × 3 r, somam | 1/4 × 4 r, somam | 1/4 × 5 r, somam, não se ata | 1/3 × 5 r, idem | 1/3 × 6 r, idem | da Incomum para cima, cada golpe que fere abre um filete (a parte do golpe por rodada, as rodadas) |
| Aturdir (`aturdir`) | arma | — | 3 | 4 | 6 | 8 | 10 | 12 | 15 | carga de cabeça por golpe que fere (28.5) |
| Medo (`medo`) | arma | — | 17 | 18 | 20 | 22 | 24 | 26 | 29 | quem ela fere testa a coragem contra isso, uma vez por rodada, junto das outras fontes (28.6) |
| Segundo Golpe (`segundo_golpe`) | arma | 1 | 2 | 2 | 3 | 4 | 5 | 6 | 8 | vezes por luta em que o golpe que acerta dá outro, de graça, no mesmo alvo |
| Perfura (`perfura`) | arma | 0,9 | 0,8 | 0,67 | 0,6 | 0,55 | 0,45 | 0,4 | 0,35 | contra armadura de categoria maior que a arma, a proteção conta isso (nunca abaixo de 1/3); com a mira na fresta, vale o maior, e a escolha de mirar é a de hoje |
| Couraça (`couraca`) | armadura | 5% | 10% | 12% | 20% | 25% | 33% | 40% | 50% | dano de golpe recebido a menos (em curva; teto 75%) |
| Devolve (`devolve`) | armadura | 10% | 15% | 20% | 30% | 40% | 50% | 65% | 80% | essa parte do dano levado (o PV que o dono perdeu) volta em quem golpeia de perto |
| Regenera (`regenera`) | armadura | 1% | 2% | 3% | 4% | 5% | 6% | 7% | 8% | do PV máximo, no fim de cada rodada (no teto do dia) |
| Temível (`temivel`) | armadura, escudo | 20 | 22 | 24 | 26 | 29 | 31 | 33 | 35 | quem começa a luta contra o dono testa a coragem contra isso, na 1ª rodada |
| Robusta (`robusta`) | armadura | +3, fôlego +1 | +4, +2 | +6, +2 | +8, +3 | +10, +3 | +12, +4 | +14, +4 | +16, +5 | resistência à carga (metade na coragem) e fôlego máximo a mais |
| Guarda (`guarda`) | escudo | 1 | 2 | 2 | 3 | 4 | 5 | 6 | 8 | Defesa a mais (o escudo em uso) |
| Firmeza (`firmeza`) | amuleto | 1 | 2 | 2 | 3 | 4 | 5 | 6 | 8 | Firmeza a mais (contra o feitiço) |
| Coragem (`coragem`) | amuleto | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 8 | coragem a mais |
| Guarda Mágica (`guarda_magica`) | amuleto | 5% | 10% | 12% | 20% | 25% | 33% | 40% | 50% | dano de feitiço recebido a menos (em curva) |
| Chama (`chama`) | foco | 10% | 15% | 20% | 30% | 40% | 50% | 75% | 100% | dano de feitiço a mais |
| Foco Certeiro (`foco_certeiro`) | foco | 1 | 2 | 2 | 3 | 4 | 5 | 6 | 8 | Conjuração a mais |

**O que o efeito vale no nível do dono:** o `efeitos.py ver ITEM` (e a lista do `oficio.py efeito`) diz, peça por peça, "no seu nível, perto de +X pontos de vitória" (a tabela do banco por nível, 10, 20, 50 e 150: `tabelas_efeitos.PONTOS`; 28.11). No duelo de iguais de cada nível, tudo Raro, o banco **não** viu os % renderem menos no nível baixo (o D1 contava o Gume Incomum no nível 10 em +2,8; o banco mediu +8,4, e +5,8 no 50): a tabela diz o medido. No nível 150 a Perfura quase não vale (o robô de lá já mira a fresta), e a Vampira e a Regenera param no teto da cura do dia.

### 28.5 A carga, o calejo e a cabeça firme
- **A CARGA:** o Aturdir e o Atar **não rolam chance por golpe**. Cada golpe que tira PV soma a carga do efeito na **barra da família**, no alvo (cabeça: o Aturdir; mana: o Atar; pernas: o derrubar das técnicas, fase 2). Contra armadura de categoria maior que a arma, a carga entra pela metade; na parte nua, em dobro; no golpe extra, metade (no mínimo 1). Quando a barra chega à RESISTÊNCIA, o estado pega, a barra zera e o alvo ganha um calejo daquela família. **A mesa vê a barra do inimigo** ("carga de cabeça 6/10").
- **RESISTÊNCIA = 6 + bônus de Vigor ÷ 2 + 4 por calejo da família** (+4 de saída no chefe e no bicho grande; a Robusta soma, até +16). No nível 50 do banco, perto de 10. **O chefe**, entre a gente, é o de moral firme (o que as fontes novas de medo não tocam, 3.6) ou o das fases; o líder de um bando não é chefe por ser líder. O bicho grande é o grande e o enorme, e o bicho chefe da tabela. O +4 de saída vale só na resistência à carga, e não como calejo na Firmeza (o chefe com +4 na Firmeza contra o prender mudaria a luta de magia de hoje).
- **ATORDOADO pela carga:** perde o turno seguinte inteiro e fica ABERTO (−4 na Defesa) até o fim da rodada seguinte; a luta para (quem o jogador comanda). A ferida na cabeça segue atordoando 1 ação (grave, 2), como hoje; numa luta em que alguém traz carga de cabeça, a grave conta como turno perdido.
- **Os freios contra a cadeia:** a carga tira o turno uma vez e zera; **a cabeça firme** (do atordoar até o fim do segundo turno em que o alvo volta a agir, nada soma carga de cabeça e nada lhe tira o turno pela cabeça); o calejo; o chefe começa com +4; e **ninguém perde mais de 1 turno em cada 3 seguidos** (a barra que enche quando não pode pegar fica cheia, sem calejo, e atordoa no próximo golpe que puder; a mesa diz). A cabeça firme só existe numa luta com carga de cabeça: a luta sem nada novo segue a de hoje.
- **O calejo por família:** o controle de arma que pega (a carga cheia, e o Derruba de hoje) dá +4 na resistência daquela família e +4 na Firmeza contra o feitiço da mesma família (prender e raízes: pernas; o nó: mana); o feitiço de controle que pega dá o calejo de hoje (+4 na Firmeza) e +4 na resistência à carga da família dele. Os +4 na Firmeza dos dois caminhos não somam: vale o maior. Família diferente não calejeia.

### 28.6 A escada do medo (a única mudança que toca toda luta de gente)

| Degrau | O que faz | Como se chega |
| --- | --- | --- |
| firme | nada | — |
| ABALADO (o "fraqueja" de 3.14) | −2 no acerto, até o fim da luta | firme, falhar a coragem por menos de 10 |
| ACUADO (novo) | −4 no acerto (no lugar do −2); não avança: só segura (bate em quem está ao alcance), guarda, toma fôlego ou recua | abalado, falhar por menos de 5 |
| QUEBRA (a de hoje) | foge ou se rende | firme e falhar por 10 ou mais; abalado e falhar por 5 ou mais; acuado e falhar |

- O acuado desce a abalado depois de 2 rodadas sem susto novo. **Quem o jogador comanda para no abalado** (nunca fica acuado), e a luta para e pergunta, uma vez só: já abalado, ele não testa mais as fontes novas naquela luta. Quem passa a ser comandado sai do acuado. **O bicho que falha foge**, como hoje.
- **As fontes novas de medo** (o Medo da arma, em quem ela tirou PV na rodada, e o Temível, na 1ª rodada) **testam juntas: um teste por alvo por rodada, no fim dela**, contra a maior CD, +1 por fonte a mais (até +2). Contra moral firme (o chefe) não agem; o sem vida não sente medo. **O calejo de ânimo:** cada degrau que uma fonte nova faz pegar dá +4 na coragem contra as fontes novas, até o fim da luta. Os sustos de hoje (o líder que cai, a metade que cai, o golpe terrível, a ferida grave, o pavor do bicho, o feitiço de medo) seguem como hoje, à parte, e descem a mesma escada.
- **O Escudo que Conta** (a ordem `animar`, 1 ação, uma vez por luta): os aliados a 2 casas descem um degrau (o acuado a abalado, o abalado a firme) e ganham +2 na coragem até o fim da luta.

### 28.7 Os efeitos de REGRA (26)

| Efeito | Força (porta) | Peça | O que faz |
| --- | --- | --- | --- |
| Leve (`leve`) | fraco (da Comum) | arma, armadura, escudo, foco | pede 20 a menos de atributo |
| Pesa (`pesa`) | fraco (da Comum) | arma, armadura, escudo, foco | pede 20 a mais de atributo (é defeito: não se escolhe) |
| Não Quebra (`nao_quebra`) | fraco (da Comum) | todas | não perde durabilidade |
| Derruba (`derruba`) | fraco (da Comum) | arma | uma vez por luta, o golpe que fere derruba (6.5: não quem é maior que quem bate), e dá o calejo de pernas |
| Firme (`firme`) | fraco (da Comum) | armadura, escudo | o dono não é derrubado |
| Luz (`luz`) | **forte (da Épica)**: o banco (+12,1) | todas | o escuro não pesa no golpe do dono (no tiro, metade): tirar o −4 do escuro vale uma Certeira +4 |
| Fio Manso (`fio_manso`) | fraco (da Comum) | arma | o golpe que mataria quem já estava abaixo de 1/4 do PV o deixa caído, vivo (para fazer preso) |
| Arrancada (`arrancada`) | fraco (da Comum) | arma, armadura | uma ação a mais na primeira rodada |
| Aparadora (`aparadora`) | **normal (da Incomum)**: o banco (+9,8) | escudo, espada, montante | quem tem o golpe aparado pelo dono perde 1 de fôlego |
| Expõe (`expoe`) | normal (da Incomum) | arma | o golpe que fere deixa o alvo exposto até o fim da rodada |
| Ponta Certa (`ponta_certa`) | normal (da Incomum) | arma | uma vez por luta, o golpe que errou por 5 ou menos acerta |
| Desforra (`desforra`) | **fraco (da Comum)**: o banco (+3,4) | arma | ferido por alguém, +2 no acerto contra ele até o fim do turno seguinte |
| Escancara (`escancara`) | forte (da Épica) | arma | o golpe que fere deixa o alvo exposto até o fim da rodada seguinte |
| Amolece (`amolece`) | forte (da Épica) | arma | o golpe que fere deixa o alvo amolecido até o fim da rodada seguinte |
| Fôlego (`folego`) | forte (da Épica) | arma pesada (machado, martelo, montante, alabarda, malho) | o golpe custa 1 de fôlego a menos |
| Ceifadora (`ceifadora`) | forte (da Épica) | arma | quem derruba (caído ou morto) um inimigo golpeia de graça outro que alcança |
| Varredura (`varredura`) | forte (da Épica) | arma de corte ou impacto, de perto | cada golpe que acerta pega também outro inimigo colado, com metade do dano (rola o acerto dele) |
| Brasa (`brasa`) | forte (da Épica) | arma | cada golpe que fere abre um filete de fogo (1/5 do golpe por 3 rodadas; os de fogo somam) |
| Atar (`atar`) | **fraco (da Comum)**: o banco (+3,2, o clérigo contra o mago) | arma | carga de mana 4 por golpe que fere, em quem tem Mana: cheia, o alvo fica atado 2 turnos |
| Refletora (`refletora`) | forte (da Épica) | escudo | uma vez por luta, o feitiço contra o dono volta em quem lançou (rola de novo, contra a defesa dele; o dano devolvido leva a Chama de quem lançou) |
| Escudo que Conta (`escudo_que_conta`) | **fraco (da Comum)**: o banco (−0,5) | escudo | uma vez por luta, `animar` (28.6) |
| Guardiã (`guardia`) | **fraco (da Comum)**: o banco (+2,3) | escudo | guardar um aliado colado não gasta a reação, uma vez por rodada |
| Golpe do Fim (`golpe_do_fim`) | apelão (da Lendária) | arma | o crítico é 17/11 e rola os dados 4 vezes, não 2 |
| Tempestade (`tempestade`) | apelão (da Lendária) | arma de corte ou impacto, de perto | cada golpe que acerta pega também outro inimigo colado, com o dano inteiro |
| Imortal (`imortal`) | apelão (da Lendária) | armadura, amuleto | uma vez por dia, o dono fica com 1 PV em vez de cair (a luta para e diz; o uso gasto volta ao estado) |
| Domínio (`dominio`) | **forte (da Épica)**: o banco (+11,3) | foco | uma vez por luta, um feitiço que o dono sabe sai sem Mana, sem ser longo, com os dados rolados duas vezes (`lancar FEITICO ... dominio`) |

### 28.8 A sintonia e os freios do apelão
- **Um apelão de regra por peça** (o gravador recusa o segundo). **Só um apelão de regra fica acordado por pessoa**, e **a peça dele ocupa 2 lugares na sintonia** (2.9): é a primeira peça de apelão, na ordem da sintonia (a de categoria maior; no empate, a arma, a segunda arma, o escudo, as armaduras, o foco, o amuleto), que cabe com os 2 lugares. **A outra peça de apelão tem o apelão dormindo, só ele, e ocupa 1 lugar**, como toda peça alta: o resto dela vale. (Com Vontade 60, a arma Lendária de Golpe do Fim e a armadura Lendária de Imortal e Couraça ficam as duas acordadas, a Couraça valendo e o Imortal dormindo, como com Vontade 100.) A ficha e as peças à mesa dizem o apelão que dorme.
- **O escudo só vale com a arma de uma mão em uso** (a Guarda, a Refletora, a Guardiã, o Escudo que Conta, o Temível do escudo): com a arma de duas mãos, o escudo vestido não guarda, como no aparo de hoje.
- O Imortal é um salvamento por dia (P5): a ficha do dia seguinte o devolve; gasto, o evento da luta grava o dia (`["item", ID, "efeito", "gasta", "imortal"]`).
- As peças do mundo (o tesouro, a loja, o rival) com efeito chegam na fase 5; até lá, só a forja dá efeito de luta.

### 28.9 A transição: o que muda na peça de antes, e o evento de entrada
- O **`devolve N`** fixo vira o **Devolve** (o % da categoria); o **`sangra`** vira a **Sangria Comum** (a ferida sangra 5 rodadas, como antes): na peça Comum, a chave nova `sangria` (que é isso mesmo); **na peça acima da Comum o `sangra` fica** (a chave `sangria` ali daria a Sangria da categoria, filetes mais fortes que o de antes), como o **`critico_19`** (19/11), que **fica na peça que já o tem** (a resposta 2a do jogador: o Martelo Incomum de Ferord); o **`derruba`** segue, e agora calejeia as pernas.
- **Nenhuma peça nova ganha um efeito de antes**, antes ou depois da entrada (o gravador recusa o `critico_19` e o `sangra` em `item nasce` e em `efeito junta`: a obra-prima não dá mais o 19). Até o evento de entrada, o gravador aceita na peça que já os tem as chaves e os valores que ele converte (o `devolve N`, o `sangra` da Comum), e o save de hoje carrega e valida sem mudar.
- **O evento de entrada da fase:** `python3 estado.py entrada 1b`, uma vez, no mesmo commit da fase. Ele grava o marco e converte, num evento só, o `devolve N` e o `sangra` das peças Comuns do mundo (o `critico_19` e o `sangra` acima da Comum ficam). No save de hoje não há peça com `devolve` nem `sangra`: o evento só grava o marco. Depois dele, o `devolve N` e o `sangra` da Comum também são recusados.

### 28.10 Os comandos
```
python3 efeitos.py ver ITEM [nivel=N]            os efeitos da peça, com o número da categoria que ela rende, a força, o cheio, o usado no dia e "no seu nível, perto de +X"
python3 efeitos.py lista [TIPO] [CATEGORIA]      o catálogo de luta (TIPO: arma, armadura, escudo, foco, amuleto), com os números de cada categoria
python3 oficio.py efeito ITEM [CHAVE|auto] [cheio] [emprestado] [perde] [contra=TIPO]      a escolha do efeito na peça de luta (7.16); a Caçadora pede o tipo
python3 oficio.py receita arma gume,critico,certeira  ·  receita armadura couraca,robusta  ·  receita arma cacadora:bicho,gume      a receita do jogador
python3 estado.py entrada 1b                     o evento de entrada da fase (28.9), uma vez
python3 provas.py 2000 efeitos                   só o banco da fase 1b (B0, EF1 a EF8, B3); `provas.py 2000 efeitos tabela`: a tabela por nível (28.11)
```
Na luta, as ordens novas: `atar [ALIADO]` (28.3), `animar` (28.6) e `lancar FEITICO ... dominio` (28.7). O quadro mostra a barra de carga de cada família, os filetes, o exposto, o amolecido, o atordoado e o acuado (e, na rodada 0, ninguém exposto: os prazos nascem vencidos). **O número à mesa é o da categoria que a peça rende para o dono** (o `ato.py pecas` e o `efeitos.py ver` leem a ficha dele): a sob medida de outro rende uma abaixo; a que dorme na sintonia diz "DORME na sintonia (os efeitos dormem)"; o apelão de regra que não é o acordado diz que dorme (a linha da ficha também: "O APELÃO DORME"). A janela do item (`itens.py ver`) mostra a peça em si, com o número da categoria dela.

### 28.11 O banco da fase 1b
`python3 provas.py 2000 efeitos` (as 66 metas; 2.000 lutas por linha e 20.000 no modo longo, como no contrato; no `provas.py 600` inteiro, as mesmas 66, também com 2.000). **65 de 66 passam: a que não passa é a linha da Escancara emprestada da EF3, na borda (73,95% contra os 74 da meta), e espera a decisão do Mestre (DESENHO 12.3).** O padrão: o duelo de iguais do nível 50, tudo Raro, perto, espelhado; a folga de 1 ponto nas bordas.

- **B0 A luta de sempre:** 666 lutas ao acaso sem nada novo (gente, bichos e magia), no motor de antes (o da fase 1a) e no de agora, com a escada do medo desligada: **666 de 666 iguais, linha por linha.** Com a escada ligada, as metas de antes passam (o capítulo 4, o 6.14 e o 11.13 andaram alguns pontos; a DR2 do dragão jovem da serra saía da faixa, 76%, e volta com o pavor do jovem 29: 20.3). As metas de semente fixa da etapa 4b (o B2 do `provas_4b.py` e o CO2 do `provas_povos.py`) rodam, como o B0, com a escada desligada.
- **EF1 A régua dos números** (cada efeito nas 8 categorias, no cenário dele; * = remedida no modo longo): nenhuma coluna acima do teto da faixa (5 · 10 · 10 · 20 · 20 · 40 · 40 · 40, com a folga), nenhuma coluna menor que a da esquerda (com a folga).

| Efeito (cenário) | Com | Inc | Rar | Épi | Úni | Len | Mít | Pri |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gume (duelo) | +4,9 | +5,8 | +7,5 | +13,7 | +18,0 | +20,5 | +26,8 | +31,2 |
| Certeira (duelo) | +3,2 | +7,8 | +7,8 | +10,8 | +13,5 | +18,2 | +20,4 | +24,2 |
| Crítico (duelo) | +3,9 | +5,0 | +5,0 | +14,1 | +16,5 | +22,8 | +29,2 | +34,3 |
| Caçadora (duelo) | +4,6 | +7,5 | +8,2 | +14,1 | +18,2 | +21,0 | +26,4 | +32,3 |
| Vampira (duelo) | +3,2 | +4,8 | +6,0 | +11,3 | +12,2* | +13,5* | +14,1* | +13,7 |
| Sangria (duelo) | +1,7 | +7,3 | +6,4 | +13,1 | +13,3 | +14,1 | +18,2 | +18,1 |
| Aturdir (duelo) | — | +6,5 | +7,4 | +10,1 | +11,4 | +16,0 | +16,0 | +18,2 |
| Medo (duelo) | — | +3,0* | +4,1* | +6,3 | +9,2 | +15,6 | +19,6 | +28,6 |
| Segundo Golpe (duelo) | +2,0 | +6,1 | +6,1 | +10,2 | +13,3 | +15,8 | +17,9 | +17,2 |
| Perfura (acima) | +1,6 | +3,4 | +5,6 | +11,1 | +13,5 | +23,2 | +30,1 | +35,4 |
| Couraça (duelo) | +2,9 | +5,0 | +6,2 | +12,1 | +15,0 | +19,5 | +27,2 | +34,7 |
| Devolve (duelo) | +4,9 | +7,8 | +9,5 | +13,3 | +16,1 | +22,5 | +30,6 | +36,3 |
| Regenera (duelo) | +2,1 | +5,4 | +6,9 | +8,5 | +10,8 | +12,1 | +12,9 | +13,7 |
| Temível (duelo) | +5,5 | +5,5 | +8,5 | +10,7 | +13,5 | +17,5 | +22,0 | +24,2 |
| Robusta (carga) | +1,2 | +2,6 | +4,0* | +5,1* | +6,8* | +7,1* | +6,3 | +8,7 |
| Guarda (duelo) | +4,0 | +6,6 | +6,6 | +8,1 | +11,5 | +14,3 | +16,9 | +21,0 |
| Firmeza (magia) | +2,6 | +4,6 | +4,6 | +5,0 | +7,6 | +10,2 | +13,3 | +17,5 |
| Coragem (medo) | +1,3 | +2,4 | +5,2 | +5,4 | +11,2 | +14,2 | +16,7 | +21,1 |
| Guarda Mágica (magia) | +2,2 | +3,0 | +3,9 | +7,9 | +11,8 | +18,0 | +21,9 | +29,3 |
| Chama (magia) | +5,1 | +5,6 | +5,5 | +8,7 | +12,7 | +14,0 | +17,7 | +21,0 |
| Foco Certeiro (magia) | +5,8 | +9,5 | +9,5 | +11,7 | +14,9 | +18,6 | +19,8 | +25,0 |

  O cenário: a Perfura contra a armadura uma categoria acima; os de foco e de amuleto no mago contra mago; a Robusta contra a carga 6 (o Aturdir Épico, a medida do contrato; contra o Aturdir da mesma categoria a linha descia de verdade); a Coragem contra o Medo da mesma categoria. A Vampira e a Regenera param perto de +14: o teto da cura do dia as segura. **A Perfura não muda a escolha de mirar a fresta** (a de hoje): com a escolha refeita por ela, o robô deixava de mirar no nível 150 e a Perfura Comum tirava 15 pontos de quem a tinha.
- **EF2 A régua das regras** (do piso ao teto da força, com a folga, em todo efeito que tem cenário, seja ele medido (m), de conta (c) ou de desenho (d) no contrato; fora da faixa, o modo longo antes de reprovar): Derruba +4,2 (o contrato: +3,2) · Firme +5,9 · Arrancada +2,4 (+2,7) · **Luz +12,1 no escuro: forte, da Épica** · **Aparadora +9,8 no duelo de escudo: normal, da Incomum** · Expõe +7,6 (+7,1) · Ponta Certa +4,6 (+5,1) · **Desforra +3,4: fraco, da Comum** (o contrato contava +5, no normal) · Escancara +17,2 (+15,5) · Amolece +13,1 (+11,5) · Fôlego +11,5 no martelo (+13,3) · Ceifadora +17,6 no um contra dez (+15,8) · Varredura +17,7 no um contra dez (+14,6) · Brasa +10,1 (+14,5) · **Atar +3,2 (o clérigo de maça contra o mago): fraco, da Comum** · Refletora +20,0 (contra a maga) · **Escudo que Conta −0,5 e Guardiã +2,3 (no 3 contra 3): fracos, da Comum** · Golpe do Fim +35,2 (+35,2) · Tempestade +26,7 no um contra dez (+20,6) · **Domínio +11,3 (o mago contra o mago): forte, da Épica** · Imortal +4,0 (compra a vida, não a vitória). O Leve, o Pesa, o Não Quebra e o Fio Manso não têm vitória a medir. **A força de cada um é a que o banco mede, nos dois sentidos** (28.1; DESENHO 12.3, com o que daria a outra saída: a regra afinada na porta do contrato).
- **EF3 A peça magra de cima** (a arma uma acima, sem efeito, contra a de baixo com efeitos, a mesma gente): contra a Rara de 4 cheios, a Épica vence 79,9% (com a Vampira) e 81,0% (com o Medo); **contra a Rara de 3 cheios e a Escancara do degrau emprestado, 73,95% no modo longo (a meta, 75 com a folga, pede 74; o contrato mediu 74,7 e a chamou "na borda"; com outras sementes, na revisão, 73,76 e 74,04): não passa por cinco centésimos, e espera o Mestre (DESENHO 12.3: o degrau emprestado só em peça de até 3 efeitos, ou a borda aceita)** · o teto inteiro (6 cheios, os mais fortes): 67,2%; com o Gume de +40% do vidro, 63,1% (espelhada, como as outras linhas) · o degrau emprestado em peça de 6: recusado · os quatro pares: a Rara magra × a Incomum de 4 (2 cheios) 86,6%, a Épica × a Rara cheia 79,9%, a Única × a Épica cheia 70,0%, a Lendária × a Única cheia 59,5% (no modo longo; a meta pede 59) · o conjunto uma acima contra a arma de 4 cheios: 98,9%. (À parte, sem meta: a Lendária magra contra a Única com os cinco mais fortes, Gume, Certeira, Crítico, Medo e Aturdir cheios: 40,2%.)
- **EF4 A pilha:** 10.000 golpes com as piores combinações: o pior, ×7,00 do golpe de hoje (o teto cortou 254 golpes); os dados no máximo 4 vezes; a couraça no máximo 50%; o crítico no máximo 24% (17/7); os fixos empilhados no teto (acerto, Defesa e coragem +8; a resistência +16).
- **EF5 O atordoar não trava:** nenhuma janela de 3 turnos com 2 perdidos (a carga 15 contra Vigor 50: 2.553 janelas, 31% dos turnos perdidos; o chefe: 5.491, 26%; o 3 contra 3: 8.041, 24%; com a ferida grave na cabeça: 75, 33%). O 3 contra 3 remedido: a carga 4 dá +18,8 e a 6, +22,0 (o contrato: +18,0 e +21,8).
- **EF6 O calejo:** os golpes que tiram PV até o 1º atordoar e entre o 1º e o 2º, com a cabeça firme: 3,0 e 5,9 (×1,96; a meta: 1,4; 234 de 10.000 lutas chegam ao 2º); só os que enchem a barra (o calejo sozinho), 3 e 4 (×1,33: com a carga 4, o golpe é inteiro; o "40% mais" vale na carga); a resistência 10, 14, 18. **O calejo por família na Firmeza:** o de pernas dá +4 contra o prender e as raízes e nada contra o nó; o de mana, +4 contra o nó; com o calejo de hoje, vale o maior.
- **EF7 A escada do medo:** o módulo 8, 40% em 3.000 lutas (a meta: 30% ou mais; o contrato mediu 39%, e antes da escada 52%) · quem o jogador comanda contra o Medo 29: 0 fugas e 0 rendições em 1.000 lutas, a luta para uma vez só (827 paradas) · a Coragem da mesma categoria corta o Medo: o Raro de +3,4 para −0,6, o Único de +9,6 para +2,4, o Lendário de +13,2 para +2,2, o Primordial de +26,6 para +8,7 · o pior acúmulo de uma build Rara (o Temível 24 e o Medo 20 cheio; o Brado e os trunfos são da fase 2) contra Vontade 50: 20% de quebra em 4 rodadas (a meta: até 60%).
- **EF8 Os freios do apelão:** com dois apelões, só o da melhor peça acorda (o Imortal da armadura dorme, o resto dela vale); a peça do apelão acordado ocupa 2 lugares (Vontade 50: ela e mais nenhuma Épica), e a outra peça de apelão, 1 (Vontade 60: as duas Lendárias acordadas, a Couraça valendo, o Imortal dormindo); o Imortal salva uma vez por dia, venha da armadura ou do amuleto, e salva de novo no outro dia (no mundo de prova, pela luta que volta ao estado).
- **B3 O item decide:** o conjunto Raro com tudo cheio (a arma com Gume, Certeira, Crítico e Medo; a armadura com Couraça, Devolve, Regenera e Robusta; o escudo com Guarda e Temível) contra o conjunto uma acima sem nada: o de cima vence 90,1% (a meta: 60%); contra o DUAS acima, 99,2% (85%). **O Devolve conta o dano levado** (o PV que o dono perdeu): sem isso, o golpe enorme na cabeça sem elmo voltava inteiro em quem bateu, e o de cima vencia só 61% e 78%.
- **A tabela por nível** (`tabelas_efeitos.PONTOS`, o "no seu nível, perto de +X" do `efeitos.py ver`): `python3 provas.py 2000 efeitos tabela` (cada efeito de número, nos níveis 10, 20, 50 e 150, no cenário do EF1), alisada (a linha não desce de uma categoria para a de cima, e não tem negativo). No nível 150 a Perfura quase não vale (o robô já mira a fresta).
- **O estresse** (`python3 estresse.py 1500`): as lutas ao acaso com efeitos ao acaso conferem os invariantes da pilha e da carga (o dano nunca acima de 7 vezes o de hoje, os dados no máximo 4 vezes, a couraça até 75%, os fixos até +8, a barra abaixo da resistência, ninguém com 2 turnos perdidos em 3, até 3 filetes, os prazos até 3 rodadas, o acuado só em quem está abalado e nunca em quem o jogador comanda, a cura do dia no teto).

## 29. As habilidades (a parte 2, fase 2)

O contrato é o `projeto/etapa_efeitos/DESENHO.md` (seção 6; o detalhe, `projeto/etapa_efeitos/desenho/D3_habilidades.md`; as leituras da construção, 12.4). Os números moram no `tabelas_habilidades.py` (nenhum número de habilidade fora dele); o `habilidade.py` faz o resto (a luta, o grau, as origens, a mesa). **A luta sem habilidade é a de antes, dado por dado** (o B0 da fase confere: as mesmas lutas no motor da 1b e no de agora, iguais linha por linha).

### 29.1 O que é uma habilidade
Um jeito de fazer, com nome, que muda um número ou uma regra quando a pessoa age. Cada uma tem:

| Traço | Os valores |
| --- | --- |
| campo | batalhar (16, as 24 Artes: 29.11, e as 19 técnicas dos ofícios: 42) · curar (7) · convencer (7) · trabalhar (10) · copiar (4) · mover (5) · lançar (3): **52, as 24 Artes e as 19 técnicas** |
| tipo | ativa (uma ordem) · passiva (vale sempre) · reação (gasta a reação, sozinha) · postura (a palavra do fim da ordem: `bigorna`) · acesa (a Roda, a Sanha, o Rito de Veia) · declarada (o Tranco, o Corte Fundo, a Rasteira) · de cargas (os Trunfos) · **arte** (a magia do guerreiro: 29.11) |
| ritmo | de mão (quantas vezes quiser, pagando) · de luta (N por luta) · de dia (uma por dia; não acumula) · de cena |
| custo | fôlego · Mana · vida (PV que nada reduz) · cargas · cansaço depois · Defesa ou acerto enquanto dura |
| caminho | um dos 17: a mão nele segura o grau (as de arma, a maior mão de arma; as de lançar, a melhor tradição) |
| teto | a força no Grão-Mestre (fraco, normal, forte, apelão) |
| origem | de onde veio: diz até que grau sobe (29.6) |

- **As vagas:** **as do nível** (4 no começo, e as da faixa: 37.2; as de classe não ocupam vaga); a que passa delas pede esquecer uma (`habilidade.py esquece CHAVE`), e as marcas dela se perdem. (com a variedade: as passivas de regra e os combinados têm vaga própria, e as ativas de fora se escolhem em "o que levo", cap. 50)
- **Uma acesa por vez:** acender outra apaga a primeira (na Sanha não se dança). **Uma de cargas por luta** (os Trunfos).
- **A pilha:** o dano a mais vai ao grupo **TÉCNICA** (até +40%; 28.3); o acerto, a Defesa e a coragem, ao teto de **+8** de tudo o que é novo (P3); o fecho fundo multiplica os dados da arma (o maior entre ele, o crítico e o Golpe do Fim, nunca mais de 4); o **dado somado** (o trunfo no dano, o Rito de Veia) entra uma vez e não dobra no crítico; e tudo dentro do teto da pilha (×7).
- O catálogo inteiro, grau a grau: `python3 habilidade.py ver` (a lista) e `python3 habilidade.py ver CHAVE` (uma habilidade: o que faz, os números por grau, a medida; o vizinho que descia por acaso vira a média: nenhuma técnica piora de um grau ao outro).

### 29.2 O grau pelo uso

| Grau | Marcas | Desconto da marca | A mão que segura o grau | O feito | A força que cabe |
| --- | --- | --- | --- | --- | --- |
| Iniciante | 0 | 0 | — | — | até o fraco (5) |
| Aprendiz | 10 | 0 | — | — | até o normal (10) |
| Adepto | 30 | 1 | — | — | até o normal (10) |
| Perito | 80 | 1 | Iniciante no caminho | — | até o forte (20) |
| Mestre | 200 | 2 | Treinado | vencer com ela uma cena de dureza 5 | até o forte (20) |
| Grão-Mestre | 500 | 2 | Mestre | um segundo feito, diante de alguém com nome | até o teto dela |

- **A marca da cena** (uma por cena, de 0 a 6): **dureza + 1** (se a habilidade agiu 3 vezes ou mais na cena, ou se a de luta ou de dia venceu a cena) **− o desconto do grau**. A **dureza** (1 a 5) é a chance de dar errado, que o script já sabe antes do dado: menos de 10% · 10 a 29% · 30 a 54% · 55 a 79% · 80% ou mais. Na luta, a conta rápida ao abrir (`S['dureza']`: entre iguais, 3); na obra, sair abaixo da categoria da obra ou perder; na fala, falhar o pedido; no tratamento, a ferida leve 2 e a grave 3.
- **A cena** é a luta (a marca volta ao estado com ela, no evento "luta"), a obra que remata, a conversa (os pedidos no mesmo lugar no dia), o tratamento do dia.
- **Os sete freios:** (1) só conta o uso com risco (o treino na vila marca maestria, não habilidade); (2) uma marca por cena; (3) o desconto pelo próprio grau; (4) a dureza 1 dá marca só até o Adepto; (5) **um grau por dia**; (6) a mão segura o grau, e Mestre e Grão-Mestre pedem o feito (a mesa diz "tem as marcas para Mestre; falta o feito"); (7) o talento apressa e tranca: as marcas que o grau pede vezes o talento do caminho (o Prodígio, a metade; o Negado, o dobro), e o Negado para no Adepto, o Lerdo no Mestre. Para o personagem humano (com o povo escrito), as marcas que o grau lhe pede são as de sempre ÷ 1,25 (10 viram 8: 19.1).
- **O feito** (o do Mestre e o do Grão-Mestre) entra sozinho quando a pessoa **vence com a habilidade uma cena de dureza 5** — a luta, a obra que remata (sair na categoria, com 80% ou mais de chance de errar) ou a conversa (ganhar o pedido com 80% ou mais de chance de falhar) — **e já tem as marcas do grau que ele abre** (o primeiro, as do Mestre; o segundo, as do Grão-Mestre, contando as desta cena). O segundo pede **alguém com nome diante** (na luta, do outro lado; na obra, um rival ou um mestre de forja com nome olhando; na fala, quem ouve) e **vira notícia**. O tratamento não chega à dureza 5 (a ferida leve 2, a grave 3): ali o feito é do Mestre, por evento ("mestre": `['pessoa', id, 'hab.CHAVE', 'feito', {dia, como}]`).
- **A subida** sai no fim do ato que deu a marca (a luta, a obra, a fala, o tratar), num evento "habilidade", e aparece na saída: "★ A RODA DO MALHO SOBE: Adepto → Perito (teto 4 batidas; abre o ABRIR)". `habilidade.py sobe` confere à mão. A subida da gente do mundo vai só ao SÓ O MESTRE (as notas do turno). O grau é conferido em todo evento, o do Mestre também (as marcas, a mão, o feito, o teto da origem e do talento): o Mestre que quer pôr um grau escreve, no mesmo evento, as marcas e o feito que ele pede.
- **O ritmo** (o banco, HB5; sem as portas da mão e do feito): quem luta 3 vezes por semana chega a Aprendiz perto do dia 7, Adepto no 20, Perito no 62, Mestre no 166, Grão-Mestre perto do 579; quem luta uma vez por semana, 18, 57, 177, 492, 1.734.

### 29.3 A pilha da cena ("toda vez que usa, dá mais")
O grau sobe para sempre (29.2), e a pilha sobe dentro da cena: **o grau é o teto da pilha**.

| Habilidade | A pilha cresce com | Cada ponto dá | Teto (I·Ap·Ad·P·M·GM) | Quebra | O preço |
| --- | --- | --- | --- | --- | --- |
| RODA DO MALHO | cada golpe da Roda, acerte ou não (o aparado também é batida) | +5% de dano; a cada 2, +1 no acerto | 2·3·3·4·5·6 batidas | o golpe que fere quem dança tira 1 batida; dois 1, ou outra ação que não golpear ou tomar fôlego, zera | o fôlego do martelo |
| SANHA | 1 no começo de cada turno; 1 por golpe que tira PV, dado ou levado | +5% de dano; a cada 2, +1 no acerto | 2·3·4·5·6·8 | a rodada sem sangue perde metade; tomar fôlego (ou recuar) apaga (só a ação que acontece: a ação a mais que o freio do esforço larga não apaga nada) | −1 na Defesa (também contra o feitiço); no fim, +1 de cansaço a cada 2 pontos |
| MÃO QUE ESTANCA | cada atadura seguida na luta | a atadura cura 4% do PV máximo, +3% por ponto (no teto do dia) | 1·1·2·2·3·4 | uma rodada sem atar | a ação |
| MÃO QUE ESQUENTA | cada paciente tratado no dia | +½ dia de repouso no próximo | 1·1·2·2·3·4 | um bloco sem tratar | +1 de cansaço a cada 2 tratados |
| O FIO DA CONVERSA | cada pedido ganho no mesmo lugar no dia | +2 no próximo; com 3 fios, o pedido vale um degrau acima sem subir a CD | 1·1·2·2·3·3 | falhou, o fio rompe e quem ouviu lembra (−1) | no 3º fio, −1 na opinião de quem ouve |
| O MALHO QUENTE | cada bloco seguido na mesma obra, no dia | a obra que fecha quente ganha prumo igual a metade do calor | 2·2·3·4·5·6 | outro ato no meio, ou a noite | +1 de cansaço a cada 2 de calor |
| A CORRENTE | cada feitiço seguido | +1 na Conjuração (no teto de +8) e +5% de dano de feitiço | 2·3·3·4·5·6 | golpear, andar ou ser atordoado zera | — |

### 29.4 A luta
**Só numa luta em que alguém traz habilidade** a luta usa os ganchos (`S['hab']`), como a magia.
- **A ordem** (só de quem o jogador comanda; conferida inteira antes de qualquer dado, e a recusada não deixa nada pela metade; a errada é recusada com a frase: a habilidade que não tem, a arma errada, a de luta gasta, os trunfos acabados ou que não abrem, a Mana que não paga, a Sanha — acesa ou armada — com a postura defensiva ou a bigorna):
  - `Nome: fazer roda [em ALVO] [fecho=fundo|tranco] [sempre] [postura]`: acende a Roda (a arma de peso, ou a peça do legado dela); cada golpe dela é uma batida. A acesa vale até apagar (o `sempre` não muda nada nela); refazer a ordem com a Roda acesa só troca o fecho: as batidas ficam, e a entrada quente do Mestre é a da primeira batida da luta. `Nome: fazer fecho`: a próxima batida é o fecho (com 3 ou mais; sem a ordem, sai sozinho aos 4, ou no teto se ele é menor).
  - `Nome: fazer sanha`: arma a Sanha, que acende sem ação no primeiro golpe que tira PV de alguém ao alcance (o golpe dela, o que ela leva, o de um colado).
  - `Nome: fazer tranco|corte|rasteira [em ALVO] [sempre]`: o primeiro golpe de cada turno (no alvo dito) é o da técnica; sem `sempre`, uma vez.
  - `Nome: fazer brado` · `fazer rito` · `fazer mira` · `fazer ferro [ALIADO]` · `fazer sopro ALIADO` (as de uma ação: sem `sempre`, uma vez, e volta a ordem de antes; com `sempre`, até acabar o que paga — a Mira Firme mira e atira, mira e atira; o Ferro em Brasa estanca quando há sangue) · `fazer varrida [sempre]`.
  - `Nome: fazer voto [sempre]`: o Golpe de Voto de quem o jogador comanda só gasta a Mana com a ordem (no próximo acerto, ou em todos), e o registro diz quanto ele somou; `sem voto` desliga (o robô o usa sozinho).
  - `Nome: atar CAÍDO`: a Mão que Estanca do Mestre em diante ata o caído colado: ele fica firme (não rola mais a morte); no Grão-Mestre, uma vez por luta, ele levanta com 10% do PV (no teto do dia).
  - `Nome: trunfo=USO [se CONDIÇÃO[, senão USO]]` (os usos: dano, rasteira do Iniciante, corte do Adepto, tranco do Perito, ameaça do Mestre, nao; as condições: `carga>=N` (a barra de cabeça do alvo), `pernas>=N`, `abalado`, `metade`): o script resolve, um por turno, no primeiro golpe que acerta e cumpre a condição. **O trunfo nunca para a luta** (só "os trunfos acabaram"). Sem dizer, no dano.
  - `Nome: fazer PALAVRA ...` da habilidade única da classe: 33.12 e 33.13.
  - `Nome: sem riposta` · `com riposta` (as reações saem sozinhas quando cabem). A postura nova é a palavra do fim: `bigorna`.
  - A ordem de recuar, guardar ou lançar com a Sanha acesa a apaga (a escolha do jogador vale; a Sanha paga o cansaço). A postura defensiva e a bigorna, não: são recusadas (na fúria não se guarda).
  - O Rito de Veia vale por N turnos, e o turno de abrir é o primeiro deles (o golpe que sobra nele já leva o dado).
- **O que a luta faz:** no golpe, o acerto (as batidas, a Sanha, a Teima, a mira da Mira Firme, o Manter à Distância, no teto de +8; as penas: a declarada −2, a Riposta, a bigorna), a Defesa (a bigorna no teto de +8; a Sanha −1; o ABRIR da Roda, que vale a pior com o aberto do atordoado), os dados (o fecho fundo; o trunfo e o Rito somados), o dano (TÉCNICA) e o depois (a batida, o fecho tranco, o ABRIR, a Sanha, o trunfo de efeito, a declarada). **A Mira Firme do Perito em diante** mira a fresta do tiro (a armadura acima da arma) a −5, não a −8 de todos, quando vale. A Guarda de Bigorna vale também contra o feitiço que voa (não contra a área), e conta o uso a cada golpe em que a Defesa dela conta (a marca e o grau). O **Tranco** que acerta tira o turno seguinte e dá o calejo de cabeça (do Mestre, não dá), **nunca na cabeça firme e nunca além de 1 turno em cada 3** (28.5): o uso só se gasta quando o alvo pode perder o turno. A **carga de pernas** cheia (a Rasteira, o trunfo de rasteira) põe ao chão (a peça Firme e a bigorna do Adepto seguram).
- **Os outros (o robô):** a Roda sempre que a arma deixa, com o fecho aos 4; a Sanha armada no começo do turno, quando colado e acima de metade do PV; o Tranco no mais forte; o Corte Fundo e a Rasteira no primeiro golpe de cada turno; o trunfo no dano (na ameaça contra quem fraquejou); a riposta sempre; a bigorna sempre; o Brado no começo, quando há dois inimigos a 3 casas (ou todos os que há, se são menos de dois); o Rito de Veia com o inimigo ao alcance; a Mira Firme não mira (no duelo de arqueiros, mirar custa um tiro em dois: a mira é da ordem do jogador, `fazer mira`), mas a fresta do Perito sai sozinha; a atadura que cura (a Mão que Estanca) num colado abaixo de 60% do PV, sem inimigo colado (do Mestre, antes, o caído colado: firma; no Grão-Mestre, levanta); o Sopro de Volta no caído ao lado, uma vez por dia (gasto numa luta de hoje, não sai na seguinte); o Golpe de Voto em todo acerto que a Mana paga.
- **As paradas novas:** a Sanha apagou · o fecho errou (a Roda perdeu metade) · os trunfos acabaram · o outro lado acendeu a Sanha ou está com o fecho pronto · a habilidade da ordem não pôde · a ordem de uma Arte que não pôde ou acabou (a Mana, a arma, o alvo que caiu).
- **O quadro:** "Roda 3/4 batidas, fecho pronto" · "Sanha 4/6 pontos" · "trunfos 2 de d6 (no tranco se carga>=6, senão dano)" · "declarou o Tranco" · "gastou o Brado" · "Corrente 2/3" · "na bigorna".
- **O que volta ao estado** (no evento da luta, `ato.py luta roda`): as marcas de cada habilidade usada, o feito, a de dia gasta, o cansaço da Sanha e do Ferro em Brasa, os trunfos gastos (voltam no bloco seguinte), as técnicas que o outro lado usou (`marca.vistas`, para colher o jeito: 29.6), a luta que conta para o legado (29.6) e o **estalo** (29.6), em rolagem oculta. À mesa vai o do personagem; o estalo e a subida da gente do mundo vão ao SÓ O MESTRE (à mesa, no máximo "algo acendeu em X", sem o nome, se o personagem está na luta).

### 29.5 O catálogo
Os números por grau estão no `tabelas_habilidades.py` (e no `habilidade.py ver CHAVE`). As de luta, com a medida do banco (HB1, 8.000 lutas por grau no duelo de iguais, nível 50, tudo Raro; 4.000 pareadas nas de cena própria; as casas de borda, decididas antes de rodar, 2,5 vezes isso; cada casa medida uma vez: a vitória a mais, em pontos, I·Ap·Ad·P·M·GM; todas na força que o grau deixa):

| Habilidade | O que faz (o grau sobe os números) | O banco (HB1) |
| --- | --- | --- |
| A RODA DO MALHO (apelão; legado ou classe Lendária) | as batidas; do Adepto o FECHO (fundo: os dados 1 + batidas÷2 vezes; tranco: carga de cabeça 3 por batida; errou, perde metade); do Perito o ABRIR (−2 na Defesa do alvo); o Mestre entra quente (1); o Grão-Mestre entra com 2 e o golpe que o fere não tira batida | +4,2 · +5,4 · +9,2 · +15,9 · +17,8 · +25,1 (martelo) |
| A SANHA (forte) | a pilha de 29.3; +4 na coragem; com 3 pontos, a ferida leve na cabeça não atordoa; uma por luta (duas no Mestre) | +4,3 · +5,6 · +9,0 · +10,9 · +13,9 · +15,8 |
| OS TRUNFOS (forte) | os dados por luta: 1d4 · 1d6 · 2d4 · 2d6 · 2d8 · 3d6, um por turno, no dano ou no efeito | +5,3 · +7,1 · +9,8 · +13,3 · +17,9 · +18,2 |
| O TRANCO DE LUTA (forte) | usos 1·1·1·2·2·3; acerto −2·−1·0·0·0·0 | +3,5 · +3,4 · +4,6 · +7,6 · +7,6 · +9,0 (martelo) |
| O CORTE FUNDO (normal) | o primeiro golpe do turno (−2) abre um filete: 1/5 por 3 a 1/2 por 4 | +1,9 · +3,1 · +4,1 · +5,3 · +7,7 · +7,1 |
| A RASTEIRA (normal) | o primeiro golpe do turno (−2) põe carga de pernas 3 a 8 | −0,7 · −1,0 · −1,1 · −0,3 · −1,8 · −0,5 (o duelo de lança: o ganho é o da cena) |
| A RIPOSTA (normal) | o golpe que erra você por pouco (2 a 8) e que você apara devolve um golpe livre | +3,4 · +4,0 · +5,7 · +5,8 · +8,6 · +10,5 |
| O GOLPE DE QUEBRA (normal) | contra armadura maior que a arma, a proteção ×0,8 · ×0,75 · ×0,67 · ×0,6 · ×0,57 · ×0,55 (vale o maior com a Perfura); +1 de fôlego no golpe em que vale | +1,9 · +0,7 · +4,4 · +7,7 · +9,1 · +9,8 (contra a armadura uma acima) |
| A GUARDA DE BIGORNA (forte) | a postura: Defesa +1 a +4, acerto −1 (0 do Mestre); do Adepto, firme | +0,0 · +3,2 · +2,8 · +6,7 · +9,4 · +13,1 |
| O BRADO DE GUERRA (forte) | quem está a 3 casas testa a coragem (contra 20 a 29), uma fonte nova de medo (28.7) | +1,1 · +2,3 · +2,8 · +4,0 · +7,8 · +12,5 |
| A TEIMA (normal) | abaixo de metade do PV, acerto +1 a +4; caído, +0·1·1·2·2·3 no dado da morte | +1,0 · +0,4 · +2,9 · +2,6 · +3,7 · +5,9 |
| A VARRIDA (normal) | o golpe pega mais um colado, com metade do dano (no GM, inteiro) e +0·1·1·2·2·2 no acerto; usos 1·1·2·2·3·3 | +1,1 · +0,3 · +2,2 · +1,4 · +2,4 · +2,7 (o montante contra três) |
| O MANTER À DISTÂNCIA (normal) | o golpe livre em quem entra no alcance, +1 a +4 e +0·10·10·10·15·20% de dano; do Perito, se fere, ele não entra | −0,5 · +0,4 · +0,8 · +0,1 · −1,0 · +0,4 (a lança contra a espada que vem de longe) |
| A MIRA FIRME (normal) | 1 ação mirando (a ordem `fazer mira`): +2 a +5 no próximo tiro; do Adepto, a cobertura e quem está no caminho pesam 2 a menos (4 do Mestre); do Perito, a fresta a −5 (não −8), sozinha | +0,0 · +0,0 · +0,0 · +8,7 · +9,1 · +7,8 (arco contra o arqueiro de couro uma acima: a fresta; o robô não mira) |
| O GOLPE DE VOTO (normal; forte contra o maldito) | depois do acerto, 2 de Mana: +10% a +30% (TÉCNICA); do Perito em diante, o dobro contra o maldito (no teto da TÉCNICA, +40%); de quem o jogador comanda, só com a ordem `fazer voto` | contra o igual vivo: +2,9 · +4,1 · +6,6 · +6,7 · +7,5 · +9,2; contra o maldito (a peça maldita na mão): +1,3 · +3,8 · +9,0 · +13,7 · +11,9 · +14,5 |
| O RITO DE VEIA (forte) | 1 ação e 1d6 de PV (no GM, 1d4): +1d4 por 1 turno, 1d4 por 2, 1d6 por 2, 1d6 por 3, 1d8 por 3 (Mestre e Grão-Mestre) em cada golpe e feitiço, o turno de abrir sendo o primeiro (o golpe que sobra nele já leva o dado); a cura de magia em quem o abriu vale metade | +0,2 · +6,1 · +10,1 · +15,7 · +20,2 · +21,3 |

- **Curar:** a Mão que Estanca (no `atar`: corta 1 a todos os filetes e cura 4 a 7% do PV; do Mestre, `atar CAÍDO` firma o caído colado; no Grão-Mestre, uma vez por luta, ele levanta com 10% do PV; a HB1, no 3 contra 3: perto de 0 em todos os graus, porque o robô só ata sem inimigo colado), a Mão que Esquenta e o Trato de Campo (no `tratar`, 29.7; o Trato do Perito trata dois no bloco), o Ferro em Brasa (na luta do Adepto: estanca todo o sangue; dói; fora da luta, `habilidade.py ferro PACIENTE`: 1 bloco, a ferida leve sara com 1 dia de repouso (meio, do Perito), no Grão-Mestre também a grave, com 3; no Iniciante, +1 de cansaço em quem o leva), o Sopro de Volta (de dia: o caído desta luta levanta com 5% a 20% do PV; uma vez por dia, não por luta), a Vigília (a reação que firma o aliado que cai perto), o Benzimento (29.12).
- **Convencer:** o Fio da Conversa, a Língua de Feira, a Palavra Firme, a Ameaça Surda (no teste de fala, 30), a Voz da Praça, o Olho de Avaliador e o Penhor (29.12).
- **Trabalhar** (nunca no total): o Malho Quente, a Paciência, a Têmpera Certa, o Brio de Oficina (29.7), a Mão de Reparo (o conserto por bloco: 6 a 11, vale a melhor fonte), o Ajuste Fino (menos blocos e +1 a +3 no ajuste); o Ler a Peça, o Faro de Trilha, o Traço Fiel e a Medida Certa (29.12).
- **Copiar:** o Colher o Jeito (+5% por grau na cópia), o Olho de Luta (o estalo com chance a mais), o Risco do Talho e o Eco de Golpe (29.12).
- **Mover:** o Pé de Lebre (no recuo, 3 ou 4 casas; do Adepto, o golpe livre de quem fica −4; do Perito, sai da luta a 6 casas; no GM, a 4), a Picada, o Passo Manso, o Romper a Linha, a Marcha Longa (29.12).
- **Lançar** (só numa luta de magia): a Corrente (29.3), a Mão no Rito (o longo perdido devolve 50·60·60·75·75·100% da Mana; do Adepto, um longo por luta sai uma rodada mais cedo, dois do Mestre), a Mana Curta (os primeiros 1·2·3·4·4·5 feitiços da luta custam 1 ou 2 a menos).

### 29.6 Como se ganha, e copiar

| Origem | Como | Sobe até |
| --- | --- | --- |
| a classe | fase 4 (até lá, só por evento do Mestre: `classe:NOME`) | a da raridade |
| o mestre | quem tem a habilidade no **Aprendiz** ou mais a ensina; ela nasce no Iniciante. **De graça**, a quem ele estima: a opinião 0 basta para a fraca, 1 para a normal, 3 para a forte (ou a quem lhe pediu pela fala e ganhou: a marca `ensino_aceito`, como antes). **Ou por prata:** sem essa estima, ele cobra o salário do dia dele por bloco, e só ensina dentro da jornada dele (2 blocos no dia); a prata só muda de mão. A quem ele quer mal (−3 ou menos), nem por prata. A opinião do mestre de outro povo que CONHECE o meio-orc vale 2 a menos nessa conta (até zero); o que nunca o viu não desconta nada (19.1). Os blocos de treino juntos: **6, 10 e 20** (a fraca, a normal, a forte): `habilidade.py ensina PID CHAVE [blocos=N]`, os dois no mesmo lugar, uma jornada de 2 blocos por vez, a conta em `marca.ensino`; ninguém vivo ensina um apelão | Mestre |
| a lição | a primeira vez que o gatilho escrito acontece: `habilidade.py licao CHAVE "como"` (SÓ O MESTRE): "da cena nasceu uma habilidade" | Perito |
| o estalo | em luta de verdade com a arma, rolagem oculta (8% com dureza 3 ou mais, 4% com 2; o Olho de Luta soma); uma técnica da lista curta da família da arma (com o Olho de Luta, o personagem escolhe entre duas: a pergunta do turno); no máximo um por semana; "algo acendeu" | Perito |
| o livro | o escrito com a técnica (`tecnica`): 10 blocos de estudo (o normal) ou 30 (o forte): `habilidade.py estuda ITEM` | Mestre |
| o legado | a peça, o caderno ou a oficina de um mestre morto: a peça com `legado: {tecnica, de}` (o Mestre a põe por evento: `['item', id, 'legado', 'poe', {...}]`) usada em **5 lutas de verdade** (conta em `marca.legado`, no evento da luta), ou o caderno (o escrito com `legado`) estudado **30 blocos** (`habilidade.py estuda ITEM`); a oficina, o Mestre em cena (`legado:PID`) | Grão-Mestre |
| a cópia | colher o jeito (abaixo) | Mestre |

- **As que ninguém ensinava** (o Corte Fundo, o Golpe de Quebra, a Varrida, a Teima, o Brado) e as Artes pequenas têm agora a origem "mestre". A MESA diz numa linha, em "Você", quem ensina o quê no lugar ("Ensinam aqui: Ilane [ilane] o Corte Fundo (corte_fundo), de graça"): até 3 pessoas, 2 técnicas cada, só o que o personagem não tem e lhe serve.
- **A quem lhe pediu pela fala e ganhou** (a marca `ensino_aceito` da linha "o mestre"; Dia 59, a resposta 1c): o pedido médio, 30; com preço, depois de pago; o Mestre põe a marca por evento, `['pessoa', PID, 'marca.ensino_aceito', 'poe', {mestre, chave, dia}]`, e ela sai no último bloco; **para voltar:** a função `habilidade.aceito`.
- **O apelão só nasce de legado ou de classe Lendária**, sem exceção (a validação recusa). Se a mesma habilidade vem depois por origem maior, o teto sobe e as marcas ficam (o `ensina`, o `estuda`, a `licao`, a `copia` e o legado aceitam a que a pessoa já tem por origem menor; por origem igual ou maior, recusam).
- **A lista curta do estalo:** martelo e maça, o Tranco e o Golpe de Quebra (o malho, também a Varrida) · espada, a Riposta e o Corte Fundo (o montante, também a Varrida) · adaga, o Corte Fundo · machado, o Corte Fundo e a Varrida · lança e alabarda, a Rasteira e o Manter à Distância · arco e besta, a Mira Firme (por isso a Mira Firme tem a origem E: DESENHO 12.4). **O primeiro estalo** da pessoa traz também o Olho de Luta (a origem E dele), se há vaga.
- **Colher o jeito** (`habilidade.py copia CHAVE de=PID chance` mostra a chance e as tentativas que restam, sem rolar; `habilidade.py copia CHAVE de=PID` tenta: um dia de treino, 2 blocos pesados; tudo é conferido antes do dado, a chance vai na linha de cima dele, e a tentativa vale num evento logo depois do dado, ande o treino ou não): pede a técnica **vista em 3 lutas de verdade** (a luta do mundo escreve `marca.vistas`, uma vez por luta) **ou vencer quem a usa** (`marca.vencidas`); a cena que o motor não viu, o Mestre escreve por evento (`['pessoa', id, 'marca.vistas', 'poe', {CHAVE: n}]`). A **chance = 40% + 10% por grau de mão acima do que a técnica pede − 15% por grau abaixo + 5% por grau de Colher o Jeito, entre 5% e 90%** (pede: o fraco, Iniciante; o normal, Treinado; o forte, Mestre). Três tentativas; falhou as três, fecha para sempre. A cópia nasce no Iniciante e para no Mestre; a assinatura de classe e o apelão não se copiam.
- **As porcentagens** (o estalo, a cópia) rolam no **dado de cem** (`teste.rola_cem`: 1d100 com secrets, uma vez, escrito no turno como o 2d20; a oculta vai ao SÓ O MESTRE).

### 29.7 O trabalho e o tratar
- **Nunca no total:** as de trabalho mexem só no prumo (que soma de todas as fontes até 5, 7.15), no cheio e no tempo. A chance de cada categoria não muda (o B2 da fase: diferença 0 em 1.704 casos).
- **O Malho Quente:** cada bloco seguido na mesma obra, no mesmo dia, sem outro ato no meio, esquenta 1 (até o teto do grau); a obra que fecha quente ganha prumo igual a metade do calor; +1 de cansaço a cada 2 de calor. **A Paciência** (`habilidade.py paciencia`, de dia; do Mestre, vale sempre): −1 de cansaço por bloco da obra, e do Adepto, prumo 1 (2 no GM). **A Têmpera Certa** (`habilidade.py tempera`, de dia, uma obra): os cheios de 1 a 3 na obra do dia (do Iniciante ao Adepto, só se a peça sai no teto); vale o maior com a têmpera da ferramenta. **O Brio de Oficina:** com um rival ou um mestre de forja com nome no lugar, prumo 1 a 3.
- **A marca da obra** sai no remate: a dureza pela chance de sair abaixo da categoria da obra ou perder; a obra que acertou conta como cena vencida para a de dia.
- **O tratar** (`magia_mundo.py tratar PACIENTE [e=OUTRO]`): a Mão que Esquenta soma +½ dia por paciente já tratado no dia (seguidos), até o teto; o Trato de Campo soma +½ a +2 dias; do Perito, trata dois no mesmo bloco (`e=OUTRO`: cada um com o remédio e o preço dele); do Mestre, a ferida grave pede só a mão de Treinado. A marca: uma por dia (a ferida leve, dureza 2; a grave, 3). O feito não sai do tratamento (a dureza não chega a 5).

### 29.8 A gente do mundo
- **As habilidades que a mão e a vida explicam** (função pura da semente e da pessoa: `habilidade.da_vida`): a mão de Treinado ou mais numa família de arma explica uma técnica da lista curta dela (origem estalo); num ofício ou numa tradição, uma da lista da mãe (8.7 do contrato, sem as que só a classe dá; da lição, do livro ou do mestre); quem vive da luta (o rival, o guarda, o capitão...) com a mão de Mestre numa arma, metade das vezes, uma técnica de mestre (a Sanha, os Trunfos, a Guarda de Bigorna, a Teima). As que passaram a se ensinar (29.6) não mudam o que a gente do mundo traz da vida. O grau sai da mão (Treinado, Aprendiz; Mestre ou Lendário, Perito), no teto da origem e do talento. O personagem não ganha nenhuma por esta conta: as duas primeiras dele vêm da build do nascimento (27.1).
- **O mundo novo** as recebe no `gera.py` (e o novato que chega à idade de pegar em armas, no `rivais.py`, pela mesma função); **o mundo que já existe**, no evento de entrada da fase: `python3 estado.py entrada 2` (do Mestre, ao juntar a fase no save que se joga; uma vez só; no save de hoje, numa cópia: 101 habilidades a 78 pessoas, 18 dos 40 rivais — 13 delas a Mira Firme dos arqueiros —, o personagem nenhuma).
- **A conta rápida** (`conta.py`) leva a acesa de luta (a Roda com arma de peso, a Sanha, o Rito de Veia) por cima da curva, pelo grau. As únicas da classe, também: a medida de cada uma na luta (`dados/medida_unicas.json`), a seis décimos, até 40 somadas (33.13).
- **SÓ O MESTRE** vê as marcas da gente do mundo e as habilidades dos rivais (a lista do turno, e o `rivais.py mestre`), as rolagens do estalo e da cópia, e o estalo, a subida e o legado da gente do mundo (vão às notas do turno, não à saída da luta).

### 29.9 Os dados e os verbos
- A pessoa: `habilidades: {CHAVE: {grau 0–5, marcas, origem, desde, dia_grau, feitos: [{dia, como}], usada}}` · `copias: {CHAVE: tentativas}` · `talhos: [CHAVE_DE_EFEITO]` · as marcas da cena em `marca` (`trunfos`, `malho`, `fio`, `esquenta`, `paciencia`, `tempera_certa`, `estalo`, `fala_cena`, `trata_cena`, `regateio`, `regateio_dia`, `surdo`, `nao`, `manso`, `vistas`, `vencidas`, `ensino`, `estudo_hab`, `legado`). O item: o escrito da técnica (`tecnica`) e a peça, o caderno ou a ferramenta do legado (`legado: {tecnica, de, classe?}`), conferidos ao nascer e no `poe`.
- Os verbos (`estado.py`): `['pessoa', id, 'habilidade', 'aprende', {chave, origem, grau?, feitos?}]` (o grau ao nascer só em gera, mestre ou entrada; o Mestre e o Grão-Mestre nascem só com os feitos) · `['pessoa', id, 'habilidade', 'esquece', CHAVE]` · `['pessoa', id, 'hab.CHAVE', 'soma', marcas]` · `['pessoa', id, 'hab.CHAVE', 'grau', g]` (só +1 por evento, um por dia, com as marcas vezes o talento, a mão, o feito e o teto da origem e do talento) · `['pessoa', id, 'hab.CHAVE', 'feito', {dia, como}]` · `['pessoa', id, 'hab.CHAVE', 'usada', dia]` · `['pessoa', id, 'copia.CHAVE', 'soma', 1]` (3 fecha) · `['pessoa', id, 'talho', 'junta', CHAVE]`. Os eventos novos: "habilidade" e "fala".
- **Os tipos de evento de cada verbo** (o gravador recusa fora deles): nascer e esquecer, em habilidade, classe, mestre, gera, entrada, luta (o estalo e o legado) e estudar (o livro e o caderno) · a marca e a de dia usada, em luta, forjar, fala, cura, habilidade e mestre · o feito, em luta, forjar, fala e mestre · o grau, em habilidade e mestre · a cópia e o talho, em habilidade e mestre. **Fora do "mestre", a marca de uma cena vai de 0 a 6 por pessoa e habilidade, e o feito é um só** (os freios 2 e 6 no gravador). O grau é conferido em todo evento (o do Mestre também). A ferida ganha `['ferida', id, 'repousa', n, indice]` (o repouso numa ferida só: o Ferro em Brasa).
- A validação confere a chave no catálogo, o grau e a origem (o teto dela; o apelão só de legado ou classe), o teto do talento, o feito do Mestre e do Grão-Mestre, as vagas do nível, as marcas de zero para cima, as 3 cópias, o escrito e o legado do item.
- O jeito e a trança (`pendor`, `trancas` e os verbos delas): 29.13.

### 29.10 A mesa
- Em "Você", a linha das habilidades (`habilidade.py mao`; a 🛠️ do turno): "HABILIDADES (3 de 4 vagas): **O Malho Quente** Aprendiz, 18 de 30 marcas (calor até 2: prumo 1 agora) · **A Sanha** Iniciante, 6 de 10 marcas (de luta: pronta) · ..." e o que trava ("tem as marcas para Mestre; falta o feito"). A de luta diz "gasta nesta luta" com a luta aberta; a de dia, "acesa hoje" (a Paciência, a Têmpera Certa) ou "usada hoje"; e a conversa aberta, "esta cena: +N" (as marcas que ela já deu).
- A subida aparece na saída do ato; o estalo, como "algo acendeu em ...".

### 29.11 As Artes: a magia do guerreiro
**Uma Arte é um golpe com nome que faz o que o aço sozinho não faz.** São 24: em cada um dos três ramos das quatro árvores de arma (37.2), uma **pequena** (o nó do degrau II) e uma **grande** (o do IV). A arma na mão é o foco: sem a arma da família dela, a Arte não sai. É uma habilidade do catálogo como as outras (29.1): tem grau, que sobe pelo uso (29.2), ocupa vaga, e pode ser esquecida.

- **A pequena** é um golpe da arma (a conta do golpe de sempre: o acerto, a Defesa, a parte do corpo, a armadura) com o efeito da linha dela, e paga **fôlego**, além do que o golpe cobra. Conta como golpe livre: não puxa o segundo golpe de quem tem duas armas, não conta batida da Roda (nem a quebra) e não gasta a técnica declarada. O dano acima de 100% entra na TÉCNICA (até +40%), e o acerto, no teto de +8.
- **A grande** é um lance: a arma no lugar do foco. O acerto é o da arma na mão; ela vai contra a Defesa, contra a Defesa sem escudo nem arma (a área) ou contra a Firmeza, como a linha diz; o dano é o do feitiço (dado × 4 × o valor da arma ÷ a **guarda** contra magia × a força do golpe: 11.2). **O amuleto e a Firmeza valem contra ela como contra o feitiço**, e o calejo sobe do mesmo jeito. Paga **Mana**, que na luta não volta a quem não sabe feitiço: a pessoa comum tem 9 ou 10, o que dá duas ou três (o Ciclone, uma) antes de descansar. Dois 1 no dado, erra feio (a arma perde 1), sem retrochoque; não abre guarda a quem está colado, não se perde por falta de concentração e não se faz no osso (sem Mana, não sai).
- **Uma Arte por turno.** A que derruba, empurra ou puxa não move quem é maior, quem está firme nem quem não tem corpo (a lei de sempre da queda); a que tira o turno respeita os freios da cabeça firme (28.5: ninguém perde mais de um em cada três).
- **De onde vem:** do nó da árvore (`arvore.py poe arte_CHAVE`: nasce no grau do degrau, a pequena Adepto e a grande Mestre), do mestre, do livro e do legado; da lição, só a pequena. O nó da Arte é **a mais** no degrau: não fecha a forquilha, não abre o degrau de cima e não conta para o selo nem para o cruzamento; pede o degrau de baixo, a mão e os pontos do degrau dele.
- **A ordem:** `Nome: fazer ARTE [em ALVO | casa N] [sempre] [postura]` (`fazer corte de brasa em Rui`, `fazer chuva de setas casa 7`, `fazer pele de ferro sempre`; um pedaço do nome basta, se só uma das dele o tem). A falta de fôlego, de Mana ou da arma recusa a ordem **antes do dado**. Fora do alcance, a ordem **espera**: ele segue a ordem de antes (ou vai até o alvo dito) e a Arte sai quando couber. Sem `sempre`, sai uma vez e volta a ordem de antes; com `sempre`, uma por turno, enquanto pagar. A que abre distância (o Passo Fantasma, o Empurrão) é o último gesto do turno: antes dela, ele bate. A Guarda e o Muro de Pontas levam o resto do turno, e quem as firma fica resguardado.
- **Os outros (o robô, o rival, o bando) também as usam:** a grande assim que rende (a área, com dois ou mais; a que fere em volta, também com o único que há; nunca a Chuva de Setas numa casa com um dos seus); a pequena quando sobra fôlego (guarda 2); a guarda quando ainda vem gente de corpo a corpo, e não duas vezes seguidas; a Roda acesa e a técnica declarada vêm primeiro.
- **O quadro** diz "em Guarda de Ponta (quem entrar no alcance leva)", "com a Pele de Ferro (+5 na Defesa)", "vai fazer o Gancho em Rui (sempre)" e a Mana de quem traz uma grande. A linha das habilidades da MESA mostra a ordem e o preço de cada Arte.

A medida (os pontos de vitória a mais, do Iniciante ao Perito, na cena da Arte; o guerreiro de nível 50, mão de Mestre, tudo Raro). Os números por grau vão do Iniciante ao Grão-Mestre (I·Ap·Ad·P·M·GM):

| O ramo | A Arte | O preço | O que faz | Os números por grau | O banco (I · Ap · Ad · P) |
| --- | --- | --- | --- | --- | --- |
| o Fio, a Lâmina | **O Corte de Brasa** (pequena) | 1 de fôlego (além do da arma), 1 ação | o golpe que fere deixa um filete de fogo: queima por 3 rodadas (ata-se como um corte; a água o apaga) | dano 110%; acerto +4·+4·+5·+5·+5·+5; queima 30%·32%·35%·40%·45%·50% do dano por 3 rodadas | +7,7 · +9,6 · +10,1 · +13,0 (o duelo de espada) |
| o Fio, a Lâmina | **A Lâmina de Vento** (grande) | 4 de Mana, 2 ações | o corte que voa: fere um inimigo a até 3 casas, e só o amuleto (ou parte da armadura) guarda dele; contra a Defesa | dado 1d8·1d10·1d12·2d6·2d8·2d10; acerto +0·+0·+0·+0·+0·+1 | +4,8 · +8,2 · +12,5 · +12,8 (o duelo de espada) |
| o Fio, a Dança | **O Passo Fantasma** (pequena) | 1 de fôlego (além do da arma), 1 ação | golpeia e recua sem dar abertura: ninguém o golpeia no recuo, e quem o quer tem de andar | dano 125%·128%·130%·133%·136%·140%; acerto +4·+4·+5·+5·+5·+5; recua (casas) 3·3·3·3·3·4 | +5,7 · +7,4 · +8,2 · +8,3 (o duelo de espada) |
| o Fio, a Dança | **A Dança das Lâminas** (grande) | 4 de Mana, 2 ações | dois golpes de luz no turno (três no Grão-Mestre); se o primeiro derruba, o outro vai no próximo ao alcance; contra a Defesa | dado 1d4·1d6·1d6·1d8·1d8·1d8; golpes 2·2·2·2·2·3; acerto +0·+0·+0·+0·+1·+1 | +4,7 · +6,9 · +9,9 · +15,5 (o duelo de espada) |
| o Fio, o Largo | **O Arco de Aço** (pequena) | 1 de fôlego (além do da arma), 1 ação | um golpe só em todos os inimigos colados | dano 65%·70%·70%·70%·75%·80%; acerto +0·+0·+1·+1·+1·+1; até 3·3·3·4·4·5 alvos | +2,9 · +7,1 · +11,4 · +12,7 (um contra quatro mais fracos) |
| o Fio, o Largo | **O Ciclone** (grande) | 5 de Mana, 2 ações | gira e corta todos os colados (o escudo não apara), e cada um que ferir sangra por 3 rodadas; contra a Defesa sem escudo nem arma | dado 1d4·1d6·1d6·1d6·1d8·1d10; até 3·3·3·4·4·6 alvos; sangra 10%·10%·12%·15%·20%·25% do dano por 3 rodadas | +10,3 · +16,7 · +16,9 · +20,0 (um contra quatro mais fracos) |
| a Haste, o Alcance | **A Estocada Longa** (pequena) | 1 de fôlego (além do da arma), 1 ação | a haste vai uma casa além do alcance dela neste golpe | dano 133%·136%·138%·140%·140%·140%; acerto +5·+5·+6·+6·+7·+8 | +5,0 · +8,0 · +6,9 · +4,8 (a lança contra a espada) |
| a Haste, o Alcance | **A Lança de Luz** (grande) | 4 de Mana, 2 ações | perfura em linha: todos os inimigos do lado do alvo, até 4 casas (quem está na frente não cobre quem está atrás); contra a Defesa | dado 1d10·1d12·1d12·2d6·2d8·2d10; acerto +1·+1·+1·+1·+1·+2; até 4 alvos | +5,1 · +10,0 · +8,5 · +9,6 (o duelo de lança) |
| a Haste, o Derrubar | **O Gancho** (pequena) | 1 de fôlego (além do da arma), 1 ação | puxa e derruba: quem está longe vem para junto, e o golpe que fere põe carga de pernas (a barra cheia o põe no chão) | dano 115%·115%·120%·120%·120%·125%; acerto +5; carga de pernas 9·10·10·11·12·14; puxa (casas) 1 | +7,0 · +7,7 · +10,5 · +8,3 (o duelo de lança) |
| a Haste, o Derrubar | **O Varrer da Terra** (grande) | 4 de Mana, 2 ações | varre o chão: todo inimigo a até 2 casas que a Firmeza não segura leva a pancada e vai ao chão; contra a Firmeza | dado 1d4; acerto −2·−1·+0·+1·+2·+4; até 8 alvos | +21,7 · +17,9 · +21,5 · +23,0 (um contra quatro mais fracos) |
| a Haste, a Muralha | **A Guarda de Ponta** (pequena) | 1 de fôlego, o resto do turno | até o próximo turno, cada inimigo que entrar no alcance leva o golpe (sem gastar a reação, seja qual for a arma dele) | dano 100%·100%·100%·110%·120%·130%; acerto +1·+1·+2·+2·+3·+4 | +8,3 · +12,5 · +8,5 · +9,4 (um contra quatro que vêm de longe) |
| a Haste, a Muralha | **O Muro de Pontas** (grande) | 3 de Mana, o resto do turno | até o próximo turno, cada inimigo que entrar no alcance leva a ponta de luz e, se ela o pega, fica do lado de fora; contra a Defesa | dado 1d6·1d6·1d8·1d8·1d10·1d12; acerto +0·+0·+1·+1·+2·+3 | +15,9 · +14,5 · +17,9 · +17,1 (um contra quatro que vêm de longe) |
| o Peso, a Roda | **O Giro do Malho** (pequena) | 1 de fôlego (além do da arma), 1 ação | o malho gira e abre a roda: bate em todos os colados, e quem ele fere recua 1 casa | dano 65%·67%·68%·71%·72%·78%; acerto +0·+0·+1·+1·+1·+1; até 3·3·3·3·4·5 alvos; afasta (casas) 1 | +7,6 · +10,4 · +11,7 · +12,3 (um contra quatro mais fracos) |
| o Peso, a Roda | **O Martelo que Volta** (grande) | 4 de Mana, 2 ações | arremessa a arma a até 5 casas, e ela volta à mão: fere e enche a carga de cabeça; contra a Defesa | dado 1d8·1d10·1d10·1d12·2d8·2d10; acerto +0·+0·+0·+0·+0·+1; carga de cabeça 3·3·4·4·5·6 | +4,1 · +5,8 · +7,9 · +11,1 (o duelo de martelo) |
| o Peso, o Tranco | **O Empurrão** (pequena) | 1 de fôlego (além do da arma), 1 ação | o golpe que fere joga o alvo 2 casas para trás (não quem é maior, nem quem está firme) | dano 125%·127%·130%·132%·135%·140%; acerto +6; afasta (casas) 2 | +4,5 · +8,0 · +6,8 · +9,7 (o duelo de martelo) |
| o Peso, o Tranco | **O Trovão do Malho** (grande) | 4 de Mana, 2 ações | o malho no chão troveja: cada colado que a Firmeza não segura leva a pancada e perde 1 ação (do Mestre em diante, o turno inteiro); contra a Firmeza | dado 1d4; acerto −1·+0·+1·+2·+2·+3; até 6 alvos | +16,5 · +16,8 · +17,7 · +20,8 (um contra quatro mais fracos) |
| o Peso, a Bigorna | **A Pele de Ferro** (pequena) | 1 de fôlego, sem ação | a Defesa sobe até o próximo turno (sem gastar ação; no teto de +8 com a Guarda) | Defesa + 2·3·4·5·6·7 | +1,7 · +7,6 · +9,8 · +8,9 (um contra quatro mais fracos) |
| o Peso, a Bigorna | **O Golpe da Terra** (grande) | 4 de Mana, 2 ações | a onda corre 2 casas para um lado: quem a Firmeza não segura leva a pancada e vai ao chão; contra a Firmeza | dado 1d4·1d4·1d4·1d4·1d6·1d6; acerto −1·+0·+1·+2·+3·+4; até 6 alvos | +17,3 · +20,3 · +16,2 · +21,3 (um contra quatro mais fracos) |
| o Tiro, a Mira | **O Tiro Firme** (pequena) | 1 de fôlego (além do da arma), 1 ação | o acerto sobe; gasta o movimento (só quem ainda não andou no turno; e, depois do tiro, não anda mais nele) | dano 110%·110%·120%·122%·125%·130%; acerto +6·+7·+8·+8·+8·+8 | +2,2 · +5,9 · +6,8 · +8,8 (o duelo de arco) |
| o Tiro, a Mira | **O Tiro que Não Erra** (grande) | 4 de Mana, 2 ações | vai contra a Firmeza, não contra a Defesa: nem o escudo, nem a cobertura, nem quem está no caminho o param; contra a Firmeza | dado 2d6·2d6·2d6·2d8·2d8·2d10; acerto +1·+2·+3·+4·+5·+6 | +3,0 · +2,7 · +3,9 · +15,2 (o duelo de arco) |
| o Tiro, o Passo | **O Tiro Andando** (pequena) | 1 de fôlego, 1 ação | recua e atira na mesma ação, sem o golpe livre de quem estava colado e sem a pena de quem atira fugindo | dano 85%·85%·90%·95%·100%·110%; acerto −3·−2·−2·−1·+0·+2; recua antes (casas) 2 | +11,3 · +13,9 · +14,0 · +11,5 (o arco contra a espada que chega) |
| o Tiro, o Passo | **A Chuva de Setas** (grande) | 4 de Mana, 2 ações | as setas caem numa casa e ferem quem estiver nela, amigo ou inimigo (o escudo não apara); contra a Defesa sem escudo nem arma | dado 1d4·1d4·1d6·1d6·1d8·1d8; acerto +0·+0·+0·+0·+0·+2; até 3·3·3·4·4·4 alvos | +5,2 · +8,9 · +19,8 · +15,0 (o arqueiro no grupo) |
| o Tiro, o Caçador | **A Flecha de Brasa** (pequena) | 1 de fôlego (além do da arma), 1 ação | a flecha acesa: o tiro que fere queima por 4 rodadas | dano 110%; acerto +2; queima 10%·12%·15%·20%·24%·28% do dano por 4 rodadas | +6,3 · +7,7 · +5,9 · +8,1 (o duelo de arco) |
| o Tiro, o Caçador | **A Flecha que Prende** (grande) | 3 de Mana, 2 ações | a raiz de luz: quem a Firmeza não segura fica PRESO e não anda, como no feitiço de prender; contra a Firmeza | acerto −6·−3·+0·+2·+4·+6; preso (turnos) 2·2·2·2·2·2 | +4,3 · +11,0 · +15,3 · +21,5 (o arco contra a espada que chega) |

**Por uso, contra o mago** (HB15; o mesmo alvo, de amuleto Raro): nenhuma Arte grande de um alvo tira mais que a Lança-de-fogo, nenhuma de vários tira mais que a Bola-de-fogo em três, e a Flecha que Prende pega como o Prender. O mago segue o dono da magia; o guerreiro tem duas ou três até descansar.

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
| A VOZ DA PRAÇA | um dado só vale para 3·5·8·12·20·todos os que ouvem, cada um com a chance dele, dita antes; a notícia do que se disse anda uma estrada a mais. **O preço:** uma vez por dia; se um disser não, −1 na memória de todos; e o Fio da Conversa cobra ali o que sempre cobra | **`fala.py pede PESSOA DEGRAU "o quê" ouvem=PESSOA,PESSOA`** (ou `ouvem=todos`) |
| O PENHOR | empenha uma promessa com prazo: o "não" por menos de 6·7·7·8·8·8 vira "ganha com um preço", e o preço é a promessa. Cumprida, +2·2·3·3·4·5 na memória dele (a segunda com a mesma pessoa em 28 dias vale 1; na mesma semana, nada; e cumprir pede ao menos um bloco depois da palavra dada); quebrada, −4·4·5·5·6·6 | **`fala.py conta` ou `pede ... penhor="o que prometo" ate=DIA`**; cumpriu, **`habilidade.py cumpre PESSOA "o que se fez"`**. Uma promessa por pessoa, até 56 dias |
| O BENZIMENTO | até o amanhecer, +1·1·2·2·3·4 na coragem e na Firmeza contra maldição de 1·2·3·4·6·todos os da casa | **`habilidade.py benze [PESSOA,PESSOA]`**: uma vez por dia, um bloco leve |
| O RISCO DO TALHO | estuda uma peça Rara ou melhor com efeito de regra: 2d20 + a mão de forja + 0·1·2·3·4·5, contra 28 + 6 por categoria; passou, o efeito entra no livro de talhos, e o livro abre a obra já com ele, 1 vez por mês por talho (3 no Grão-Mestre) | **`habilidade.py talho PEÇA [chance]`**: 3 blocos leves por categoria, três tentativas por peça, e a que falha ensina (+3 na seguinte). **`habilidade.py talhos`** mostra o livro; **`oficio.py pede` ou `forjar PEÇA CATEGORIA molde=EFEITO`** o usa (ele ocupa um dos lugares de efeito da peça; a que não daria nenhum sai só com ele; no `reforca=`, a peça já cheia ou que já tem o efeito não o leva). A peça de outro só se estuda se ele não desgosta de você (opinião 0 ou mais) |
| O ECO DE GOLPE | depois da luta, em segredo, uma chance de 8·10·12·15·18·22% de colher a técnica que o feriu (o dobro, se ela o feriu duas vezes); nasce no Iniciante, e no máximo três se aprendem assim | sozinha |
| O ROMPER A LINHA | agora é Arte de toda arma de perto: golpeia (90·95·95·100·105·110% do dano, acerto +1·1·2·2·3·4) e PASSA para o outro lado: o próximo golpe naquele inimigo vai pelas costas (+3), e o arqueiro que ele guardava fica ao alcance. **O preço:** 1 de fôlego além do da arma, 1 ação, e o golpe livre de quem ele atravessa; 1·1·2·2·3·3 por luta; não passa por quem é maior, nem no corredor de uma casa. **É técnica de quem quer chegar a alguém:** romper e seguir batendo no mesmo homem só rende o +3; romper e ir ao arqueiro ou ao mago que ele guardava é o que paga o golpe livre. A gente do mundo só rompe para isso, e daí vai em quem atira. Medido nessa cena (dois contra o homem da frente e o arqueiro atrás dele): +3,7 · +3,7 · +4,0 · +3,9 · +4,4 · +5,2 pontos de vitória | `atacar ALVO`, `fazer romper` |

**Os degraus que não mudavam nada** (eram 83) ganharam o número deles. Ninguém perdeu número.
- **Na luta:** quem tem a Teima e cai soma 0·1·1·2·2·3 no dado da morte; a Varrida, +0·1·1·2·2·2 no acerto do segundo golpe; o golpe livre do Manter à Distância, +0·10·10·10·15·20% de dano; na Mira Firme do Adepto, a cobertura e quem está no caminho pesam 2 a menos (4 do Mestre); a Mão que Estanca devolve 4·5·5·6·6·7% do PV; a Vigília alcança quem cai a 1·1·1·2·2·3 casas e dá +0·1·1·1·2·2 de Defesa a quem vela; quebrada, a Corrente guarda 0·0·1·1·1·2 pontos; a Mana Curta vale nos primeiros 1·2·3·4·4·5 feitiços da luta; a Mão no Rito devolve 50·60·60·75·75·100% da Mana do feitiço longo que se perde e, do Adepto, solta 1 longo uma rodada mais cedo por luta (2 do Mestre). Dez Artes pequenas e grandes ganharam um pouco no degrau que faltava.
- **Na cura:** o Sopro de Volta levanta com 5·7·10·12·15·20% do PV; do Aprendiz, o Trato de Campo não cansa quem trata; a Mão que Esquenta cansa 1 a cada 2·3·3·4·4·5 tratados; o Ferro em Brasa só cansa quem o leva no Iniciante e, do Perito, a ferida leve sara com meio dia.
- **Na fala:** a Língua de Feira, +2·3·4·4·5·6; com um fio na mão, o Fio da Conversa soma +0·1·1·2·2·3; do Adepto, o jeito duro da Palavra Firme não ofende quem o ouve se falhou por menos de 3 (do Mestre, 5); o ameaçado da Ameaça Surda fica quieto 1·1·2·2·3·3 dias.
- **No trabalho** (nunca no total da obra): o Malho Quente cansa 1 a cada 2·3·3·3·4·4 de calor; a obra que a Paciência fecha descansa 0·1·1·2·2·3; o Brio dá 1·1·2·2·3·4 de prumo e tira 0·1·1·2·2·2 de cansaço por bloco; se a obra da Têmpera Certa se perde no fogo, volta 0·25·50·50·50·50% da matéria; a Mão de Reparo conserta 6·7·8·9·10·11 por bloco; o estalo do Olho de Luta vai de +1% a +6%, de um em um.

**A árvore diz antes da compra** o nó que não serve com a arma de hoje (a razão no alto, a marca `*` em cada nó), e a compra dele pede `mesmo`: `arvore.py poe NÓ mesmo`. O Tranco de Luta vale também com a lança e a alabarda (o cabo bate no queixo). A Paciência da Alquimia virou a **Medida Certa** (antes, vendia a Paciência da forja). E o nó que dá uma habilidade que a pessoa já tem **sobe um grau dela**, até um grau acima do que ele dá, no máximo o Mestre; se ela já passou disso, o nó **soma as marcas dele** (10, 30, 80 ou 200, pelo degrau) e abre o caminho de cima: o ponto nunca se perde. A tela diz qual dos dois, antes da compra.

**O banco** (`python3 provas_catalogo.py N [so=CT1,HB17]`): CT1 a CT16 cada habilidade na cena dela · CT17 a árvore · CT18 as únicas que se sentem · CT19 a tela não mente (o `ver` de cada uma, a medida, o nome sem acento, o preço dito uma vez, o selo e o cruzamento que avisam) · HB17 nenhuma muda (cada chave do catálogo tem quem a leia, e a cena mínima, com e sem ela, dá número diferente) · HB18 nenhum grau mudo (cada degrau muda um número, e a tela da subida o diz). A LU2 (`provas_unicas.py`) cobra o crescer das únicas.

### 29.13 A técnica que é só dele: o jeito e a trança

**O JEITO.** Quando uma técnica que se manda fazer chega ao **Adepto**, ela pergunta que jeito ganha: um entre dois, **para a vida toda**. A pergunta abre sozinha no caderno do turno, com número, no fim da luta (ou do treino, ou do turno) em que o grau subiu; no máximo duas abertas ao mesmo tempo, e as outras esperam a vez.

> 4. O Corte de Brasa quer um jeito, e é para a vida toda: a) FUNDO: o fogo que ele deixa vale metade a mais · b) SEGUIDO: se fere, devolve 1 de fôlego (uma vez por turno)

O jogador responde `4b`; o Mestre anota (`turno.py responde "4b"`) e cumpre (`evolui.py cumpre`). O turno não fecha com a escolha respondida e por cumprir. Daí em diante ela sai com o nome inteiro na MESA, nas ORDENS DE AGORA e no registro da luta: "o Corte de Brasa, seguido". A ordem é a de sempre (`fazer corte de brasa em Rui`), e o nome inteiro também é entendido, ou o apelido com o jeito (`fazer tranco, fechado em Rui`). A resposta pode vir em palavras: "ainda não" ou "depois" adia a escolha, sem prender o turno, e a pergunta volta; "não quero o fundo" não grava nada, e o comando pede ao Mestre que diga qual. Os números que a mesa diz são os dele: o preço da poupada já vem com 1 de Mana a menos, e quando o grau sobe a linha traz os números com o jeito dentro ("★ O CORTE DE BRASA, FUNDO, SOBE: Adepto → Perito").

O par sai do que a técnica faz (da linha dela na tabela), e não de uma lista de nomes: a técnica nova já chega com o par dela.

| A técnica que... | a | b |
|---|---|---|
| deixa fogo, sangue, carga nas pernas ou na cabeça, ou estorva o golpe do outro (o Corte de Brasa, o Gancho, a Flecha de Brasa, o Corte Fundo, a Rasteira) | **FUNDO**: isso vale metade a mais (no Perito, 40% de fogo viram 60%; 11 de carga viram 17) | **SEGUIDO**: se fere, devolve 1 de fôlego, uma vez por turno |
| é golpe seco, ou bate e se afasta (o Passo Fantasma, a Estocada Longa, o Empurrão, o Giro do Malho, o Tiro Firme, o Tranco, a Varrida, a Guarda de Ponta) | **SEGUIDO** | **FECHADO**: depois dela, +2 na Defesa até o próximo turno (com a Pele de Ferro ou a guarda vale a maior; o teto de +8 é o mesmo) |
| paga Mana (as Artes grandes) | **CHEIO**: +2 no acerto e 15% a mais de dano (a que não tem dado de dano, só o acerto) | **POUPADO**: custa 1 de Mana a menos (nunca abaixo de 1; a que já custa 1 ganha o SEGUIDO ou o FECHADO no lugar) |

As que dizem outra coisa:

| A técnica | a | b |
|---|---|---|
| a Pele de Ferro | FUNDA: 2 a mais de Defesa (no teto de +8) | SEGUIDA: chegou ao próximo turno sem perder vida, 1 de fôlego volta |
| a Mira Firme | FUNDA: o tiro mirado ganha 2 a mais no acerto | FECHADA: quem mira fica com +2 na Defesa |
| o Golpe de Voto | CHEIO: o voto dá 15% a mais de dano | POUPADO: 1 de Mana a menos |
| o Brado de Guerra | FUNDO: o medo é 2 mais difícil de aguentar | FECHADO |
| a Mão que Estanca | FUNDA: devolve metade a mais de vida, também a quem ela levanta do chão | SEGUIDA: cada vez que ata, 1 de fôlego volta a quem ata |
| o Ferro em Brasa (na luta) | SEGUIDO: 1 de fôlego volta a quem o passa | FECHADO: quem o passa fica com +2 na Defesa |
| o Sopro de Volta | FUNDO: quem se levanta volta com metade a mais de vida | FECHADO: quem dá e quem se levanta ficam com +2 na Defesa |

As que não são de luta (a de fala, a de casa e a de oficina que se mandam fazer) perguntam também, quando têm dois números a crescer, um para cada jeito:

| A técnica | a | b |
|---|---|---|
| a Ameaça Surda | LONGA: o medo que ela deixa dura 1 dia a mais | SECA: +2 no teste da ameaça |
| o Penhor | FIRME: a palavra salva também quem falha por 2 a mais | MANHOSO: a palavra quebrada pesa 2 a menos na lembrança dele |
| a Paciência | CAPRICHOSA: 1 a mais de prumo nas obras do dia | LEVE: a obra que fecha tira 1 a mais de cansaço |
| o Benzimento | FORTE: a coragem e a Firmeza que ele dá valem 1 a mais | LARGO: alcança metade a mais de gente |
| o Risco do Talho | AGUDO: +2 no estudo da peça | FARTO: cada talho abre 1 obra a mais por mês |

(Medido no Adepto, com doze ouvintes da vila: a ameaça seca passa de 69% para 76% no pedido médio e de 45% para 53% no grande; o Penhor firme, de 81% para 87% e de 60% para 68%. Estes números são os do catálogo novo, a frente CATÁLOGO: sem ele, estas cinco não perguntam nada.)

- **Quais não perguntam:** a passiva, a reação, a postura e a acesa (a Roda, a Sanha); o gesto que todo mundo sabe; a que já é trança; e a de fala ou de oficina que só tem um número a crescer (a Língua de Feira, a Voz da Praça, a Têmpera Certa, o Colher o Jeito): não haveria o que escolher.
- **Para sempre, com uma volta atrás na vida:** `evolui.py volta CHAVE com=PID [blocos=N]`: 10 blocos de treino junto de quem tenha a mesma técnica no Mestre, de graça ou pelo preço do ensino dele (29.6). No último bloco o jeito some e a pergunta abre de novo. Não há segunda, com esta nem com outra técnica. Vale também para a técnica que só a classe dá (o Golpe de Voto, o Benzimento): desfazer não é ensinar. Quem esquece a técnica e a aprende de novo recomeça do zero, e no Adepto ela pergunta outra vez.
- **Quem copia** (29.6) leva a técnica **sem o jeito**: o segredo não vai junto. Ela pergunta de novo, a ele, quando chegar ao Adepto na mão dele.
- **A gente do mundo com nome** (o rival, o capitão, o mestre) também tem o jeito dela nas técnicas de luta, do Adepto para cima: sai da semente, é sempre o mesmo para a mesma pessoa, e o jogador o descobre na luta, pelo nome que o registro diz.

**A medida do jeito** (EV14; duelo de iguais de nível 50, no Perito, 400 lutas por casa; pontos de vitória sobre quem não tem a técnica: sem jeito · com o a · com o b). O jeito vale de 0 a uns 10 pontos: menos que um grau, e muda como se joga. A que mais ganha é a Cabeçada funda, contra quem não usa elmo: 13 pontos (2.000 lutas).

| A técnica | sem | a | b | | A técnica | sem | a | b |
|---|---|---|---|---|---|---|---|---|
| o Corte de Brasa | +13 | fundo +16 | seguido +14 | | a Lâmina de Vento | +12 | cheia +20 | poupada +18 |
| o Passo Fantasma | +8 | seguido +18 | fechado +10 | | a Dança das Lâminas | +15 | cheia +21 | poupada +16 |
| a Estocada Longa | +11 | seguida +15 | fechada +16 | | a Lança de Luz | +12 | cheia +20 | poupada +13 |
| o Gancho | +11 | fundo +11 | seguido +15 | | o Martelo que Volta | +10 | cheio +13 | poupado +14 |
| o Empurrão | +9 | seguido +11 | fechado +11 | | o Tiro que Não Erra | +18 | cheio +26 | poupado +19 |
| o Tiro Firme | +8 | seguido +9 | fechado +11 | | o Corte Fundo | +6 | fundo +10 | seguido +8 |
| a Flecha de Brasa | +8 | funda +9 | seguida +11 | | o Tranco de Luta | +13 | seguido +12 | fechado +12 |
| o Brado de Guerra | +6 | fundo +9 | fechado +8 | | a Rasteira | +0 | funda +1 | seguida +1 |

**A TRANÇA.** Duas técnicas que andaram juntas viram **uma, que ninguém mais tem, com o nome que o jogador puser**.

1. **Quando.** As duas no Adepto ou mais, e usadas as duas na mesma luta em **três lutas ganhas de dureza 2 ou mais** (surrar um fraco não ensina nada). O fim da luta conta: "O Corte de Brasa e o Passo Fantasma andaram juntos (2 de 3 lutas ganhas para se trançarem)". Na terceira, a pergunta abre sozinha.
2. **A pergunta** diz o que ela vai fazer, com os números, o preço e o que se perde, e traz dois nomes; o jogador escolhe um, escreve o dele (`turno.py livre 3 "Coice do Trovão"`) ou diz "ainda não". O nome é só de letras, até 5 palavras e 30 letras, e não pode ser o de outra técnica, de um feitiço nem uma palavra das ordens da luta ("sem voto", "sempre"), nem o nome inteiro de outra técnica com o jeito dela ("Corte Fundo Seguido"); "sim" não é nome, e o comando pede um; o artigo que falta o motor põe ("Ventania" é a Ventania), e o "no" de dentro do nome é do nome, e não o alvo (`fazer corte no escuro em guarda 1`). Depois do "ainda não", ela volta com mais 5 lutas, ou quando ele pedir (`evolui.py tranca A B`).
3. **O treino:** 10 blocos (`evolui.py treina [blocos=N]`), dele com ele mesmo, onde estiver. Até o último, as duas seguem como são e o nome ainda se troca (`evolui.py nome "..."`). Quem mudou de ideia larga (`evolui.py larga`): os blocos feitos se perdem, e as duas ficam. Quem esquece uma das duas no meio do treino também o perde, e o comando diz. Com o Tiro Firme, a Flecha de Brasa ou a Veia da Pedra dentro, a trança pequena soma a metade na besta, e a pergunta avisa quem a usa.
4. **Ela nasce:** as duas somem para sempre, com o jeito que tinham, e **sobra uma vaga**. O grau é o menor dos dois, e sobe pelo uso como as outras, até o Grão-Mestre. Não ganha jeito e não se trança outra vez.
5. **O que ela faz:** um golpe só, uma vez por turno, por **1 de fôlego** além do da arma, com o acerto e o dano das duas (o dano nunca acima de 140%) e **o que cada uma deixa**: "um golpe que queima 40% do dano por 3 rodadas e depois recua 3 casas sem dar abertura (+3 no acerto, 20% a mais de dano)".
   - Uma pequena com uma que **paga Mana:** sai a grande, pela Mana dela, com o que a pequena deixa.
   - **O teto:** a trança não passa da faixa de uma Arte do mesmo porte. Quando as duas somadas passariam, cede primeiro o acerto e o dano a mais; depois o que a segunda põe, no máximo até a metade; e só então o golpe da pequena bate mais leve. As duas continuam lá dentro. A conta é uma soma: cada número da linha pelo peso que a medida deu a ele (`tabelas_evolui.PESA`), contra o teto do grau (`TETO`; o da que só pega quem está de um jeito, como o Bote de Tocaia, é maior: ela sai menos vezes). Onde a medida disse que as duas juntas rendem mais do que a soma, a conta sabe disso, e a trança sai com números menores: o Tranco dentro de outra, a Cabeçada de mãos nuas (sem elmo, a cabeça do outro enche em dobro) e o tiro que joga para trás quem ainda vem (é mais um tiro antes de ele chegar). O motor a faz sozinho, para qualquer técnica, e a pergunta já traz os números prontos.
   - **A que pega vários** (o Arco de Aço, o Giro do Malho, o Ciclone, a Chuva de Setas) **ou bate mais de uma vez** (a Dança das Lâminas): os alvos, os golpes e o dano são os dela, e o que a outra põe se reparte por todos: o acerto, a corrida e a Defesa valem a metade. Na que paga Mana, o fogo e o sangue também; na pequena, o golpe bate 20% mais leve em todos quando deixa fogo, sangue ou Defesa. Na **guarda em riste** (a Guarda de Ponta), que golpeia cada um que chega, o acerto da outra também vale a metade.
   - Cada grau que ela sobe muda um número.
   - O que uma das duas pede (o pé parado, o escudo no braço, o inimigo caído, um pouco do próprio sangue), a trança também pede. O Tranco vai com os usos dele por luta; com a que empurra, quem perde o turno cai onde está, e o empurrão vale quando o Tranco já não pega.
6. **O que não se trança** (o comando diz o porquê): duas que pagam Mana; as que não têm arma em comum; a que derruba, prende ou tira o turno com a que pega vários de uma vez; a que puxa com a que empurra; a pequena que prende com a que tira o turno; a que pede o pé parado com a que anda; a que sai sem gastar ação com a que recua (o Berro de Feira com o Passo Fantasma: ele se afastaria antes de bater); duas que pegam vários; a que não deixaria nada na outra (o Carvão Vivo num sinal que não fere: a brasa só pega em quem o golpe feriu; ou a técnica seca que somaria quase nada); a corrida do Tiro Andando com o gesto que custa até 2 de Mana (o arqueiro fugiria todo turno quase de graça); a que pede escudo com a de mãos nuas; a passiva, a de fala, a de oficina, o gesto, o apelão, a de uma vez por inimigo e a assinatura da classe.
7. **Quantas na vida:** uma até o nível 29, duas até o 59, três depois.
8. **O que virou trança não volta:** nem por mestre, livro, cópia, estalo, legado ou árvore, nem pelo Eco de Golpe; não serve de aposta num duelo, e pedir que alguém a ensine para antes do dado. O nó de Arte dela é recusado; o nó comum fica como caminho, e a árvore o diz antes da compra. A assinatura da classe é a exceção: a classe ainda a dá.
9. **O segredo se guarda:** a pessoa com nome que levar a trança **três vezes na mesma luta e sair viva** pega o jeito dela, se tem a arma e uma vaga: nasce no Iniciante, da cópia, e para no Mestre. É a única porta, com a cópia de sempre: ela não se pega de um golpe só pelo Eco, nem de quem assiste a um duelo. Isso vai só ao SÓ O MESTRE; o jogador descobre quando a levar.

**A medida da trança** (EV15, a HB21 do contrato; no Perito, na cena da técnica, 150 lutas por casa, e 600 de novo para quem passou do teto na primeira; as treze mais altas e mais baixas de novo, com 800). Dos 314 pares que as técnicas de hoje deixam, nenhum passa da faixa da Arte (a pequena até +14, a que paga Mana até +25, com a folga do acaso do dado), e em média ela vale 3 pontos a mais que a melhor das duas sozinha. Alguns, com 800 lutas: o Giro do Malho (+10) com o Empurrão (+6) dá +15 · a Estocada Longa (+13) com o Tranco de Luta (+12), +16 · o Dedo no Nervo (−3) com o Tranco (+12), +14 · a Chuva de Setas (+16) com o Carvão Vivo (0), +21. Umas poucas rendem menos do que a melhor das duas sozinha no duelo (a Cobrança com o Agarrão, +3; a Estocada Longa com o Sinal de Amarra, −11): prendem ou derrubam sem ferir, e servem a quem luta acompanhado. O ganho não está na força, e é de propósito: são dois efeitos num golpe só, uma vaga livre, e uma técnica que ninguém mais tem. Com o catálogo novo os pares são uns trezentos: todos foram varridos uma vez (60 lutas cada, e 300 de novo para os vinte que pareceram altos). A pequena vale em média +8 e a que paga Mana +14; as mais altas encostam no teto (a do Tiro Firme com a Flecha que Prende é a maior), e a que passava dele, a da Flecha de Brasa com o Virote que Joga, foi acertada. A conferência varreu os 315 de novo (100 lutas cada) e mediu os 24 mais altos com 1.200 ou 2.400: a Veia da Pedra passava no Tiro Andando (16,9), na Flecha de Brasa (16,1) e no Tranco (17,1), porque a armadura furada não entrava na conta do teto; agora entra, e as três dão 13,2, 13,0 e 11,7. As mais altas que ficaram: o Corte de Brasa com a Cobrança (+25,2) e o Carvão Vivo com ela (+25,4), e o Agarrão com o Dedo no Nervo (+15,3), de 0 a 2 pontos acima da faixa, dentro da folga do dado.

**Os dados e os verbos** (junta ao 29.9). `habilidades[CHAVE].pendor` (fundo, seguido, fechado, cheio, poupado; nas que não são de luta: longo, seco, firme, manhoso, caprichoso, leve, forte, largo, agudo, farto) · `trancas: [{chave, nome, de: [A, B], dia}]` · em `marca`: `pares`, `pares_nao`, `tranca` (a que está em treino), `tranca_vista`, `pendor_treino`, `pendor_volta`. Os verbos: `['pessoa', id, 'hab.CHAVE', 'pendor', JEITO]` (uma vez, do Adepto para cima, em habilidade e mestre; com `None`, só no evento em que a volta se cumpre, ou no do Mestre) e `['pessoa', id, 'tranca', 'faz', {nome, de: [A, B]}]` (num golpe só, as duas saem e ela entra). A origem nova é `tranca` (sobe até o Grão-Mestre; ninguém a ensina). Ao abrir o mundo, a trança de quem a fez entra no catálogo; a de outro mundo não existe.

**Os comandos.** `evolui.py ver` (os jeitos, o que falta escolher e quem anda junto) · `cumpre [nome="..."|nome=nao]` · `pendor CHAVE a|b` (dito de viva voz) · `volta CHAVE com=PID [blocos=N]` · `tranca A B` · `treina [blocos=N]` · `larga` · `nome "..."` · `entrada`. A entrada no save que já existe é só o marco `entrada/evolui` (o mundo novo já nasce com ele; num save em que a etapa 310 já entrou, o `etapa310.py entrada` recusa a segunda vez e não o põe: roda-se `python3 evolui.py entrada`, uma vez): a prata é a mesma, e as perguntas das técnicas que já estão no Adepto abrem no primeiro turno que fechar.

### 29.14 O Ler a Peça na bancada (o jogador, Dia 464: "3a")
- O Ler a Peça também treina no conserto da peça dos outros: o dia de serviço na bancada da forja (`oficio.py jornal N`) dá 1 marca (a dureza do conserto, 1), uma por dia, por mais blocos que se sirva.
- Até o Adepto: dali em diante a dureza 1 não ensina (29.2), e só a luta o sobe. A peça que é dele não conta.
- O motor: `oficio._leu_no_jornal`. A prova: `provas_ler_peca.py` (LP1 a LP5), numa cópia do save.

## 30. O teste de fala (a parte 2, fase 2)

O contrato é o `projeto/etapa_efeitos/DESENHO.md` (6.6, e a resposta 5a do jogador); os números moram no `tabelas_habilidades.py`; o `fala.py` faz o teste.

### 30.1 O gatilho
**O teste só rola no pedido que o jogador declara, em dois passos** (a resposta 5a: o degrau e a chance antes do dado): (1) `fala.py conta PID DEGRAU [jeito=] [caminho=] [ameaca]` mostra a conta e a chance de cada faixa, sem rolar, e guarda no caderno do turno o pedido que foi mostrado; o jogador decide; (2) `fala.py pede PID DEGRAU "o quê" [jeito=] [caminho=] [ameaca]` rola só o pedido que foi mostrado, no mesmo bloco e com a mesma chance (senão recusa: "mostre antes") — o caderno do turno fecha com o turno: se a resposta do jogador vem no turno seguinte, roda-se o `conta` de novo (não rola nada) e depois o `pede`. O regateio, a caixa e a missão também: `... conta` mostra, e sem ela rola o que foi mostrado. A conversa comum segue como antes, pela opinião e pela memória (22). **O Mestre nunca rola fala pelo personagem sem a ordem dele.**

### 30.2 A conta
**2d20 + os dados e o bônus da Vontade (no jeito duro de ameaça, `ameaca`, os da Força) + a mão do caminho + a opinião dele sobre você + as habilidades de fala (até +8) − a pena do corpo**, e o povo (o meio-orc: −4 em todo pedido a gente de outro povo e, noutra linha da conta, −2 na opinião de quem o conhece; entre os seus, nada: 19.1), contra **25 + 6 por degrau + metade da Vontade de quem ouve, que não rola** (37.1: 50 soma 3; 70, 6; 90, 9; o jeito mexe na CD). Rolado uma vez, pelo `teste.rola`.
- **A mão do caminho** (`caminho=`): `negocio` (comércio) · `oficio[:OFICIO]` (a mão do ofício quando se fala dele) · `sermao` (fé) · `mentira` (manha). Sem caminho, nenhuma.
- **A opinião** (−10 a +10, 22.1) soma inteira; **com −6 ou menos, ele não ouve pedido nenhum** (recusado antes do dado). Quem foi ofendido não ouve pedido seu até o dia seguinte.
- **As habilidades de fala** (até +8): o Fio da Conversa (+2 por fio), a Língua de Feira (no regateio, +2 a +5), a Ameaça Surda (no duro de ameaça, +0 a +3); a Palavra Firme baixa o que o duro sobe (+3 a 0) e, do Mestre, o duro que falha por menos de 5 não ofende.
- **As únicas** (33.16) entram com o nome delas, fora do teto de +8, e nunca levam a chance acima de 95%.

### 30.3 O degrau e o jeito

| Degrau | CD (+ metade da Vontade dele) | Exemplos |
| --- | --- | --- |
| pequeno | 25 | o que não custa a ele: uma informação comum, 1 passo de preço, um dia a mais de prazo, deixar passar |
| médio | 31 | o que custa algo: 2 passos de preço, um adiantamento, emprestar uma ferramenta, ir junto por metade da diária |
| grande | 37 | o que custa caro: 3 passos de preço, arriscar a pele, vender o que não queria, a paga da missão +50% |
| absurdo | 43 | o que vai contra ele: dar de graça o que vale muito, trair o senhor, abrir a porta |

- **O jeito**, dito antes: **manso** (CD −4; nunca ofende; ganhou bem, ele lembra +1, uma vez por semana por pessoa) · **firme** · **duro** (CD +4; ganhou bem, sobe um degrau e ele não age contra você no dia; lembra −1 mesmo ganhando; **falhar ofende sempre** — só a Palavra Firme do Mestre deixa o duro que falha por menos de 5 no "não", com o −1 do duro).

Quanto se passa (a conta exata; o jeito firme, sem mão nem opinião; entre parênteses, a de antes):

| Quem pede × quem ouve (a Vontade) | pequeno | médio | grande | absurdo |
| --- | --- | --- | --- | --- |
| 50 × 50 | 59% (62) | 34% (36) | 17% (18) | 7% (7) |
| 70 × 50 | 93% (70) | 78% (44) | 55% (23) | 32% (10) |
| 70 × 70 | 86% (66) | 67% (40) | 43% (20) | 22% (9) |
| 50 × 70 | 46% (57) | 25% (32) | 11% (15) | 5% (7) |

### 30.4 As faixas e a memória

| Resultado | O pedido | A opinião dele |
| --- | --- | --- |
| passou por 6 ou mais | ganha, e leva mais um passo | +1 se manso (uma vez por semana) |
| passou por 0 a 5 | ganha com um preço: a mesa abre a pergunta (um favor, um prazo, prata, ou desiste); no regateio o preço já tem número (30.5) | — |
| falhou por 1 a 9 | não ganha | −1 se o pedido era grande ou absurdo, ou o jeito duro |
| falhou por 10 ou mais (no duro, por 1 ou mais) | não ganha, e ofende (no manso, é só "não") | −3, e não ouve pedido seu até o dia seguinte |

- **A memória, só pelas faixas: uma linha por conversa** (a mesma pessoa, no mesmo dia): o que as falas do dia põem **soma** nessa linha (o Fio que rompe e o terceiro fio também; no teto de um fato, ±5): ganhar um pedido manso (+1) e depois ofender (−3) deixa a linha em −2.
- **O "não" vale no dia:** depois de um "não", a mesma pessoa não ouve outro pedido do mesmo degrau ou menor até o dia seguinte (um maior, pode; o jeito não muda isso); depois de uma ofensa, nenhum.
- **A marca da cena** da fala (os pedidos no mesmo lugar no dia): a maior dureza do dia (pela chance de falhar), para cada habilidade de fala que agiu (o Fio da Conversa, quando havia fio em jogo ou ele andou; a de dia que ganhou soma 1); e o feito (29.2), no pedido de dureza 5 ganho.
- **Ferord hoje** (Vontade 50, comércio Leigo; quem ouve com Vontade 50, opinião 0): passa no pequeno 59% (bem 34, com preço 25; ofende 10%), no médio 34%, no grande 17%, no absurdo 7% (o banco, HB7: a conta da mesa bate com a exata).

### 30.5 O preço, a caixa e a missão
- **O regateio** (`fala.py regateia BEM|ITEM [passos=1|2|3] [jeito=]`): um pedido pequeno, médio ou grande (1, 2 ou 3 passos de preço) ao mercador com nome da loja daqui (sem ele, a loja: Vontade 50); **uma vez por loja por dia**. Ganhou, o passo vale na próxima venda ou compra daquele bem ou peça nesta loja, hoje (passou bem: um passo a mais; com 3 fios do Fio da Conversa, mais um, sem subir a CD). **O preço de quem passa por pouco (0 a 5):** o mercador segura 2 dos pontos ganhos (1 passo rende 3 pontos, 2 rendem 8), dito na conta antes do dado e no resultado; não abre pergunta (os Dois Pesos não o pagam: o risco deles é a loja notar). **Um passo é 5 pontos** no que a loja paga (nunca acima de 80% pelos bens, 60% pelas peças; pelos bens, também não passa da folga da loja: 8.5) ou no que ela cobra (na compra, nunca abaixo da base: até dois passos). A peça da prateleira só se regateia com a Língua de Feira do Perito em diante (até dois passos). O banco da mina (HB9) segue de pé.
- **Na caixa** (`fala.py caixa XID prazo|paga [DEGRAU]`): mais prazo (pequeno: +2 dias) ou mais paga (médio +25%, grande +50%, na prata que o personagem recebe), a quem pediu. Ganhar muda o pedido; perder deixa como era.
- **Na missão** (`fala.py missao MID`): a paga +50% (grande), a quem a posta, uma vez, nunca acima de 60% da bolsa dele.

### 30.6 A fala da gente no personagem
Quando a gente do mundo pede ao personagem (`fala.py gente PID DEGRAU "o quê" [caminho=]`, SÓ O MESTRE), o script rola a fala dela (o dado dela, uma vez) pela mesma conta do pedido (a Vontade dela, a mão do caminho — o do mercador é o negócio, com a Língua de Feira —, os fios dela, a pena do corpo) contra 25 + 6 por degrau + metade da Vontade dele; **se passa, a mesa diz o preço de recusar** ("recusar custa −2 na opinião dele"; o mercador: "ele baixa 10% se você aceitar agora"), e a pergunta do turno guarda a escolha. **Nada muda no personagem sem a resposta: aceitar ou recusar é sempre do jogador** (o banco, HB8: 200 falas, nenhuma mudou o personagem).


## 31. Os dons e o nível (a parte 2, fase 3)

O contrato é o `projeto/etapa_efeitos/DESENHO.md` (seção 7 e 8.8; o detalhe, `projeto/etapa_efeitos/desenho/D4_dons_e_nivel.md`; as leituras da construção, 12.5). O nível é o da **variante A** (a resposta 3a do jogador: a experiência pelos feitos); os três dons pedidos, na leitura **"toda vez que"**. Os números moram no `tabelas_dons.py` (nenhum número de dom ou de nível fora dele); o `nivel.py` faz a experiência e a subida; o `dons.py`, o resto (o dom raro, o feito primeiro, a jura, a alcunha, o vício, a medida). **A luta sem dom é a de antes, dado por dado** (o B0 da fase confere: as mesmas lutas no motor da fase 2 e no de agora, iguais linha por linha).

### 31.1 A experiência (a variante A)
Todo feito tem um **nível**. Contra o nível de quem fez:

| O feito, contra o seu nível | Experiência |
| --- | --- |
| o dobro ou mais | 40 |
| acima do seu (até o dobro) | 20 |
| de 2/3 do seu até o seu | 10 |
| abaixo de 2/3 | nada |

**100 de experiência = 1 nível** (todo nível pede os mesmos 100). **No máximo 100 por evento e 100 por dia**: nunca mais de um nível de uma vez. A experiência entra **no evento do feito** (a luta, a obra, o grau, a viagem, a missão, o plano do rival), não depois. O personagem humano (com o povo escrito) ganha 25% a mais, dentro dos mesmos tetos do dia (19.1).

| O feito | O nível do feito |
| --- | --- |
| a obra (forja, couro, encanto, alquimia), pela categoria que SAIU | Comum 5 · Incomum 10 · Rara 20 · Épica 40 · Única 80 · Lendária 160; **a primeira de cada categoria, da Rara para cima, conta o dobro** |
| o inimigo vencido (caiu, morreu, fugiu, rendeu-se), para **cada um que o feriu** na luta | o nível dele, dobrado a cada categoria que o conjunto dele passa o seu (pela metade a cada uma abaixo); o conjunto é a maior categoria entre a arma e a armadura do tronco |
| o grau novo de maestria, em qualquer dos 17 caminhos | Iniciante 10 · Treinado 25 · Mestre 50 · Lendário 150 |
| o aprendiz que firma um grau com o seu ensino (o laço "mestre") | o nível do grau dele |
| a missão cumprida | 10, dobrado a cada categoria do alvo |
| o feito do cânone (o Mestre o escreve: `nivel.py canone`) | pequeno 10 · do lugar 25 · da região 50 · do reino 100 · de lenda 200 |
| a primeira chegada a um lugar de povo; a primeira descida a uma masmorra | **10 fixos**, fora da régua |
| o feito primeiro do mundo (31.5) | o da região (50) |

- **Não dão experiência:** o conserto, o ajuste, o jornal, a venda, o treino (dão maestria, que é outra escada), a luta perdida sem ninguém vencido, o bicho que só se colhe.
- **Quem vive de feitos de nível D para logo acima de 1,5 × D:** forjar Comum para de dar no nível 8, Incomum no 16, Rara no 31 (o banco, NV2; bate com o mundo gerado).
- **O ritmo** (o banco, NV1: 300 carreiras desde o Dia 35, nível 5): o ferreiro chega ao 10 perto do Dia 62 e ao 20 perto do 188; o que caça meio a meio, ao 20 perto do 116 e ao 40 perto do 359. **Esse é o ritmo do robô do NV1**, que forja mais de uma obra por dia em 3 de cada 4 dias e não paga a matéria nem a prata (a meta NV1 fica como medida dele). **O ritmo de verdade de um ferreiro que paga o metal** (Ferord no Dia 59, nível 5, 400 rolagens pela régua, com o teto do dia e do evento: `mundo/saidas/d59_ritmo_experiencia.txt`, a junção ao jogo): 1 obra Incomum a cada 10 dias dá o nível 10 perto do Dia 308 e o 20 nunca; 1 por semana, o 10 perto do 233; a Incomum mais barata a cada 3 dias, o 10 perto do 133 e o 20 perto do 1336; 1 Incomum por dia, o 10 perto do 83 e o 20 perto do 489; a toca dos goblins e a caça no ermo, um dia sim outro não (vencendo toda luta), o 10 perto do 73 e o 20 perto do 109. A obra sozinha sobe devagar; a luta e a missão sobem depressa.
- **A gente do mundo:** quem luta numa luta que volta ao estado ganha o que a régua dá, no mesmo evento "luta"; os rivais, pelo plano cumprido (a masmorra limpa, o chefe, o dragão, a missão: um feito do nível do alvo, para cada um do grupo); ninguém sobe sozinho. Na **entrada da fase** todos começam com experiência 0 no nível que têm: o que já fizeram não conta para trás.

### 31.2 A subida
Fechou 100: **+1 nível** (e o quarto de PV de sempre, 1.2) e **1 ponto de atributo** (com o Sangue Largo, 2, até +20 a mais na vida).
- **O PV acompanha o máximo** (a conferência do Dia 59): quando a subida levanta o PV máximo (2 × Vigor + nível ÷ 4: o quarto de PV a cada 4 níveis; 2 de PV por ponto posto em Vigor, seja pela ordem, pelo `poe`, pelo `par` ou pelo molde do NPC), o PV atual sobe o mesmo tanto, no mesmo evento, sem passar do máximo. De vida cheia, fica cheia; ferido, sobe o mesmo tanto (como o Sangue Largo do talento, 2 de PV por ponto de Vigor).
- **O par do caminho:** o ponto vai a um dos dois atributos do caminho do feito que fechou o nível: fio Agilidade·Força · haste e peso Força·Vigor · tiro Agilidade·Percepção · **forja Força·Vigor** · **couro Agilidade·Vigor** · caça Percepção·Agilidade · coleta Percepção·Vigor · comércio Vontade·Percepção · cura, encanto e arcano Afinidade·Vontade · alquimia Afinidade·Percepção · manha Agilidade·Percepção · fé Vontade·Vigor · verde e a estrada Vigor·Percepção · pacto Vontade·Afinidade · a luta, o par da arma usada (sem arma, Força·Vigor) · a missão e o feito do cânone, **qualquer um**.
- **A ordem que vale sempre:** `nivel.py par forja=Vigor fio=Força missao=Vigor` (troca quando quiser; `par limpa` tira). Com ordem, o ponto vai sozinho e a MESA só relata ("o ponto foi para Vigor, pela sua ordem"); sem ordem (ou se ela não cabe), o ponto fica **por pôr** e a MESA pergunta: `nivel.py poe ATRIBUTO`. O NPC põe pelo molde.
- **A metade:** nenhum atributo recebe mais da metade dos pontos de subida já postos, **arredondada para cima** (os dois primeiros são livres; com 3 postos, até 2 num atributo). **O teto:** a subida não leva atributo acima de 100 (o ponto que não cabe vai ao outro do par). **O Couro de Bigorna:** o ponto em Força ou Agilidade custa dois pontos e gasta o par dos dois. Com um ponto só do par Agilidade·Força (ou de um par em que o outro atributo não cabe, pelo teto ou pela metade), ele fica **preso**: espera o próximo nível, que traz o ponto que falta, e a linha do nível diz "espera o próximo nível (o Couro de Bigorna: Força e Agilidade custam dois)"; não vira pergunta (a conferência do Dia 59). **O Couro escondido se mostra quando o fardo pesa** (o conserto E): o fardo age em segredo, como o ganho, e nenhuma frase, linha da MESA ou recusa diz o nome do dom nem o custo dobrado antes de ele se mostrar. Ele se mostra (a marca, no mesmo evento, uma vez só, e a frase "há alguma coisa em NOME: o Couro de Bigorna (...; o fardo: ...)" ao lado da do ponto) no primeiro evento em que o custo dobrado muda o que acontece com um ponto de subida: a subida, o `poe` ou o `par` que deixa um ponto preso; a ordem do par (no NPC, o molde) que pedia Força ou Agilidade e não foi porque o ponto custa dois; o ponto em Força ou Agilidade que gasta os dois pontos; e o `poe` em Força ou Agilidade sem os dois pontos, que não recusa calado: grava um evento "nivel" só com a marca (nenhum ponto muda) e diz "o corpo de NOME não aceita: é o Couro de Bigorna (...). Força e Agilidade custam dois pontos de subida; NOME tem 1. O ponto fica por pôr."; mostrado o dom, a recusa é a de sempre. O NPC leva a marca do mesmo jeito, sem frase para o jogador. No save velho com o ponto preso e o dom ainda escondido, o texto diz só "espera o próximo nível", sem o nome.
- **O gravador amarra o nível** (fora do evento do Mestre, do gera, do talento e da entrada): de 1 a 100 de experiência por evento; o nível só +1, só no evento do feito, com os 100 fechados no mesmo evento e os pontos dele (1; com o Sangue Largo, 2); os pontos só com o nível que sobe. No teto do nível (500, desde o turno 48; era 300), a experiência para em 99.
- **A Lei do Valor vê a subida** (o Dia 310): os pontos de subida moram à parte (`marca.postos`), e a forja e o couro leem o atributo inteiro (7.3; o banco, NV5 e NV6).
- **O item decide:** o nível 40 contra o 5 de peças iguais (a mão igual) vence perto de 62% (o 40 pelo molde) e 68% no pior que o par e a metade deixam; contra o 5 de arma uma categoria acima, perto de 10% (o banco, NV3 e NV4).

### 31.3 O dom raro (14)
**Um por pessoa.** Nasce com ela (o d1000 do mundo, pela semente: até 20; os rivais e o personagem rolam dois e vale o melhor: 2% do povo, 4% dos rivais e do personagem; peso 3 no dom que combina com a vida dela, a luta ou o ofício) ou **desperta por um feito dela** (abaixo: a conta anda em `marca.desperta`; uma vez na vida, só em quem não tem dom raro; "algo acordou em você", já mostrado). Quem já existia na entrada da fase rolou uma vez, num evento **"talento"** (rolagem oculta: só o SÓ O MESTRE diz quem).
- **Escondido até se mostrar:** entra no dado, não na conta da mesa. Os que mudam o que se vê (o Sangue Largo, o Peso, o pé, o Olho de Liga) **se mostram na primeira vez que agem**; os outros, **quando decidem** (o golpe, o teste, a obra que, sem ele, sairia de outro jeito). O rito de **ler** (`magia_mundo.py ler dom PID`) o mostra.
  **Nem nos números da MESA** (a conferência do Dia 59): a ficha do personagem não conta o fôlego do Fôlego de Mula nem a pele do Couro de Bigorna; o painel da luta mostra o fôlego sem os +2 do Fôlego de Mula até ele decidir (daí, o de verdade); a linha do NÍVEL não põe na "subida posta" os pontos do Sangue Largo de nascença (esses pontos são atributos de verdade, que a pessoa tem desde que nasceu: a ficha os mostra, com o PV e o acerto que dão; o que fica escondido é o dom; o dom posto sem pontos de nascença, como pelo evento do Mestre, não apaga a subida que o jogador pôs); a linha da ferida (a MESA e o `corpo.py ver`) diz os dias de repouso sem o dia a mais do Osso Duro escondido (o sarar conta com ele: o fardo age em segredo até o dom se mostrar).
  **A Mão de Ourives** (e a Fome de Crescer no ofício do desejo) escondida: o prumo dela entra no dado da obra, não na régua nem no prumo que a mesa mostra; mostra-se na obra que, sem ela, sairia com menos efeitos ou cheios ("sem o dom, a peça saía com N efeitos"), e aí o texto da faixa conta o prumo dela ("com o prumo 2, contam N"); na obra em que ela não decide, o texto da faixa (a mesa e a história da peça) é o de sem o dom. **O Olho de Liga** escondido se mostra no primeiro olhar numa peça da loja (comprar ou vender): a leitura e o fardo, no mesmo negócio; antes, a conta da mesa não mostra o fardo (a prateleira diz o preço sem ele, e a recusa por falta de prata também, na compra e na venda à loja sem prata, sem mostrar o dom); mostrado, a prateleira diz o preço que a compra cobra, com o fardo, e a parte das peças o desconta (40% vira 37,5%).

| Dom | O que faz | O fardo | Desperta por |
| --- | --- | --- | --- |
| o Sangue Largo | cada subida dá 2 pontos, até +20 a mais na vida | a fome sobe a cada bloco, não a cada 2 (pede duas refeições por dia: quem trabalha a jornada paga; quem ganha 2 de prata por dia, não) | cinco níveis fechados, do nível 40 em diante, por feitos de nível pelo menos o dobro do seu |
| o Peso da Mão | a técnica de dano que acerta põe 1 peso (até 3; da Roda, o fecho); cada peso, +20% em todo golpe (o grupo DOM); o turno em que golpeia sem acertar técnica tira 1; um turno sem golpe tira todos | no fim da luta, +1 de cansaço por peso | 30 técnicas de dano que acertam, em lutas de dureza 3 ou mais (as mesmas que põem peso: da Roda, só o fecho) |
| o Pé que Cresce | as fugas que contam fazem o pé (31.4) | −2 na coragem; da 3ª fuga vista, a alcunha ruim "o Pé-de-Vento" | 3 fugas que contam, de lutas de dureza 4 ou mais |
| o Couro de Bigorna | a armadura protege um décimo a mais; a pele conta como couro Comum onde não há peça | o ponto de subida em Força ou Agilidade custa dois (escondido, o fardo age em segredo e mostra o dom no primeiro evento em que muda o que acontece com um ponto: 31.2; o conserto E) | levar 40 golpes que tiram PV em lutas de dureza 3 ou mais, e viver |
| o Osso Duro | a primeira ferida grave de cada dia vira leve | a ferida sara com um dia de repouso a mais | viver a 5 feridas graves |
| o Peito de Carvalho | +4 na coragem | quebra fugindo, não se rendendo | ficar de pé até o fim em 5 lutas de dureza 4 ou mais |
| o Sono de Lebre | nunca é surpreendido (age na primeira rodada; o golpe pelas costas e o susto do bote não o pegam) | a cama tira 2 de sono por bloco, não 3 | ser surpreendido em 3 lutas e viver |
| o Olho de Gato | no escuro, o golpe perde só a metade (o tiro, inteiro); com o que Voltou do Fundo, vale o maior | no calor, −1 no tiro | vencer 8 lutas no escuro |
| o Fôlego de Mula | +2 de fôlego máximo | a fome sobe 1 a mais por dia | vencer 8 lutas de 6 rodadas ou mais |
| o Sangue Quente | abaixo de metade do PV, +3 no acerto | abaixo de 1/4, recuar ou guardar apaga o +3 e dá +1 de cansaço (o NPC não recua) | vencer 3 lutas abaixo de 1/4 do PV |
| a Voz de Comando | os aliados a 3 casas: +2 na coragem | quem pode escolher alvo o escolhe primeiro | vencer 5 lutas com 3 ou mais do seu lado, sem perder nenhum |
| o Olho de Liga | lê a categoria, os efeitos e o dono de uma peça só de olhar (a saída do negócio diz o que ele leu) | a loja paga 2,5 pontos a menos e cobra 2,5 a mais pelas peças | negociar 30 peças em loja |
| a Mão de Ourives | prumo +2 na forja e no couro (só nos efeitos) | o conserto e o jornal contam metade dos blocos para a maestria | 10 peças de 3 efeitos ou mais, da própria forja |
| a Fome de Crescer | o desejo declarado (`dons.py desejo CAMINHO "frase"`): os blocos desse caminho rendem um degrau de talento acima (nunca além do Prodígio); se o caminho do desejo é a forja ou o couro, em vez do degrau, prumo +2 nas obras desse ofício, só nele (com o desejo noutro caminho, nenhum prumo) | cumprido ou trocado o desejo, apaga para sempre | firmar 3 graus de maestria |

- **Nenhum dom raro de luta passa de um grau de maestria** (o Grande Dom, no mesmo cenário: o banco, DN1, nos níveis 10, 20, 50 e 150). **Nenhum dom toca a categoria da obra nem a escada:** o prumo dos dons soma só na faixa, com o das ferramentas e das habilidades, até 5 (o banco, B2).

### 31.4 Os três pedidos ("toda vez que")
- **O SANGUE LARGO** ("toda vez que sobe de nível, ganha 2 atributos"): cada subida dá 2 pontos, até +20 a mais na vida, pelo par, pela metade e pelo teto. Se mostra na 1ª subida, dizendo que para em +20 (o que veio do evento talento também: a frase da subida diz que ele se mostrou); daí a mesa mostra o contador ("o Sangue Largo: +12 de 20"). Quem nasce com ele traz os pontos do nível que já tem (até +20), contados como de subida (escondido, a linha do NÍVEL não os mostra como "subida posta"; a ficha mostra os atributos).
- **O PESO DA MÃO** ("toda vez que usa uma skill de dano, 20% a mais de dano"): a **técnica de dano** é o golpe de uma habilidade de batalhar que soma dano ou dado (o fecho da Roda, a declarada, o trunfo no dano, o Golpe de Voto, o golpe no Rito de Veia; a batida da Roda, não: nem no peso, nem na conta do Peso desperto, a leitura do Mestre na conferência do Dia 59). Cada uma que acerta põe 1 peso, até 3; cada peso, +20% em todo golpe; **o turno em que ele golpeia sem acertar técnica de dano tira 1 peso, e um turno inteiro sem golpear tira todos**; no fim da luta, +1 de cansaço por peso. (O conserto da fase 3: com a batida da Roda a pôr peso e sem o turno que tira 1, o Peso passava do Grande Dom com a Roda e com os Trunfos; o DN1 mede o pior que se joga. Os Trunfos do Grão-Mestre no nível 150 ainda passam: o ABERTO de DESENHO 12.5.)
- **O PÉ QUE CRESCE** ("toda vez que foge, consegue ir mais"): as **fugas que contam** (sair da luta, fugir pela moral de uma luta em que corria perigo, passar no teste de fuga da estrada ou da caça; **uma por dia**) fazem o pé: de 0 a 2, +1 casa no recuo e +2 no teste de fuga · de 3 a 9, e o golpe livre contra ele −4, +4 · de 10 a 24, +2 casas, +6 · 25 ou mais, +8, e na estrada o salteador a pé não o alcança. **O pé vale só no turno em que ele não golpeia nem atira.** O banco (DN4): quem recua desde o começo sai da luta em 91% com o pé (50% sem); quem recua quando a luta vira cai ou morre em 23% com o pé (38% sem), e a vitória fica igual (27% e 28%).

### 31.5 Os dons de feito primeiro (11; 7 por mundo)
**O primeiro do mundo a fazer** ganha o dom, para sempre; ninguém mais (`mundo.feitos`: o dono, o dia). **Os 7 que valem** num mundo saem da semente (nada se grava; o SÓ O MESTRE os mostra: `dons.py mestre`); a crônica já fechou 1 ou 2 deles (o morto que os fez primeiro, numa linha da crônica). **Até dois por pessoa:** o terceiro feito dá a experiência (a da região) e a alcunha, não o dom. O feito vira notícia, e a alcunha anda com ela.

| O feito | O dom |
| --- | --- |
| matar sozinho um bicho de grau C ou maior com uma arma que ele mesmo forjou | **A Mão que Fez**: +2 no acerto com as armas da própria forja (no teto de +8) |
| sobreviver a uma luta contra quem tinha o conjunto duas categorias acima (e o feriu) | **O que o Ferro Não Matou**: o golpe que o derrubaria o deixa com 1 PV (o salvamento de 1 PV é um só por dia, venha de onde vier) |
| fazer render um bando inteiro (3 ou mais) sem matar nenhum (ele os dobrou: feriu algum deles, ou usou a Voz) | **A Voz que Dobra**: com 1 ação (a ordem `dobrar`), todo inimigo a 3 casas testa a coragem contra 24 |
| firmar três que rolavam a morte, no mesmo dia | **As Mãos que Puxam**: com 1 ação (`puxar ALIADO`), quem caiu colado fica estável e para de sangrar |
| andar todas as estradas do mapa | **O Pé de Estrada**: cada trecho leva 1 bloco a menos (no mínimo 1); o bando da estrada não o surpreende |
| vencer de mãos nuas quem empunhava arma Rara ou melhor | **O Punho de Malho**: as mãos batem como maça da categoria da melhor peça que veste, até Rara |
| vender numa loja, por 1.000 de prata ou mais, uma peça que ele forjou | **O Nome de Praça**: a loja paga 5 pontos a mais pelas peças da forja dele (até 60%) |
| forjar uma peça com o núcleo de um bicho que ele mesmo matou | **O Laço de Núcleo**: essa peça nasce com +1 efeito (no teto; a sobra enche) |
| forjar uma peça com 4 efeitos ou mais | **O Fogo Guardado**: numa obra por dia, prumo +5 |
| descer ao último nível de uma masmorra (a sala do fundo) e voltar sozinho | **O que Voltou do Fundo**: na masmorra, o escuro não pesa no golpe (no tiro, metade); +4 para achar armadilha |
| ferir um dragão e viver | **O Lambido do Fogo**: o fogo (o sopro do dragão de fogo, a brasa, o feitiço de fogo; o bafo do verme e da serpe, não) tira dele um terço a menos |

- Nenhum dom de feito de luta passa de dois graus de maestria (o dom +4: o banco, DN2).

### 31.6 As juras (6)
Uma regra trocada por um preço absoluto. **Uma por pessoa**, escolhida em cena, **diante de um santuário ou de uma testemunha com nome** (`dons.py jura CHAVE [testemunha=PID]`, um evento "jura").

| Jura | O que dá | O preço |
| --- | --- | --- |
| a Mão Certa | o golpe e o tiro que erram por 1 a 5 acertam | na luta, o dado dele nunca explode nem dá crítico (o do golpe, do tiro, do feitiço e da coragem) |
| o Corpo de Pedra | não sangra, não se envenena (o veneno do bicho, da lâmina e do feitiço), a perna ferida não o derruba, a ferida do tronco não lhe tira fôlego | nunca recua, nunca foge (na luta, na estrada, na caça, na masmorra), nunca se rende (a ordem `render`, 3.16) |
| o Sangue no Feitiço | o feitiço custa uma ferida leve no braço em vez da Mana (−2 na Conjuração, como toda ferida no braço) e sai um grau acima no efeito (o dado um degrau acima: 1d8 → 2d8 → 2d12 → 3d12; o prazo, uma rodada a mais; nunca acima do grau 4); na luta e fora dela (a conferência do Dia 59: o `lancar` de fora da luta, a cura, a bênção e a seiva, não pede nem tira Mana: abre a ferida leve no braço, e a cura sai com 2d8; o conserto E: a luz da masmorra também, uma ferida leve por bloco em que arde, 17.4) | a Mana dele não volta sozinha, nem na luta, nem dormindo, nem em casa (só a poção e o rito: a prece, o rito no escuro); os ritos (ler, a praga, a água benta, benzer a arma, quebrar a maldição: 14.5) não são feitiço e seguem custando Mana; e a Mão no Rito não devolve, do longo perdido, a Mana que o braço pagou |
| o Nome Calado | nenhum feito dele vira notícia (nem o plano do rival, nem o torneio), nenhuma peça leva o sinete, a cobiça pela peça alta não o acha | nunca tem alcunha nem fama; a loja paga a ele como a um estranho |
| o Ferro Dado | prumo +4 na forja e no couro (só nos efeitos) | nunca vende nem troca o que forja: dá, ou guarda |
| a Última Guarda | com um aliado caído na luta, +2 no acerto e não testa a coragem | não recua nem foge enquanto houver um caído vivo do seu lado |

- **A ordem que quebraria a jura não é recusada: a luta PARA e pergunta** ("(a) quebro: `Nome: recuar quebra` · (b) fico"); a ordem do grupo, também (`grupo: recuar quebra`: todos recuam · `grupo: recuar fica`: quem jurou fica); fugir na estrada e na caça com o Corpo de Pedra, também (`viagem.py fugir quebra`, `caca.py fugir quebra`), e recuar na masmorra diante de quem apareceu, e o `atacar passagem`, que recua à boca (a conferência do Dia 59: `masmorra.py recuar quebra`, `masmorra.py atacar passagem quebra`; o recuo da armadilha não pergunta); **a ordem do grupo que quebraria a jura de um aliado para e pergunta também fora da luta** (a conferência do Dia 59: na estrada, na caça e na masmorra, a jura de quem vai junto também; com o "quebro", a de cada um que jurou quebra no evento da fuga, e quem viu é o resto do grupo); render-se com o Corpo de Pedra, também (`Nome: render quebra`: a jura quebra quando ele se rende); a venda da peça da própria forja com o Ferro Dado, também (`mercado.py vender ID quebra`). **Na luta, a jura quebra quando o recuo acontece**, não na ordem (trocada a ordem antes de agir, ou acabada a luta, ela fica). **Quebrar:** o ganho acaba, quem viu lembra −2, aquela jura não se faz de novo, e vem a alcunha ruim ("o Perjuro"). O robô que jurou guarda a jura (não recua; com a moral quebrada, fica acuado). **Desfazer por vontade** custa um ano de vida (`dons.py desfaz ano`: a idade +1, até a que o povo vive) ou um núcleo Épico ou melhor (`dons.py desfaz nucleo=ID`: o núcleo dele some; o que está dentro de uma obra aberta não paga: largue a obra antes, `oficio.py larga OBRA`), cobrado no mesmo evento (o gravador recusa o desfaz sem o preço, e com o núcleo de uma obra aberta), sem a vergonha. O registro da jura só o Mestre apaga (e a quebrada fica fechada). A gente do mundo que luta nasce com uma jura em 1 de cada 100.

### 31.7 As alcunhas
Nascem de um **feito público que vira notícia** (a obra Única ou maior, a masmorra limpa pela primeira vez, o dono de uma frente morto por ele (a pessoa; ou o bicho, na frente de dono "esp:BICHO@LUGAR", os sumiços e o nêmesis bicho, morto por ele naquele lugar), o chefe de masmorra dono de frente, o dragão, o torneio, o feito primeiro; o nome de **Mata-...** é o substantivo de quem morreu: Mata-Guardião, Mata-Bruxa, Mata-Xamã, Mata-Lobisomem, não a última palavra do nome; a ruim: alguém da guarda morto por ele, o Peito de Carvalho que se rendeu (e −2 em quem viu), a fuga vista pela terceira vez, a jura quebrada; o cepo por furto, ou o segundo flagrante) e **andam com a notícia**: onde ela chega, quem tem nome lembra "ouviu falar de NOME, ALCUNHA" (o conserto E: quem viu, e já lembra o que viu, no mesmo evento, a rendição do Peito de Carvalho ou a jura quebrada, não ganha também o "ouviu falar" da mesma alcunha, nem onde a notícia chegar depois). **Até 3** (a nova, boa ou ruim, tira a boa mais velha; com as três ruins, a ruim nova toma o lugar da ruim mais velha; a ruim sai com um feito bom no mesmo lugar, na hora, ou depois de um ano, na virada da semana). A boa se recusa (`dons.py alcunha tira NOME`); a ruim, não. **A alcunha de ofício** (o Ferreiro da Única...) faz a loja daquele lugar, onde a notícia chegou, pagar 2,5 pontos a mais pelas peças da forja dele. As Lendas nascem com 1 ou 2 alcunhas da crônica; os veteranos, com uma, metade das vezes. A Jura do Nome Calado: nunca há alcunha.

### 31.8 Os vícios de ofício (17)
Um jeito pequeno que o caminho deixa **no Treinado** (o vício entra no mesmo evento em que a mão chega lá, se há vaga). **Três vagas, +1 no primeiro Mestre**; trocar leva um dia na oficina do caminho (`dons.py vicio CHAVE,CHAVE`).

| Caminho | O vício | O que faz |
| --- | --- | --- |
| fio | o corte limpo | a ferida que ele abre sangra 1 rodada a mais |
| haste | o cabo comprido | +2 no golpe livre do alcance |
| peso | o pé plantado | +2 contra ir ao chão (a resistência à carga de pernas) |
| tiro | o olho que mede o vento | a chuva e o vento tiram 1 a menos no tiro |
| forja | o olho do fogo | lê a categoria e a durabilidade de toda peça de metal à vista; o conserto rende 2 a mais por bloco |
| couro | a costura dupla | a armadura de couro que ele veste perde 1 de durabilidade a menos por luta |
| caça | o rastro fresco | +1 no rastro |
| coleta | a mão que acha | +1 na coleta |
| comércio | a primeira venda | +1 ponto no que a loja paga, na primeira venda do dia |
| cura | a atadura firme | a atadura corta 1 filete a mais |
| alquimia | a dose certa | a poção de cura que ele dá (ou bebe) cura +1 |
| encanto | a runa paciente | o encanto que falha tira 5 de durabilidade a menos |
| manha | o pé de gato | +1 para andar escondido |
| arcano | a reserva | +1 de Mana máxima |
| fé | a reza curta | o primeiro feitiço da fé de cada luta custa 1 de Mana a menos |
| verde | o cheiro do mato | no ermo do laço, o bicho não o surpreende |
| pacto | a praga comprida | o mau-olhado dele dura 1 rodada a mais |

### 31.9 As medidas e o sinal
O script conta, **toda semana** (um evento "medida"), duas medidas do mundo: **as feridas graves vividas** e **as estradas andadas**. Quem lidera uma delas no fim da estação leva o **SINAL** da seguinte (e a notícia): **O Couro Mais Cortado** (a primeira ferida grave de cada luta vira leve) e **O Pé Mais Andado** (nunca é surpreendido na estrada).
- **Os rivais andam estradas** (a leitura do Mestre na conferência do Dia 59; o botão: `tabelas_dons.MEDIDA_ESTRADAS_RIVAIS`): o plano que leva o grupo a um lugar (a masmorra, o ermo do chefe, a missão: a masmorra que se limpa, a toca da horda, onde está o dono da frente ou o dragão, o ermo da caça, o lugar que se investiga; a forja, na capital) põe em `marca.andou` de cada um do grupo as estradas do caminho mais curto da casa até lá (se o destino não fica numa ponta de estrada, o lugar de povo da região dele), no evento que fecha o plano. É só a conta das estradas: não dá experiência nem é primeira chegada (o descanso e a caça para viver ficam em casa). Sem isto, só o personagem enchia a medida, e o sinal saía de graça para ele com as 2 estradas de antes da regra. Medido numa cópia do save do Dia 59, com Ferord parado até o Dia 93: no Dia 92, Raul lidera com 5 estradas (Ernesto, Aerion e Drastum, 3; Ferord, 2) e leva o sinal.
- A medida e o sinal da semana são o mundo andando sozinho: não entram nos fatos do turno do RETOMAR (a notícia do sinal anda pelas notícias).

### 31.10 A gente do mundo e a conta rápida
- O mundo gerado nasce com os dons pela semente (o acaso do gerador não anda): o dom raro de cada um, os vícios de quem é Treinado, as alcunhas das Lendas e dos veteranos, a jura rara; e a crônica fecha os feitos primeiros dela.
- **A conta rápida** (`conta.py`, a luta de longe dos rivais) leva, por cima da curva, o que o dom de luta, o dom de feito e a jura valem no duelo de iguais (os pontos do banco, `tabelas_dons.DOM_PONTOS`), como a acesa da fase 2.
- O rival que perde e volta com ferida grave conta a grave vivida (a medida e o Osso Duro desperto); o Osso Duro dele também salva a primeira grave do dia.

### 31.11 Os dados e os verbos
- A pessoa: `experiencia` (0 a 99), `pontos` (os de subida por pôr), `dom_raro`, `dons_feito` (até 2), `juramento` ({chave, dia, onde, testemunha?; quebra ou desfeita}), `alcunhas` ([{nome, boa, dia, tipo, oficio?}], até 3), `vicios` (as chaves). Na `marca`: `xp_dia`, `postos` (os pontos de subida por atributo), `par` (o par de cada ponto por pôr), `ordem_par`, `raro_visto`, `raro_n` (o contador do Sangue Largo e do pé), `desperta`, `desperto`, `usos` (os de dia dos dons de feito), `fuga_dia`, `fugas`, `graves`, `osso`, `primeiras` (as categorias de obra já feitas), `conheceu`, `desceu`, `desejo`, `juras_fechadas`. O mundo: `mundo.feitos` (o feito primeiro: o dono, ou o morto da crônica) e `mundo.medidas`.
- Os verbos (`estado.py`): `['pessoa', id, 'experiencia', 'soma', n]` · `['pessoa', id, 'nivel', 'soma', 1]` (no mesmo evento em que a experiência passa de 99, e ela volta 100) · `['pessoa', id, 'pontos', 'soma', n]` · `['pessoa', id, 'atributos.A', 'soma', 1]` (o ponto de subida: o par, a metade, o teto; o `poe` é a base, do Mestre) · `['pessoa', id, 'dom_raro', 'poe', CHAVE]` (fora do gera, do talento e do Mestre, só pelo desperto: a conta fechada; o Mestre o tira com `None`) · `['pessoa', id, 'dons_feito', 'junta', CHAVE]` (com o feito do mundo no mesmo evento) · `['pessoa', id, 'juramento', 'poe'|'quebra'|'desfaz', ...]` · `['pessoa', id, 'alcunha', 'junta'|'tira', ...]` · `['pessoa', id, 'vicio', 'poe', [CHAVES]]` · `['mundo', 'feitos', CHAVE, 'poe', {quem, dia, ev, dom}]` (o feito com dono recusa o segundo, fora do evento do Mestre). Os eventos novos: **"nivel"**, **"jura"**, **"vicio"** e **"medida"**.
- **Os tipos de evento** (o gravador recusa fora deles): a experiência e os pontos, nos eventos do feito (luta, forjar, encantar, alquimia, treinar, viagem, masmorra, missao, rival, mestre, nivel, venda, despojo, cacar), e o nível que sobe também; o ponto de subida sem pontos, só no gera, no talento e na entrada (o Sangue Largo de quem nasce, um ponto por efeito, cada um dentro da metade); a jura, em jura, gera, mestre, entrada (quebrar: também luta, venda, viagem, cacar, coletar e, desde a conferência do Dia 59, masmorra; desfazer, com o preço no mesmo evento: a idade +1, que o evento "jura" aceita só com o desfaz, ou o núcleo que some); o vício, nos do feito, em vicio, gera e entrada.
- **A entrada da fase** (`estado.py entrada 3`, uma vez, no mesmo commit): a gente viva recebe, pela semente, os vícios e as alcunhas (e a jura rara); o personagem, o vício do caminho em que é Treinado; todos com experiência 0; os feitos primeiros da crônica entram no mundo (e na crônica); logo depois, o evento "talento" (o dom raro de quem já existe, oculto).

### 31.12 A mesa
- Em "Você": a linha do NÍVEL ("NÍVEL 7 · 60 de 100 de experiência (hoje 40 de 100) · pontos por pôr: 1 (em Força ou Vigor) · ordem do par: forja → Vigor") e a dos DONS (o dom que já se mostrou, com o contador; os dons de feito; a jura; as alcunhas; os vícios com as vagas). A subida e o dom que se mostra aparecem na saída do ato ("algo mudou em ...", "algo acordou em ...", "há alguma coisa em ..."): na luta, na obra (a forja, a alquimia, o encanto, e a peça do encanto: o amuleto e o foco), no grau novo (o treino, o ofício, a caça, o comércio, a magia, a manha; a manha também lá dentro da masmorra: o bloco, abrir, desarmar), no feito do cânone, na loja (o Olho de Liga); a da missão vai às notas do turno. (A conferência do Dia 59) **A frase é uma só, sobre toda a experiência do evento**: a do ato e a do feito primeiro que ele fecha (a luta, a obra, a chegada, a venda, a volta do fundo), e a conta dela é a da linha do nível; os graus que sobem de uma vez saem juntos, com a experiência de todos numa frase só; o grau que firma depois do evento (o comércio na venda e na compra de peça, o Mestre na obra que é o feito dele) sai depois da frase do evento, e a última conta que se lê é a do estado (quando nenhuma frase do evento vem depois da linha da obra, como no teto do dia cheio, na gravação que falha e na obra do NPC, o grau vai na mesma linha, sem repetir o ponto; com uma frase do evento, a experiência, o feito primeiro ou o dom que acordou, o grau vem por último, numa linha só dele: a junção ao jogo); o ponto que a ordem já pôs não aparece como por pôr. Na volta da luta, a linha do PV do personagem diz o PV que o estado guarda, com o da subida. Os PONTOS POR PÔR sem ordem que os cubra viram pergunta do Mestre no 🎯 do turno (o ponto que o Couro de Bigorna prende, que "espera o próximo nível", não vira).
- No SÓ O MESTRE (`dons.py mestre`): os feitos primeiros que valem neste mundo, o que pede cada um dos abertos ("o primeiro a ...") e quem tem os fechados (o conserto E: a MESA leva só os nomes dos abertos, e no fim a dica "(o que cada um pede: `dons.py mestre`)"; quem tem os fechados, o "o primeiro a ..." dos abertos e o que pediam os fechados saem só no comando, porque a MESA tem de caber: os 8.000 bytes da MESA de prova do banco da caça e os 22 KB da MESA e do RETOMAR do robô do banco do ano); o dom raro de quem está com o personagem (escondido ou não); a conta do dom desperto do personagem; quem lidera cada medida; e, só no comando, **a pista de cada dom raro** (a frase do feito que o desperta, "dizem que quem foge três vezes de luta brava acorda com o pé mais leve"), que o Mestre usa como boato, uma de cada vez, nunca a lista (DESENHO 7.5 e 7.10; a conferência do Dia 59). `dons.py mestre todos`: o dom raro de toda a gente viva (o nome, o dom, se está escondido, onde está). O dom raro que o evento "talento" deu vai às notas do turno uma vez, e mora no `mestre todos`; o evento do Mestre que põe ou tira um dom raro é segredo (vai ao SÓ O MESTRE do RETOMAR).

## 32. Os doze atributos (a etapa dos atributos)

32.1 **A regra dos doze.** Vale no save que passou pela **entrada** (`python3 atributos.py entrada`, um evento "entrada", uma vez: o marco `mundo.oculto['entrada/atributos']`) e no mundo que o `gera.py` faz (ele nasce com o marco). No save sem o marco, tudo segue como antes: os seis novos se leem 50, o ponto do nível vai ao par de antes, ninguém ganha uso, e o que pede um atributo novo (o ponto, a ordem) recusa com a frase da entrada. A vila de teste (`vila_teste.py`) nasce sem o marco; para jogar nela pela regra nova, roda-se a entrada.

32.2 **O nascer.** Quem nasce no mundo dos doze ganha os seis novos pelo **dado do mundo** (chave por pessoa): 34 + 2d10 cada (de 36 a 54, em volta de 45), **+10 nos dois do papel** (a taverneira, Carisma e Empatia; o velho, Sabedoria e Inteligência; o mercador, Astúcia e Carisma; o sacerdote e o curandeiro, Sabedoria e Empatia; o ferreiro e o coureiro, Inteligência e Sabedoria; o guarda, Astúcia e Sabedoria; o ladino, Astúcia e Sorte; o aventureiro, Astúcia e Sorte; a lista inteira na página), mais os do povo (19.2: o Carisma do meio-orc, a Sorte do pequenino), e os pontos do nível pelo **molde dos novos** (+0,02 por nível em cada um; a Sorte, nada). O personagem nasce pelo dado e pelo **berço** (o da forja é ferreiro: Inteligência e Sabedoria), sem os pontos do nível. A gente gerada para a luta (`pessoas.padrao`) leva 45 em cada novo, mais o molde, sem dado; quem chega à luta com os seis de antes inteiros na ficha (o bicho, a ficha do cenário) fica só com os seis dele.

32.3 **As portas novas.** Todas pela conta de sempre. **"Soma por cima"** é um termo a mais no que já existe: (atributo − 50) ÷ 5, para baixo, de −4 a +10. Com 50, o número é o de hoje.

| Atributo | Onde entra |
| --- | --- |
| **Inteligência** | **a obra** (a forja e o couro, 7.3): a MATÉRIA · **a receita** do jogador (`oficio.py receita`) guarda até 4 efeitos com Inteligência 50, mais (Inteligência − 50) ÷ 20 (cortado na direção do zero), nunca menos de 2 (antes da etapa a receita não tinha teto; o resto da lista fica escrito, sem valer) · **o estudo**: os blocos para aprender um feitiço, a técnica do livro e o ensino de um mestre caem 2% por ponto acima de 50 (até 40%) · **investigar** uma frente: soma por cima · **a leva da alquimia**: soma (Inteligência − 50) ÷ 10, de −2 a +5 (a régua da bancada: o peso do atributo não mexe na obra) · **a Conjuração do arcano fora da luta**: soma por cima |
| **Sabedoria** | **a obra** (7.3): o PROCESSO · **a Conjuração da fé e do verde fora da luta**: soma por cima · **tratar a ferida**: meio dia de repouso por passo da soma por cima (nunca menos de meio dia) · **a cura fora da luta**: soma por cima no dado (nunca abaixo de 1) · **a estrada**: acampar e dormir no chão tiram 1 de cansaço a mais por bloco a cada 20 acima de 50 |
| **Carisma** | **vender**: a loja paga 1% a mais a cada 5 acima de 50 (até +10%; abaixo de 50, a menos, até −5%), nos bens e nas peças; a prata sai da caixa da loja (a loja sem prata não paga) · **a opinião**: o fato bom que a cena grava pesa +1 quando quem o causou tem Carisma 70 ou mais · **a conversa** (`fala.py`): no jeito manso, o Carisma soma por cima (a Vontade segue a base) |
| **Astúcia** | **comprar**: os 10% a mais da loja caem 1% a cada 5 acima de 50 (até 0%) · **a barganha** (o regateio, o negócio da fala): soma por cima · **fugir** na estrada: soma por cima · **o furto e o engano** da manha: soma por cima (o engano ainda não existe; quando entrar, ela já soma) |
| **Empatia** | **aprender com um mestre**: soma por cima nos blocos (mais 2% por ponto acima de 50, junto com a Inteligência, até 40%) · **o pedido ganho**: o fato bom de quem foi ajudado (o metal que faltava, a missão paga) pesa +1 com Empatia 70 ou mais · **ler o querer**: com Empatia 70 ou mais, a MESA diz o querer da semana de quem está no mesmo lugar (até 4) |
| **Sorte** | **a obra** (7.3): o ACASO (em dobro) · **o achado**: a coleta que passa rende 1 a mais (do que o ermo ainda tem) com a chance (Sorte − 40) ÷ 400 por bloco; o despojo e o tesouro, a mesma chance de 1 de matéria a mais (a prata, nunca); pelo dado do mundo · **o raro do mundo**: com Sorte 70 ou mais, a chance do dom raro de quem nasce vezes 1,5, e o dom que desperta pede os feitos ÷ 1,5 · nunca na luta |

**Fora das portas** (ninguém põe): a luta, o PV e o fôlego, a iniciativa, a firmeza contra a magia, o preço de tabela das peças. O Carisma, a Astúcia e a Empatia não entram na obra.
**As portas que esperam** (o desenho as pede; o motor de hoje não tem onde): a paga do companheiro (o Carisma: −5% a cada 10 acima de 50; a diária de quem vai a soldo, 38.3, ainda não lê este desconto), a comida que estraga na carga (a Sabedoria: 1% a menos por dia a cada 20 acima de 50; a carga não estraga hoje), o estudo da receita da alquimia e do encanto (todas se sabem), o teste do ensino (o ensino não tem teste). Os números estão na página.

32.4 **O caminho largo.** O ponto do nível vai a um dos **três** atributos do caminho do feito que fechou o nível (a luta de quem lançou em metade das rodadas ou mais é da tradição dele; quem lançou menos pode pôr o ponto também no atributo dela: 48.4; o trio guarda-se em `marca.par`), dentro da **metade** (nenhum atributo com mais da metade dos pontos de subida postos, arredondada para cima; os dois primeiros são livres) e do **teto 100**. A missão e o feito do cânone: qualquer um dos doze. A ordem do jogador (`nivel.py par forja=Percepção`) vale entre os três. O NPC põe pelo molde (o de antes mais o dos novos). O Couro de Bigorna e o Sangue Largo seguem como são (o Sangue Largo de quem nasce reparte nos seis de antes).

| Caminho | Os três | Caminho | Os três |
| --- | --- | --- | --- |
| fio | Agilidade · Força · Astúcia | cura | Sabedoria · Empatia · Vontade |
| haste | Força · Vigor · Percepção | encanto | Afinidade · Inteligência · Vontade |
| peso | Força · Vigor · Vontade | arcano | Inteligência · Afinidade · Vontade |
| tiro | Agilidade · Percepção · Vontade | alquimia | Inteligência · Sabedoria · Afinidade |
| forja | Força · Vigor · Percepção | manha | Agilidade · Astúcia · Percepção |
| couro | Agilidade · Vigor · Percepção | fé | Vontade · Sabedoria · Carisma |
| caça | Percepção · Agilidade · Sabedoria | verde | Sabedoria · Vigor · Percepção |
| coleta | Percepção · Vigor · Sabedoria | pacto | Vontade · Afinidade · Astúcia |
| comércio | Carisma · Astúcia · Percepção | a estrada | Vigor · Percepção · Sabedoria |
| a luta sem arma | Força · Vigor · Vontade | a missão e o cânone | qualquer um dos doze |

32.5 **O uso: o que se faz molda quem faz.** Cada atributo tem um **treino** (`treino_at.X`). Ganha treino quem faz, no evento do ato:

| O que se faz | Treina (1 por bloco, salvo dito) |
| --- | --- |
| o bloco de bancada (a obra, o conserto, o jornal, o ajuste; a botica e a mesa de runas) | os três do ofício (a forja: Força, Vigor, Percepção) |
| a obra da forja ou do couro que fecha | por parte, 1 no MENOR dos dois atributos dela (o acaso, a Sorte; a paciência, a Vontade) |
| escolher um efeito da peça; pôr a receita | Inteligência, 2 por escolha |
| o bloco de estrada (a viagem, dormir na estrada, a ida e a volta do ermo e da descida) | Vigor, Percepção, Sabedoria (quem vai junto também) |
| o bloco de coleta; o de procurar rastro | os três da coleta; os três da caça (quem vai junto também) |
| treinar uma arma; a luta | os três da luta: o par da mão da arma e a Vontade (sem arma: Força, Vigor, Vontade); na luta, 1 por rodada, até 6 (a rodada em que ele lançou treina os três da tradição; a outra, os três da arma da mão) |
| treinar a manha | os três da manha |
| o estudo (o feitiço, o livro); o ensino com um mestre | Inteligência, Empatia (quem aprende) |
| a prece, o rito, tratar e curar | Sabedoria, Vontade |
| vender e comprar (por dia de negócio, não por peça) | Carisma, Astúcia |
| a conversa (`fala.py`) | o atributo do jeito: o Carisma no manso, a Astúcia na barganha (o teste treina a Vontade, ou a Força) |
| todo teste rolado com um atributo (`teste.rola`) | aquele atributo, 1 |
| o achado da Sorte que acontece | Sorte, 1 (a Sorte sobe assim, pela obra que fecha no acaso, pela missão e pelo cânone) |

**O preço de cada ponto sobe.** Passa-se de V para V + 1 quando o treino chega ao **custo de V**: 60 × 2^((V − 50) ÷ 10) (30 em 40, 60 em 50, 120 em 60, 240 em 70, 480 em 80, 960 em 90; a página afina, o banco julga). O treino que sobra fica para o próximo. O uso não leva atributo acima de 100. O ponto vem no mesmo evento do treino que o pagou (o gravador recusa o evento que deixa o treino no custo sem o ponto). O ponto de Vigor pelo uso sobe o PV atual junto (2 por ponto), como na subida.
**O uso mora à parte** (`marca.uso`), como a subida (`marca.postos`): a ficha mostra o atributo inteiro, e a Lei do Valor também o lê inteiro (7.3).
**Quem ganha uso:** quem age bloco a bloco pelo gravador (o personagem, quem vai junto, quem o Mestre faz agir). O querer da semana dos nomeados e a conta rápida dos rivais não passam blocos: não ganham uso (crescem pelo nível).
O ritmo (AT4): o ferreiro de 4 blocos de bancada por dia, que fecha uma obra por dia, um ano, leva a Percepção de 45 a 63, a Força de 68 a 73 e o Vigor de 57 a 67; e, pela obra que fecha, a Agilidade, a Inteligência e a Sabedoria sobem de 4 a 5, e a Sorte, 7.

32.6 **A ficha e a MESA.** A MESA mostra, em "Você", os doze em quatro linhas (uma por grupo), com o bônus, e, no turno em que um ponto vem pelo uso, a linha "Pelo uso: Percepção 46 → 47 (a bancada)". A loja diz o Carisma e a Astúcia quando eles mudam o preço. A MESA ganha no máximo 0,4 KB (a AT8 mede: o Ferord, no turno da entrada, 396 bytes). O treino de cada um e o custo do próximo ponto: só no `nivel.py ver` e no `atributos.py ver`.

32.7 **A entrada.** `python3 atributos.py entrada` (o Mestre, uma vez; a segunda recusa): a gente que não tem os seis novos ganha-os pelo dado do mundo, pelo papel e pelo molde (32.2; os seis de antes não mudam); o personagem, pelo dado e pelo berço, e com **o uso retroativo dos dias vividos**, lido do registro de eventos desde que nasceu, pela mesma régua de custo: a bancada, a coleta e o treino de arma (pelo treino do ofício e da arma que cada evento somou), o negócio (um por dia), a estrada (o bloco de viagem e a ida e a volta do ermo), as escolhas de efeito e as receitas, o estudo e o ensino, a prece, a luta (as rodadas do texto, até 6) e os testes que o ato sempre rola (o bloco de coleta, o rastro, a obra que fecha, o pedido: o registro não guarda o dado). O ponto de subida que espera com o par de antes passa ao trio do caminho que o fechou. A saída inteira vai a `saidas/entrada_atributos.txt`, com a conta de cada atributo (de onde veio cada ponto).

32.8 **Os comandos.** `atributos.py ver [quem=ID]` (os doze, o treino, o uso, a subida, a obra de hoje, parte por parte) · `atributos.py entrada` · `nivel.py poe ATRIBUTO` e `nivel.py par CAMINHO=ATRIBUTO` (agora entre os três).

## 33. As classes e a missão oculta (a parte 2, fase 4)

> O contrato: `projeto/etapa_efeitos/DESENHO.md`, seção 8 (e 9, 10, 11, 12.7). Os números: `tabelas_classes.py`. O motor: `classe.py`. O banco: `provas_classes.py`.
> A missão oculta: `projeto/etapa_classes/MISSAO_OCULTA.md`. Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).

33.1 **O que é.**
A classe é uma **identidade que o mundo reconhece**: um nome, uma raridade, assinaturas (habilidades do catálogo e passivas), **a habilidade única dela (33.12)**, uma fraqueza e, da Rara para cima, um voto ou um fardo.
**Não se escolhe num menu.** No fim de cada ato o `classe.py reconhece` olha o personagem; quando as chaves de uma classe fecham, ela é OFERECIDA. Nada entra sem o "aceito"
(`python3 classe.py aceita CHAVE`; "agora não": `classe.py recusa CHAVE`). Nenhuma classe toca o total da obra nem o teto dela (5.5): o item decide.

33.2 A escada

| Raridade | Chaves (número · feito · segredo) | A nova entra no | Teto | Famílias | Dano fixo | Valor: entrada · topo |
| --- | --- | --- | --- | --- | --- | --- |
| Comum | Iniciante · o trabalho visto | Iniciante | Perito | 1 | 0 | 1–5 · 10 |
| Incomum | Treinado · o exame | Aprendiz | Mestre | 2 | 0 | 3–7 · 12 |
| Rara | Treinado nas duas mães · a PROVA (uma vez só) | Aprendiz | Grão-Mestre | 3 | 3% | 5–10 · 20 |
| Épica | Mestre numa, Treinado na outra · um feito do mundo · o SEGREDO | Adepto | Grão-Mestre | 4 | 5% | 10–20 · 26 |
| Única | Mestre no caminho · o primeiro da medida por uma estação | Adepto | Grão-Mestre | 4 | 5% | 10–20 · 30 |
| Lendária | Lendário na mãe · o legado · a cadeia | Iniciante (+1 por obra, até Perito) | Grão-Mestre | 5 | 10% | 15–25 · 40 |
| Mítica · Primordial | só por evento do Mestre | — | — | 5 | 10% | até 40 |
| Secreta | só o FEITO TORTO (nunca listado à mesa) | como a raridade dela | | | | |

A raridade sobe a variedade (famílias de estado, campos), não o dano: no máximo uma assinatura forte de duelo por classe. O dano fixo entra no grupo TÉCNICA (até +40% com as
habilidades); o número fixo, no teto de +8. Ninguém fica imune. A habilidade única de cada classe: 33.12; na luta, 33.13.

33.3 As chaves e a oferta
- **O número:** a mão nas mães (a maestria; "uma mão de arma" é a melhor das quatro).
- **O feito:** o TRABALHO VISTO (Comum: os atos do personagem contados pelo registro, um ato por sequência de eventos do mesmo tipo; a bancada pelo treino do ofício; as lutas vencidas pela
  luta; a guarda, a defesa e o escondido, o Mestre registra: `classe.py visto CONTADOR N`) · o EXAME (Incomum: `classe.py exame CHAVE com=PID`, diante de quem tem a mão de Mestre e não o
  odeia; paga o salário de um bloco dele; reprovar não fecha; o exame que é teste vai contra 27 ou 29: `tabelas_classes.EXAMES` guarda 24 e 26, e o +3 entra no exame, 37.1) · a PROVA (Rara: `classe.py prova CHAVE`; a chance antes; o dado de cem agora, ou a próxima luta de verdade com a condição;
  **falhou, a classe fecha para sempre**) · o FEITO DO MUNDO, o LEGADO e o EVENTO (o Mestre: `classe.py feito CHAVE "o que"`) · o FEITO TORTO (a luta vê alguns; os outros, o Mestre:
  `classe.py torto TORTO`).
- **O segredo (Épica):** quem tem a classe e o estima (opinião 3 ou mais) ensina em 10 blocos (`classe.py segredo CHAVE com=PID`); o escrito achado, 30 blocos de estudo (`com=escrito`);
  o pedido de confiança cumprido (33.9).
- **A oferta:** uma por vez (a mais alta que fecha, no caminho da mão mais forte; o feito torto oferece sempre: "algo mudou em você"). Diz o que dá, o que custa (a fraqueza, o voto, o fardo,
  o preço da Lendária) e o que deixa. Recusada: a Comum, a Incomum e a Rara voltam em 28 dias; a Épica numa estação; a Única vai ao segundo da medida; a Lendária e a Secreta fecham.
  O mundo só oferece subir (a classe de raridade igual ou menor à que se tem não é oferecida, salvo a Secreta e a segunda classe).
- **A pista:** a MESA mostra uma só, a da classe mais perto (a mão já fecha), contada por quem a tem, ou por quem tem o papel que sabe dela.

33.4 Uma por vez, a linha, a segunda
- Aceitar outra deixa a de antes. **Na mesma linha** (as mães se cruzam; as mãos de arma valem como uma), as assinaturas antigas ficam como de classe (sem vaga, com o teto que tinham);
  **fora dela** viram habilidades comuns (lição, até o Perito, ocupam vaga; sem vaga, se perdem); a única some com a classe, e não vira comum.
- **A segunda classe:** as duas Rara ou maior e a primeira Plena. O TRIBUTO: as assinaturas da segunda param no Mestre; as duas fraquezas e os dois votos valem.

33.5 O que dá; a fraqueza, o voto, o fardo; os degraus
- As habilidades da classe nascem no grau da raridade (origem `classe:CHAVE`, fora das vagas) e sobem pelo uso até o teto dela. Toda classe tem ainda uma única, que não ocupa vaga nem sobe pelo uso: cresce com o degrau da classe (33.12). As próprias e as passivas que a luta lê
  (`F['classe']`): acerto, acerto do primeiro golpe, Defesa, coragem, resistência à carga, dano fixo (TÉCNICA), o Temível, a grave que vira leve, o golpe que expõe. **A passiva com número
  tem um para cada degrau (33.12), e já vale na Recebida.** As próprias seguem o DEGRAU da classe (33.12). O dano contra um só (a Presa Jurada) vale até o dobro do teto da
  raridade (8.1); a presa, o jogador a declara e o Mestre a registra (`classe.py presa "NOME"`).
- **O voto** (de coisa que o script vê): diante da ordem que o quebraria a luta PARA e pergunta, como na jura (`Nome: recuar quebra`). Quebrado, a classe APAGA (as assinaturas dormem,
  a passiva some) e abre a PENITÊNCIA: 28 dias para um feito de dureza 4 a serviço do voto (`classe.py voto penitencia "o que"`): a classe acende um degrau abaixo; sem ela, a classe se
  perde e a porta fecha. Os votos que o script não vê, o Mestre registra (`classe.py voto quebra "o que"`).
- **Os degraus:** RECEBIDA · FIRMADA (as habilidades da classe no Adepto e um feito de dureza 3 com ela: a única e a passiva sobem de número; a missão da classe o traz: 46.3) · PLENA (no Mestre, ou no teto, e um feito de dureza 5
  que vira notícia, que a missão da classe também traz: a fama de novo, a porta da segunda). A luta vencida conta a dureza dela; o Mestre registra o feito de fora da luta (`classe.py feito dureza=N "o que" noticia=1`).
- **Como se perde:** trocar fora da linha; o voto sem penitência; a Única passa a quem supera na medida; a Lendária volta ao legado na morte do dono; a morte leva todas.

33.6 O núcleo e o gerador
O núcleo (46, à mão) e as geradas, função pura da semente (`tabelas_classes.gera(semente, chave)`): o molde de Comum (7), o molde de Incomum (7: os caminhos sem Incomum à mão; LEITURA), as 37 variantes dos dois moldes (o capítulo 39), cada uma com a sua habilidade única (33.15),
as cruzadas de duas mães (130, Rara) e de três (598, Épica), as Lendárias da crônica (uma por lenda morta e por mestre de peça Única ou Lendária), as Únicas das medidas e dos feitos
únicos, as Secretas dos 12 feitos tortos que valem no mundo (de um banco de 32) × o caminho de quem fez. Perto de mil por mundo. **Nada se grava inteiro:** o `mundo.json` guarda só o dono da
Única e da Lendária (`mundo.classes`); os feitos tortos do mundo, no `mundo.oculto`.

33.7 A gente do mundo
A raridade sai da mão e da sorte (`tabelas_classes.GENTE`); a classe, pela semente, entre TODAS as da raridade que servem à pessoa (a do caminho do papel pesa 4, a do segundo caminho da mão 1), e a que já tem muita gente viva pesa menos (dividida pelo quadrado de um mais quantos a têm). As VARIANTES do molde (37: `C:caminho:N` e `I:caminho:N`) são Comuns e Incomuns com outra habilidade da lista da mãe e uma única só delas (33.15); o personagem também as pode receber, com o dobro do trabalho visto da de base. As faixas: sem classe 15 a 30%, Comum 40 a 60, Incomum 15 a 28, Rara 4 a 12, Épica 0,5 a 3; cerca de 60 nomes de classe num mundo, e nenhum com mais de 8% da gente. Quem não tem papel nenhum (a gente dos saves de antes do papel): o caminho da mão mais forte (LEITURA). O veterano e a Lenda ganham uma segunda mão de Treinado. O primeiro do ranking com a mão de Mestre é a Lâmina-Mor. O mestre ferreiro da capital nasce Temperador ou Mestre de Molde. A gente não recebe oferta: nasce com a classe.
O mundo novo a recebe no `gera.py`; **o mundo que já existe, no evento de entrada da fase 4** (`python3 classe.py entrada`, uma vez; a segunda recusa): o personagem não ganha classe, só
a OFERTA do que as chaves dele já fecham.

33.8 As medidas e a Única
Toda semana a conta (o ranking e a caça; `mundo.medidas`). No fim da estação, quem lidera e tem a mão de Mestre no caminho leva a OFERTA da Única (o personagem) ou a toma (a gente;
quem a tinha a perde, as assinaturas viram comuns). Nunca dois donos. A primeira versão conta o ranking e a caça (os bichos mortos; LEITURA: todos, não só os de grau C).

33.9 A missão oculta (o pedido de confiança)
Cada pessoa com nome guarda um pedido selado pela semente (`tabelas_classes.missao_de`); alguns lugares guardam um segredo (1 em 5, até 6 por mundo). O pedido abre quando a pessoa
confia (opinião 4 ou mais) e o personagem tem o feito (a mão de Treinado no caminho do papel dela, ou a fama 10), no lugar dela; até 3 abertos. A entrega, a visita e a caça o script vê;
o recado, o segredo e a vingança, o Mestre dá por cumpridos (`classe.py missao cumpre PID`). Cumprido: a paga do bolso de quem pede (a prata nunca aparece nem some), a confiança (+2) e,
1 em 4, a chave segredo de uma Épica da mãe do papel. Vencido o prazo: −3 de opinião e fecha para sempre. O selado não vai à mesa; o SÓ O MESTRE mostra os perto de abrir (opinião 2 ou 3).

33.10 A mesa
- No "Você": `CLASSE: o Malhador (Comum) · Firmada · o Malho Quente no Adepto · para Plena: …`; a oferta (uma linha, `classe.py ver` diz o resto); a pista; os pedidos abertos. Debaixo dela, `ÚNICA: …` (o nome, a ordem, o limite do degrau e o que resta) e as passivas.
- No SÓ O MESTRE: os feitos tortos do mundo, o prazo da cadeia, os pedidos selados perto de abrir, os feitos tortos do personagem.

33.11 A régua (a CL1)
O duelo e o 3 contra 3 se medem de verdade (8.000 lutas por casa, espelhado: com menos, o ruído passa da folga), **a classe inteira: as habilidades, as passivas e as únicas dela, no degrau**. O feitio, a fala, o ofício e as de luta cujas assinaturas fortes a luta do
banco não roda (o Sangrador de Campo: o Sopro de Volta é de dia) se medem pelo modelo (c) (LEITURA): a assinatura mais forte vale metade dos pontos da força dela (a habilidade pelo grau;
a própria normal na Rara, forte da Épica para cima, apelão no topo; a passiva, 2,5 na Plena e 1,25 na Recebida, que é só a conta da régua: em jogo ela tem o número do degrau, 33.5) e cada outra um décimo. Os acertos da régua (LEITURA, pela CL1): os números das únicas do núcleo estão nos dados
(`dados/unicas/comuns.json` e `altas.json`), casados com a medida da classe inteira; o Anteparo com a Guarda de Bigorna até o Perito. O Guarda-Linha se mede no campo dele, a luta no lugar onde mora: é só ali que o Posto vale.

33.12 As habilidades únicas: o que só a classe dá
**Toda classe tem uma habilidade que ninguém mais tem.** Vem com a classe: a Recebida já a dá, e quem nasce com a classe a tem desde o primeiro dia. Mestre, livro, lição, eco e legado não a ensinam; quem perde a classe a perde; com a classe apagada, ela dorme. Trocar de classe nunca a faz virar habilidade comum.

- **Quem tem quantas.** A Comum e a Incomum têm uma (as 37 variantes, cada uma a sua: 33.15). Da Rara para cima, as próprias da ficha (a maioria tem duas; o Malheiro de Guerra, o Fiel do Santuário, o Sangrador de Campo, o Espreitador e o Eco de Ferida têm uma). A cruzada de duas mães tem a do par; a de três, a do par mais forte com o **remate** da terceira mãe (o que acontece se a única pegou); a Secreta, a do feito torto com o **sabor** do caminho de quem o fez; a Lendária da crônica, a da lenda. As passivas de classe ("sempre") são à parte.
- **Os três degraus.** A Recebida tem o número menor, a Firmada o do meio, a Plena o maior. A passiva também: o número é o do degrau, e a de número 1 já vale na Recebida (antes, metade de 1 arredondava para nada).
- **As que não se sentiam** (Dia 310) estão no fim desta parte.
- **As duas formas de usar.** A que se usa por ordem: na luta (33.13), `Nome: fazer PALAVRA [a escolha] [em ALVO | em ALVO e ALVO | casa N]` (`fazer convite`, `fazer chama escudo`, `fazer osso perna em Rui`, `fazer duas em Rui e Ana`); fora dela, o comando que a ficha diz (as do ofício: 33.14; as de entre a gente: 33.16). A que não gasta ação vai junto do golpe: as duas ordens no mesmo comando, e as duas saem no mesmo turno. A reação dispara sozinha, quando o gatilho dela acontece. O preço e o limite se conferem **antes de qualquer dado**: sem com que pagar, sem uso, sem o gatilho, nada acontece e nada se gasta.
- **O limite** é por luta, rodada, dia, noite, semana, estação, saída ao ermo, viagem, obra, peça, ferida, carcaça, fechadura, lugar, masmorra, pessoa, ou "tantas de cada vez" (a vaga volta quando a coisa acaba), e conta no save (`marca.unicas`). O que é do dia ou da saída e se gasta na luta volta da luta gasto.
- **O preço** (o fôlego, a Mana, o cansaço, o sono, o PV, a matéria, a durabilidade, a prata, a dívida) sai no mesmo evento do uso. A prata do preço muda de mão, não some. O PV do preço nunca mata: sobra 1.
- **Os tetos são os de sempre:** o dano a mais entra na TÉCNICA (+40%), o número fixo no +8, a couraça em 75%, a proteção nunca abaixo de um terço. Um dado só se rola de novo uma vez. A venda melhor não passa do teto da loja, e vale o maior dos motivos, não a soma.
- **A gente do mundo também a tem:** o mestre ferreiro, o rival, o bandido com classe. Quem o personagem conhece se apresenta com o nome dela; de quem ele não conhece, só o que se vê.
- **Os comandos:** `python3 unica.py ver` (as suas, com os números do degrau) · `ver CHAVE` (a de uma classe) · `lista` · `usa CHAVE [alvo=...]` (a que se usa fora da luta).

**A Plena se sente.** Toda única que se usa rende, na Plena, pelo menos 3 pontos a mais que na Recebida, ou dá um uso a mais por luta, ou pega um segundo homem (a LU2 o exige). E a classe inteira, com a única dentro, continua na régua dela (a CL1). As que mudaram de jeito:
- **O Convite** (1·2·2 por luta): a guarda aberta custa −3 de Defesa (era −5), e a resposta leva 80% do golpe (era a metade), com +1 no acerto na Plena. **A Meia-Volta:** +3·4·5 de Defesa contra ele e +4·5·6 na resposta. **A Hora Emprestada** (1·2·3 por luta): a ação a mais custa 3% do PV; já não tira a do turno seguinte. **O Refrão:** +3·4·6 na Conjuração.
- **A Pele Emprestada:** o lobo morde melhor quem um aliado cercou **e também** quem sangra, quem está no chão e quem já perdeu metade do PV: vale para quem caça sozinho. Na Plena, duas peles juntas. **O Limo na Pedra** (2 de Mana, +11·12·13 na barra das pernas): os seus pisam ali e não escorregam.
- **O Troco:** +20% por golpe guardado (+25% na Plena), até +60%, +80% e o dobro, e na Plena a soltura pega também um segundo inimigo ao alcance; é golpe raro, fora do teto de +40% da TÉCNICA (antes, o que passava dele se perdia). **O Nome no Caderno**, na Plena: o inimigo paga tudo o que tirar de qualquer um dos seus, até 40% do PV dele por rodada. **O Sino no Ar**, na Plena: 2 por luta, de 3 turnos, e o morto erra mais (−8). **A Rente à Orelha**, na Plena: 3 por luta, contra metade da proteção; troca de lugar com o amigo depois do golpe, e só se ele está mais ferido. **O Fogo para Todos**, na Plena: arde uma vez e meia o golpe, a mão não o apaga, e a lâmina acesa dá +3 no acerto e corta 15% mais. **O Pendão**, na Plena: 2 por luta: ele arranca o pano e o finca onde a linha está.
- **A Fala no Adro** volta a cada **28 dias** em cada lugar (era uma estação). **A mesa conta o que falta:** "pronta em Ponte da Cruz; em Várzea, daqui a 12 dias"; a da estação diz o dia em que volta.

**As ligas** (a dupla de mãos do par: a mão dupla, a troca ligeira, o ofício na luta...) deixam de ser número que valia sempre: agora são o jeito da única do par (`dados/unicas/cruzadas.json`, "ligas").

**O banco** (`python3 provas_unicas.py [N] [so=CU1,...]`): CU1 toda classe de 12 sementes tem a sua, nenhuma repete, ninguém a usa sem a classe · CU2 o conferidor dos dados e o que ele recusa · CU3 os limites e os preços · CU4 as portas da luta (os 15 gatilhos da luta acontecem; sem quem faça, a luta é a mesma, dado por dado) · CU5 a ordem chega a quem a faz, uma vez, com o alvo e a escolha; a torta se recusa · CU7 a CU9 as do ofício (33.14) · CU10 a CU15 as de entre a gente (33.16) · LU1 toda única acontece na luta · LU2 as faixas, e a que se usa cresce da Recebida à Plena · LU3 o robô as usa e não trava · LU4 o que elas gastam volta ao estado pelo fecho (33.13) · CL-TEXTO nenhum texto morto (`provas_unicas.py falta` lista o que falta).

33.13 As únicas na luta
**Só na luta em que alguém tem classe com única** a luta usa isto: a de quem não tem fica igual, dado por dado.

- **A ordem** (só de quem o jogador comanda): `Nome: fazer PALAVRA [a escolha] [em ALVO | em ALVO e ALVO | em si | casa N] [sempre] [postura]`. Confere-se inteira **antes de qualquer dado**: falta alcance, arma, alvo que sirva, matéria, fôlego, Mana ou uso, e ela se recusa dizendo o motivo e a ordem certa; nada rola, nada se gasta. Longe do alvo, quem a recebeu anda até ele e a faz quando alcança. `sempre` a repete enquanto houver uso e preço.
  - **A que gasta ação** é o turno (a de 2, o turno de duas ações). **A que não gasta** acontece e o golpe da ordem de antes sai no mesmo turno: dá-se a ordem de golpe e, junto, a única, no mesmo comando e em qualquer ordem de escrita (`Nome: fazer casaco` e `Nome: atacar Fulano`, ou o contrário).
  - **As ordens de um comando valem todas, em qualquer ordem de escrita.** A fila de cada um fica assim: a única que não gasta ação · as que saem uma vez (a Arte, a única que gasta ação, `atar`, `animar`, o feitiço, a poção, o frasco, o encanto) · a que fica (`atacar`, `segurar`, `recuar`, `folego`, e a que leva `sempre`). A que sai uma vez, acabada, **volta à que fica**, o `lancar ... sempre` também (quem segue de seta ergue o escudo, ou faz o Passo Fantasma, e volta à seta). Das que ficam vale uma, a última escrita; das únicas e das técnicas declaradas (o Tranco, o Corte Fundo, a Rasteira), também; a postura dita numa delas vale.
  - **A que ficou esperando a vez dele** (dada numa parada; a ordem nova vem na seguinte, antes do turno dele): a única que não gasta ação **fica**, e a ordem nova vale depois dela; a única que gasta a ação, ou que ainda tinha de andar até o alvo, a Arte, o feitiço de uma vez, a poção e a atadura **cedem o lugar** à ordem nova que as tira da fila. O que cede, a mesa diz: "Fulano: a ordem `...` ficou sem efeito: ...", com o porquê. Nada some calado.
  - **A única que vai no golpe** (o Rebite, o Corte de Penitência, a Runa de Chumbo...) leva quem segurava, recuava ou seguia de feitiço a `atacar` o alvo dela, e o registro o diz.
  - **A ordem de magia** (`lancar`, `beber`, `usar`) sai uma vez e volta a ordem de antes; só o `lancar ... sempre` segue (11.11: até a Mana acabar, o alvo cair ou vir outra ordem que fica). As ORDENS DE AGORA já escrevem o feitiço de ataque com o `sempre`.
  - **A que espera** (`fazer cancela`, `fazer virote`, `fazer gume`...) fica armada até o gatilho dela; **a que se arma sozinha** dispara quando o gatilho acontece. `Nome: sem PALAVRA` desarma, `com PALAVRA` (ou `fazer PALAVRA`) rearma. No quadro da parada, `(armada)` é só a que está armada de fato; a que se manda aparece com a ordem dela (`fazer PALAVRA`), com `(mandada: sai no turno dele)` depois de dada, ou com `(não agora)` quando falta o uso, o preço, a matéria, a arma ou o lugar. O Amanhã Eu Pago está sempre armado para o golpe que o derrubaria; `fazer amanha` o arma também para o golpe fundo (um quarto do PV).
  - **A que só se paga se pegar** (o Corte de Penitência, a Haste em Flor, a Runa de Chumbo, o Osso por Osso, o Golpe de Rito) vai no golpe e só gasta o preço e o uso quando ele entra.
  - `Nome: fazer remate em ALVO`, só do trio na Plena: o remate sem a única, uma vez por luta (1 ação e 1 de fôlego). O alvo se confere na hora: se caiu ou saiu do alcance, o remate não sai e não se gasta.
- **As ordens de agora** (3.17): a luta parada diz, para cada um que o jogador comanda, as únicas que ele pode dar AGORA, com a ordem pronta, o preço inteiro (a ação, o fôlego, a Mana, a matéria da carga e o que o uso tira dele mesmo: o acerto, o dano, a Defesa) e o que resta; a que não pode, com o motivo.
- **O registro** narra cada uso numa linha, com o nome da habilidade (o do uso pequeno, quando é ele que sai: o Rebite, o Vapor nos Olhos), e em baixo o que ela fez.
- **Os gatilhos:** a luta começa · a rodada vira · o primeiro golpe · acertei · errei · erraram em mim · levei golpe · derrubei · um dos meus caiu · caí (o PV acabou) · o inimigo chega · o inimigo golpeia · o inimigo lança · o inimigo foge · falhou a coragem · e as portas de fora (o fecho, a obra, a cura, a noite, a fala).
- **O preço e a carga.** O fôlego, a Mana e a reação saem na hora; o PV do preço nunca derruba (sobra 1) e não volta na luta; a matéria, a poção, a flecha marcada e a prata saem do que ele **leva** para a luta, e o fecho desconta da bolsa e da carga; o cansaço e a dívida entram no fecho. A prata que cai no chão muda de mão. Os usos do dia, da saída e da semana voltam ao save pelo fecho.
- **Os estados** que as únicas põem têm prazo em turnos de quem os leva: no inimigo, nunca mais de 3; o turno perdido, 1 em cada 3 (o atordoado e o caído não se emendam). O mesmo estado de duas fontes não soma: vale o maior.
- **Os tetos são os de sempre:** o dano a mais vai na TÉCNICA (+40% com tudo), o acerto, a Defesa, a Firmeza, a Conjuração e a coragem no +8, a proteção nunca abaixo de um terço, a cura no teto do dia. Só quatro habilidades multiplicam o golpe fora da TÉCNICA (`vezes`): o Golpe do Mestre, a Escama Solta, o Ferro Partido e a Lua nas Costas; e o golpe livre que uma única dá nunca bate mais que 1,4 do golpe.
- **Uma ordem de cada vez (o Alferes de Guerra):** o Pendão e o Formar não se somam; a segunda ordem recolhe a primeira.
- **Duas na Corda (o Seteiro):** até a Firmada, cada flecha vai num homem. Dito um só, a segunda vai ao inimigo mais perto; com um só de pé, a ordem se recusa. As duas no mesmo homem, só na Plena. A medida, em pontos de vitória: +6,5 na entrada e +7,0 na Plena.
- **As Resistências da Lendária** (cabeça, pernas, sangue, ânimo, exposto, Mana, veneno, fogo): a carga e a coragem levam o número da passiva no teste de sempre; o que pegava sem teste (o sangrar, o exposto, o veneno, a brasa) passa a ter um: 2d20 + Vigor + o número da passiva contra 32 (perto de 4 em 10 na Recebida). Nunca imune.
- **A Mana do corpo:** quem tem única que se paga em Mana tem Mana, mesmo sem saber feitiço nenhum (a da Afinidade e da Vontade dele).
- **O uso pequeno das outras.** A única do ofício, da mata, da fala e do feitiço (33.14 e 33.16) também serve na luta, pouco (o `luta_extra` da ficha: a palavra, o preço, o limite). Quase todas saem sem gastar a ação; a que é um golpe ou um tiro (a Pena de Coruja, a Forja Fria, a Bigorna Real) é a ação dele.
- **O trio e a Secreta.** A do trio é a do par um degrau acima, com o remate do terceiro caminho, e se faz **uma vez a mais por luta** (menos o Tiro de Aviso e o Tombar o Tronco, que com uma vez já chegam ao teto da Épica). O remate só acontece se a única pegou. Quando a única não tem alvo (um grito, uma bandeira, um remédio), o remate que se põe em alguém **fica na mão** e vai no próximo golpe dele que entrar. O sabor do feito torto vai junto da única, uma vez por luta (na Plena, a cada uso); o do pacto troca o preço: 3% do PV, e o fôlego e a Mana que ela custou voltam; se ela não custa nem um nem outra, o pacto não cobra nada.
- **O corpo da peça da Lendária (a Peça e a Mão):** a arma que ele mesmo fez não pede lugar dobrado e, uma vez por dia, bate como a melhor dela.
- **Os outros (o robô, o rival, o bando, a gente do mundo) as usam com juízo:** no máximo uma que gasta ação e uma que não gasta por turno, a mais forte que rende primeiro; a de área, com dois ou mais nela e nenhum dos seus no meio; a cura, em quem está abaixo de 60% do PV; a que cobra depois (o Já Morri, a Barriga Vazia), só no aperto; a que custa PV, nunca abaixo de 45%; a guarda do caído, quando há caído.
- **A conta rápida** (a luta que ninguém vê: 24.2) pesa cada única pela medida dela (`dados/medida_unicas.json`), a seis décimos do que vale na cena que lhe serve, somadas até 40.
- **O banco:** `python3 provas_unicas_luta.py uma CHAVE GRAU [SEMENTE]` narra uma luta na cena dela · `mede N [CHAVE,...]` mede · `guarda N [CHAVE,...]` mede e grava. **Mudou número ou cena, a medida se guarda de novo:** a LU2 recusa a medida velha. A luta tocada pelos comandos, e o que a linha de cada ordem promete: `python3 provas_luta_cli.py [N] [so=LC1,LC4]` (LC1 a LC7).

33.14 As únicas do ofício: a bancada, o ermo e a estrada
**Cada uma tem a ordem dela no script do ofício dela.** A recusa vem antes de qualquer dado e de qualquer preço, e diz por quê. O preço e o limite saem no mesmo evento do ato. Quem não tem a classe não usa a palavra. A ficha e a MESA mostram a ordem exata, o que resta e o que está EM CURSO (até que dia, quantos golpes, o que cobra se quebrar).

**A PEÇA RUBRA.** A obra de quatro partes (7.3) pára com os dados à vista **só** quando quem forja tem uma única que mexe neles e ainda a pode usar: a Última Martelada, o Avesso, a Brasa na Cinza, o Ferro com Sede. A mesa mostra as quatro partes, o total, o que sai SE FECHAR ASSIM, e cada coisa que ele pode fazer: a ordem, a chance de cada categoria depois dela, e o preço.
- **Os dados ficam gravados na obra.** Retomar (`oficio.py continua`) mostra a mesma mesa e não rola outra vez; a conta é a da hora em que caíram.
- **Um dado só se rola de novo uma vez.** O capricho, a única e o que mais vier não se somam no mesmo dado.
- `oficio.py fecha [OBRA]` fecha como está, lá onde ela está. Sem mais nada a fazer, a obra fecha sozinha. Quem não tem uma dessas quatro fecha num passo só, como sempre.
- **Largar a obra aqui** perde a matéria e o núcleo: os dados já caíram, e a mesa o diz antes (7.5).

**A conta antes de abrir** (`oficio.py pede PEÇA ... [as palavras]`) já traz o que as únicas ditas rendem, e o que as quatro da peça rubra dão no melhor uso.

**O limite de uma obra:** tudo o que as únicas somam nela, juntas (a segunda classe traz outra), não passa de **24**. O teto da obra nunca sobe por causa de uma única. **Ninguém pula um degrau:** com a única, em qualquer degrau da classe, a chance de quem forja fica abaixo da de quem está um degrau acima, na mesma obra.

**As que estão em curso** (o coração cru, o manto, a vereda, o chão calado...): das que somam na mesma conta vale a maior; as penas somam. O dia da virada tira a que venceu.

**O que uma única faz "vir uma categoria acima" vai até a Incomum.** A matéria Rara é da mina e da feira dela.

**A do trio** (`o Ferro Enterrado e o Sangue`) é a do par, com a mesma ordem, e o remate da terceira mãe se ela pegou.

**A gente do mundo** com classe do ofício ganha com a dela pela conta rápida, um número pelo degrau: o ferreiro, +2, +4 e +6 na soma da obra; o coletor a soldo, +1, +2 e +3 no teste da coleta; o rival caçador, 10, 20 e 30% a mais no que a semana de caça rende e a menos no risco dela.

**As ordens**

| Onde | As ordens |
| --- | --- |
| Ao abrir a obra (`oficio.py pede` ou `forjar PEÇA ... palavra`) | `rebite` o Rebite Dobrado · `firme` a Mão que Não Treme · `vigilia` a Vigília da Brasa · `runa=FEITIÇO` a Runa na Brasa · `dente=BICHO` o Dente na Liga · `azeda=FRASCO` a Têmpera Azeda · `sem_lenha` o Fogo sem Lenha · `promessa para=QUEM` a Obra Prometida · `para=INIMIGO` o Ferro do Inimigo · `casca` o Sumo de Casca · `empenha` o Forro de Carne · `solda=MATÉRIA` a Solda de Pacto · `real` a Bigorna Real · `carcaca=SER` a Carcaça Única · `fria` a Forja Fria · `uma_vez` Uma Vez na Vida · `fole` o Primeiro Fole · `molde=EFEITO` o Molde |
| Na peça rubra (`oficio.py`) | `martelada OBRA [parte=P]` a Última Martelada · `avesso OBRA [parte=P]` o Avesso · `cinza OBRA parte=P` ou `brasa OBRA parte=P` a Brasa na Cinza · `sede OBRA [parte=P]` o Ferro com Sede · `fecha [OBRA]` |
| Na oficina (`oficio.py`) | `atica OBRA` o Fogo do Vizinho · `acende` o Primeiro Fole · `pedra ITEM` a Pedra do Rio Serve · `consertar ITEM junto=ITEM` Dois Ferros no Fogo · `forrar ITEM` a Pele por Dentro · `empena` a Pena de Coruja · `assenta ITEM` o Fio Assentado · `enterra ITEM[,ITEM]` o Ferro Enterrado · `ferve ITEM contra=fogo\|veneno\|feitiço` o Couro Fervido · `derrete ITEM` a Volta ao Fogo · `hoste consertar\|fazer [ARMA]` a Oficina de Três Mãos |
| Na mesa de runas (`encanto.py`) | `gravar ITEM FEITIÇO remendo` a Runa no Remendo · `... tinta` a Tinta de Raiz (e `retoca ITEM`) · `... "jura=o que ele jura"` a Jura Gravada (o Mestre diz a quebra: `quebra ITEM`) · `arranca de=PEÇA para=PEÇA` a Runa Arrancada · `verniz ITEM FEITIÇO` o Verniz de Runa · `brota ITEM FEITIÇO` a Runa que Pega · `penhora [OBRA]` o Nome Penhorado |
| Na botica (`alquimia.py`) | `fazer POÇÃO CATEGORIA mae` a Mãe do Vinagre · `... sumo` o Sumo do Dia · `... meio` Nem Cabeça nem Cauda · `... dono=QUEM` o Veneno com Dono · `gota POÇÃO CATEGORIA` a Gota Forte · `ferve [OBRA]` a Segunda Fervura · `unge ITEM` o Óleo do Altar |
| No ermo (`caca.py`) | ao sair: `sair ERMO alvo=BICHO lua` Lua nas Costas · `... certo` Não Há Toca · `sair ERMO come` Onde o Bicho Come · `coletar metal:N veio` o Olho do Veio · `coletar BEM responde` o Cristal Responde · `... dizimo` o Dízimo do Mato · `... palmo` o Palmo a Mais. Lá: `palmo` · `chao` o Chão Não Mente · `cata` o que Ficou no Chão · `raizes` Come do Chão · `bate` Um Trecho na Frente · `cuida QUEM` Sarou no Caminho · `calado` o Chão Calado · `vento larga\|espera\|colado` o Vento na Cara · `olha` o Laço Firme · `veste BICHO` o Cheiro do Bando · `pede_pele` a Pele Pedida · `isca BICHO` a Isca no Frasco · `sinal BICHO` o Sinal na Pegada · `agradece` a Caça Agradecida · `coracao` o Coração Cru · `planta MATÉRIA` e `colhe` a Semente Guardada · `arranca` a Raiz que Grita · `toco MATÉRIA por=MATÉRIA` a Troca no Toco · `marca SER ["pergunta=..."]` a Marca. A palavra `devagar` pára a cada bloco |
| Na estrada (`viagem.py`) | `ir DESTINO marcha` a Marcha do Inverno · `ir DESTINO promessa` a Promessa de Estrada · `bate` · `corvo` os Olhos de Corvo · `vereda` a Vereda da Corça · `calado` · `cuida QUEM` · `acampa N manto=QUEM` o Manto para Três · `cata` · `raizes` · `chao` · `vento ...` |
| Na masmorra (`masmorra.py`) | `fio` o Fio da Volta · `marca` a Porta que Eu Abri · `amarra [com=ID]` e `desamarra` a Correia na Cintura · `calado` · `chao` |

As que valem sempre (o Bicho Lido, o Ermo Conhecido, o Fogo Certo, a Mão de Correia, a Mão de Vila, o Meio Pedágio, o Olho da Erva, o Olho de Oficina, o Olho de Pele, a Peça que Canta, a Pele sem Furo, a Leva Limpa, a Noite Longa, o Faro do Bosque, o Vento Conta, a Mão Cheia, a Limalha) não têm ordem: entram sozinhas na conta, e a mesa as diz nas parcelas. As que esperam um gatilho (Cheiro de Gente, o Vento na Cara, a Correia na Cintura) cobram o preço na hora em que servem.

**O que cada preço quer dizer**
- **O PV que não volta por uns dias** (o Ferro com Sede, o Forro de Carne, o Nome Penhorado) baixa o PV máximo até lá. Sai uma vez por gole. Não mata.
- **A peça PROMETIDA** é de quem a ouviu prometer. Vendida, por quem for, o dom de quem a fez cala. A do Forro de Carne não se vende: volta para a pele dela.
- **A Mãe do Vinagre** nasce na primeira leva dita com ela e come uma dose; depois, uma dose por semana. A leva que falha a mata.
- **A Troca no Toco** devolve o que vale o mesmo, nunca mais; na Plena, cinco Comuns por uma Incomum.
- **A Volta ao Fogo** devolve parte do metal que a obra da peça LEVOU (40 / 55 / 70%), da categoria que entrou: a peça guarda essa conta ao nascer. A que não a tem (a comprada, a achada, a forjada antes desta regra) devolve o da receita, uma categoria abaixo (da Comum, Comum; da Épica para cima, Incomum).
- **A Jura Gravada:** quem decide se o jogador a quebrou é o Mestre, pela cena, e diz (`encanto.py quebra ITEM`). Da Firmada em diante a runa jurada lança uma vez a mais por dia, sem gastar carga.

**Medido** (N = 300; `python3 provas_unicas.py 300 so=CU7,CU8,CU9`)

A obra (a conta exata; quem forja, a obra, sem → com a única no melhor caso, na Plena):

| A única | O melhor caso | Um degrau acima, sem ela |
| --- | --- | --- |
| o Ferro com Sede | Mestre do mundo, obra Épica: 27% → 83% | 85% |
| a Obra Prometida | Mestre do mundo, obra Épica: 27% → 81% | 85% |
| o Dente na Liga | Mestre tardio, obra Única: 42% → 77% | 98% |
| a Carcaça Única | Mestre tardio, obra Única: 42% → 72% | 98% |
| a Brasa na Cinza | Mestre tardio, obra Única: 42% → 67% | 98% |
| a Bigorna Real | Mestre tardio, obra Única: 42% → 65% | 98% |

As outras que somam, na Plena, no mesmo Mestre do mundo e na mesma Épica (27% sem nada): o Rebite, a Têmpera Azeda e o Fogo sem Lenha, 45%; o Fogo do Vizinho, 43%; o Olho do Veio (no metal que saiu dele), 36%; a Forja Fria, 32%. A Mão que Não Treme baixa a chance (21%): ela é contra o 1, não a favor do 20.

A estação (91 dias a usar a única todo dia em que ela deixa, sem encontro que atrase: por cima do que se ganharia sem ela, na Plena, por dia, em matéria ao preço de base e em prata vendida de verdade):

| A única (na Plena, por dia) | Em matéria | Em prata vendida |
| --- | --- | --- |
| o Palmo a Mais | +7,8 | +3,5 |
| Onde o Bicho Come | +7,5 | +3,5 |
| a Raiz que Grita | +7,8 | +3,3 |
| a Semente Guardada | +7,5 | +2,8 |
| o Dízimo do Mato | +6,2 | +2,8 |
| a Pele Pedida | +6,0 | +2,6 |
| o que Ficou no Chão (uma briga a cada três dias) | +4,3 | +2,4 |
| o Olho do Veio, a Mão Cheia (numa mina que não acaba) | +6,0 | +2,1 |
| o Sumo do Dia | +5,5 | +1,3 |
| o Cristal Responde | +3,0 | +1,1 |
| o Olho da Erva | +2,0 | +0,8 |
| a Troca no Toco | +3,0 | −8,2 (troca o que se vende pelo que se quer) |

O limite posto: 8 por dia em matéria e 4 em prata. O bloco do oficial paga 6 por jornal, e o de mestre, 10.

A forja para a loja (o ferreiro de começo, com a única dita em toda obra; 30 vidas de cada; com a loja a 40% pelas peças e o balcão: 8.8): por dia, nos cinco primeiros e depois: sem ela 4,7 e 0,8; o Rebite 4,6 e 1,3; o Fogo sem Lenha 4,7 e 1,4; a Última Martelada 4,7 e 0,9; o Ferro com Sede 4,8 e 1,2. Ao nascer, as faixas de sempre (6 e 4) ficam de pé. Na Plena: o Rebite 4,7 e 1,1 (51 no mês); o Fogo sem Lenha 4,8 e 1,5 (61 no mês); a Última Martelada 4,8 e 2,0 (74 no mês); o Ferro com Sede 4,8 e 3,0 (100 no mês). Ficam abaixo do mês do ferreiro Treinado sem única nenhuma (167), e o preço do Ferro com Sede (o PV que não volta por dias) o robô paga sem ter de lutar.

A botica, na vila sem botica e com a melhor mão de comércio que existe: a Mãe do Vinagre 0,07 e 0,47 de prata por dia (nos cinco primeiros e depois); o Sumo do Dia −0,15 e 0,29; Nem Cabeça nem Cauda 0,08 e −0,10 (perde prata: é de quem bebe). Ao preço de tabela a Gota Forte não faz mais prata do que gastou (as seis doses valem a de cima). Com a poção Rara em falta na praça, vender a dose de cima pode fechar a favor num dia, e não é mina: o robô que ferve todo dia em que a conta fecha, na capital, fez numa estação +187 de prata (2 por dia) com a ficha no teto (a mão de Mestre em comércio, os atributos em 100 e os nós; foram 3 gotas, +97 na melhor) e +13 com a ficha de nascença. Derreter uma peça nunca vale mais que vendê-la inteira, e a Volta ao Fogo não cria metal: quem derrete e reforja a mesma espada faz 39 com 40 de metal Comum e a tenaz que poupa ferro, 38 sem ela, e o metal acaba.

33.15 As únicas das variantes
Cada variante do molde (`C:caminho:N`, 27 Comuns; `I:caminho:N`, 10 Incomuns) tem a SUA única, e não a da classe de que é a outra porta: o Gumeiro não faz o que o Pelejador faz. Vale o que vale para todas (33.12): vem com a classe, desde a Recebida; cresce na Firmada e na Plena; dorme com a classe apagada; ninguém a ensina, copia nem herda. É uma ordem, com preço e limite. A que é de fora da luta tem também um uso pequeno na luta (33.13), uma ou duas vezes por luta. O preço, o limite e os números de cada degrau: `python3 unica.py ver C:fio:1` (a chave da classe).

**As Comuns**

| Classe | A única | O que faz | Na luta (a palavra do `fazer`) |
| --- | --- | --- | --- |
| O Gumeiro (`C:fio:1`) | Sangue nos Olhos | o golpe fere onde o dado disser, e a ponta risca a testa: o sangue desce nos olhos, e o outro golpeia pior até estancar | é a própria (`testa`) |
| O Esgrimeiro (`C:fio:2`) | A Meia-Volta | o golpe erra, e ele já está do lado aberto: mais Defesa contra aquele homem e mais acerto na resposta | é a própria (`gira`) |
| O Piqueiro (`C:haste:2`) | A Cancela | fecha o caminho com o pau: quem vinha correndo para, volta e fraqueja das pernas | é a própria (`cancela`) |
| O Marreteiro (`C:peso:2`) | A Porta Abaixo | derruba a porta com batente e tudo; da Firmada em diante, a luta abre com eles surpreendidos | racha o escudo (ou a arma) do outro (`racha`) |
| O Flecheiro (`C:tiro:2`) | A Pena de Coruja | empena flechas que não cantam: a sentinela cai, e o alarme não sobe | o tiro que não deixa reagir (`coruja`) |
| O Brasador (`C:forja:1`) | O Fogo do Vizinho | cuida do fogo da obra, dele ou de outro: o PROCESSO sobe, e o 1 que sair ali não conta | joga o tição: queima, e assusta o bicho (`ticao`) |
| O Bigorneiro (`C:forja:2`) | A Pedra do Rio Serve | conserta peça de metal sem forja, numa pedra, no ermo ou na masmorra; o barulho chama | entorta a lâmina do outro (`entorta`) |
| O Correeiro (`C:couro:0`) | A Correia na Cintura | amarra o grupo pela cintura: quem cai fica pendurado | puxa o aliado para junto dele (`cinta`) |
| O Peleiro (`C:couro:2`) | A Pele por Dentro | forra a malha e a placa com pelo: apagam a pena delas no andar escondido | joga a pele na cara do outro (`capuz`) |
| O Rastreiro (`C:caça:1`) | O Chão Não Mente | lê o chão sem teste: quantos, há quanto tempo, para onde, quem vai ferido ou à força | bate na perna que o outro poupa (`poupa`) |
| O Farejador (`C:caça:2`) | Cheiro de Gente | fareja a tocaia: não o pegam de surpresa (na Firmada, nem os seus) | luta pelo nariz, no escuro e cercado (`nariz`) |
| O Catador (`C:coleta:0`) | O que Ficou no Chão | cata a matéria Comum que ficou no campo da luta | atira o que está à mão e quebra o feitiço seguro (`apanha`) |
| O Raizeiro (`C:coleta:2`) | Come do Chão | dá de comer ao grupo com raízes; às vezes uma era a outra | a raiz-forte no nariz levanta o aliado (`arde`) |
| O Feirante (`C:comércio:1`) | Olha a Freguesia | grita na praça, e enquanto o olham os seus passam escondidos; a praça ainda lhe conta algo | tomba a banca: barra quem vem e cobre quem está atrás (`banca`) |
| O Cambista (`C:comércio:2`) | O Papel que Vale Prata | vende a uma loja sem prata e recebe em outra praça, com desconto e prazo | troca de lugar com o aliado, que entra batendo (`cambio`) |
| O Atador (`C:cura:1`) | A Faixa de Véspera | ata as juntas antes da briga: o primeiro filete de cada um fecha sozinho | corre até o aliado e fecha o corte (`aperta`) |
| O Mezinheiro (`C:cura:2`) | O Caldo Grosso | um caldo na noite do ermo: menos cansaço, mais coragem, a noite rende como cama | o resto do cantil devolve fôlego (`caldo`) |
| O Alambiqueiro (`C:alquimia:2`) | Nem Cabeça nem Cauda | guarda só o meio da leva: uma dose a menos, e cada uma cura até o dobro | o trago: coragem e dor de menos, mão pior (`trago`) |
| O Sinaleiro (`C:encanto:1`) | A Pedra Gêmea | parte uma pedra em duas: quem tem a outra metade o chama de onde estiver | o facho: o outro não se esconde, e os aliados acertam mais (`facho`) |
| O Entalhador (`C:encanto:2`) | O Santo de Pau | um boneco com a cara do dono fica com parte do primeiro feitiço que vier | ergue o santo: coragem e Firmeza para os colados (`santo`) |
| O Gatuno (`C:manha:0`) | Pelo Telhado | entra pelo telhado: a fechadura, a barra e o porteiro não contam; se falha, cai | passa por cima de quem está no caminho (`viga`) |
| O Ratoneiro (`C:manha:2`) | Um pelo Outro | troca o anel, a chave ou a carta do bolso por uma parecida; o dono demora dias a notar | a poção ou a bolsa do outro vai ao chão (`apalpa`) |
| O Rimador (`C:arcano:2`) | O Refrão | repete o feitiço do turno passado, mais barato e mais certeiro | é a própria (`refrao`) |
| O Orador (`C:fé:0`) | A Fala no Adro | fala no adro: se convence, um punhado de gente passa a gostar dele | a pregação: tira coragem de lá e põe cá (`prega`) |
| O Velador (`C:fé:2`) | A Lamparina Acesa | vela a noite acordado: ninguém é pego de surpresa, e os outros descansam | a luz no chão: morto, espírito e maldito batem pior (`lamparina`) |
| O Musgueiro (`C:verde:2`) | O Limo na Pedra | chama o limo na pedra: quem pisa ali escorrega; os seus, não | é a própria (`limo`) |
| O Devedor (`C:pacto:2`) | Amanhã Eu Pago | põe o golpe na conta: a maior parte do dano só chega quando a luta acaba | é a própria (`amanha`) |

**As Incomuns**

| Classe | A única | O que faz | Na luta (a palavra do `fazer`) |
| --- | --- | --- | --- |
| O Talhador (`I:fio:0`) | No Mesmo Corte | bate no corte aberto: mais dano por filete, e cada filete corre mais | é a própria (`mesmo`) |
| O Hasteiro (`I:haste:1`) | A Ponta e o Conto | a ponta num, o conto no outro; e cercado ele não perde Defesa | é a própria (`conto`) |
| O Quebrador (`I:peso:1`) | O Elmo Amassado | amassa o elmo na cabeça do outro: tonteia e tapa a vista | é a própria (`elmo`) |
| O Arqueiro (`I:tiro:1`) | Quem Tocar Nele | vigia um dos seus com o arco: quem levanta a mão contra ele leva a flecha antes | é a própria (`vigia`) |
| O Foleiro (`I:forja:0`) | Dois Ferros no Fogo | no mesmo bloco de forja, conserta mais 1, 2 ou 3 peças | enche o peito: fôlego de volta, e ninguém o derruba (`peito`) |
| O Batedor (`I:caça:0`) | Um Trecho na Frente | vai na frente e volta com o que viu; o encontro fica mais raro, e a briga abre do jeito dele | acha a saída e leva os colados (`aqui`) |
| O Mascate (`I:comércio:0`) | De Porta em Porta | vende sem passar pela loja (na aldeia, no posto, onde a gaveta está vazia), com a prata dos moradores, e volta com verdades | larga a mala no caminho de quem o persegue (`mala`) |
| O Sarador (`I:cura:0`) | A Cadeira ao Pé da Cama | fica ao pé da cama o dia inteiro: a ferida anda mais depressa, e a febre tira menos | a correia nos dentes: levanta o aliado e tira o peso da ferida (`morde`) |
| O Fervedor (`I:alquimia:1`) | A Segunda Fervura | a leva que desandou volta ao fogo: rola o teste de novo, uma vez | joga a panela (`panela`) |
| O Traçador (`I:encanto:0`) | O Decalque | copia a runa de uma peça e a grava em outra, sem saber o feitiço | liga dois inimigos: o que um leva, o outro sente (`liga`) |

**As regras que elas pedem ao pé da letra**
- **O dado não se rola duas vezes.** A Segunda Fervura rola OUTRO teste, uma vez, e vale o segundo, seja qual for; a leva que já usou outra única ou o capricho não a aceita. Um Trecho na Frente rola o encontro antes de o grupo andar: é aquele dado que vale quando o grupo chega, e não outro.
- **As duas da botica param na poção Rara.** Da Épica para cima a leva rende 6: perder uma dose ali não custa nada, e salvar a leva valeria mais que a classe.
- **A prata vem de uma gaveta que existe.** O Papel que Vale Prata tira a prata da loja de lá; de Porta em Porta, das moedas dos moradores, nunca mais de um terço da bolsa de cada um. Nenhuma prata nasce.
- **O que se troca não se vende** (Um pelo Outro): tem dono, e tem cara. Serve para abrir, provar, entrar.
- **Dois Ferros no Fogo é do grupo.** A peça de freguês só entra no jornal, e não se cobra à parte.
- **O preço em PV não mata**, e a conta de Amanhã Eu Pago também não: pode deitar o Devedor no chão, vivo.
- **Os seus não escorregam** no Limo na Pedra: o musgo os conhece.
- Os tetos são os de sempre: a TÉCNICA (+40%), o número fixo (±8), o estado no inimigo (até 3 turnos), a Pele por Dentro só até apagar a pena da armadura.

**As contas de mesa: nenhuma vira mina.** Pela tabela de preços do motor (a loja paga 60 a 80% dos bens e 40 a 60% das peças; comprar custa 110%; um bloco de oficial paga 6, o de mestre, 10):

| A única | A conta | Fica em |
| --- | --- | --- |
| O que Ficou no Chão | 1 bloco, 1 por dia, só onde alguém tombou: 1/2/3 de metal Comum e 10/20/30% de chance de uma delas ser Incomum | 3,6 / 7,2 / 10,8 de prata por bloco vendendo a 80% (de osso: 1,2 / 2,4 / 3,6): o salário de um bloco, e pede uma luta antes |
| O Papel que Vale Prata | recebe 15/10/5% menos do que a loja daria, em outro lugar, até 40/120/360 | de 100 de mercadoria, 51 a 76 (sem o papel, 60 a 80): quem compra a 110 perde sempre |
| De Porta em Porta | a parte é a da loja; até 15/40/90 por semana em cada lugar, da bolsa dos moradores | comprar e vender de volta sempre perde (27% com a melhor mão de comércio: 8.5); escoa o que se fez ou achou |
| A Segunda Fervura | a leva Rara: 2 doses de 216, 288 de matéria; a segunda chance vale p × (1 − p) da leva | com 70% de acerto, +36 (Plena +73) numa leva que, comprando a matéria, dá −75: não a faz lucrar |
| Nem Cabeça nem Cauda | uma dose a menos em 2, e a loja paga preço comum | perde 5 / 29 / 173 de prata por leva (Comum, Incomum, Rara): só serve a quem bebe |
| A Pedra do Rio Serve | 5/7/9 pontos por dia, com a matéria do conserto | consertar para vender, com a melhor mão de comércio: de −17 a +8,6 por bloco (só a Plena passa do zero: +0,2 na peça Comum, +1,4 na Incomum, +8,6 na Rara, com a matéria ao preço de base; comprada a 110%, nenhuma passa) |
| Dois Ferros no Fogo | 5, 12 ou 24 pontos a mais no bloco, cada peça com a matéria dela | consertar para vender, com a melhor mão de comércio: de −0,4 a −60 por bloco |
| Come do Chão, o Caldo Grosso | não se vendem | poupam até 6/12/18 de comida por dia; o caldo gasta 3 de prata em erva e osso |
| Um pelo Outro, o Decalque | não se vendem; a gravação com o Decalque paga a essência, os blocos e o risco de sempre | nada a mais |

**A força das de luta, medida** (1.000 lutas por casa, na cena que serve a cada uma, contra a mesma pessoa sem ela; pontos de vitória na entrada e na Plena; `dados/medida_unicas.json`, 33.13). A faixa: Comum 1 a 5 ao entrar, até 10; Incomum 3 a 7, até 12.

Gumeiro +1,4 / +5,0 · Esgrimeiro +1,6 / +1,4 · Piqueiro +1,1 / +3,6 · Rimador +1,8 / +3,5 · Musgueiro +1,6 / +0,9 · Devedor +3,8 / +10,5 · Talhador +3,0 / +6,9 · Hasteiro +3,4 / +6,9 · Quebrador +4,5 / +8,0 · Arqueiro +2,1 / +5,1

As de fora da luta não têm medida de duelo guardada: na luta, é só o uso pequeno delas (33.13).

33.16 As únicas entre a gente: a ordem, o preço, a cobrança
- **A ordem é a do ofício.** Quem fala, fala pelo `fala.py`; quem vende, pelo `mercado.py`; quem cura, pelo `cura.py` ou pelo `magia_mundo.py tratar`; o ladino, pelo `manha.py` e pelo `masmorra.py`; a runa, pelo `encanto.py`. A ficha (`python3 unica.py ver`) diz a ordem inteira. A recusa vem **antes do dado**, diz o que falta, e não gasta nada. Cada uso é um evento só: o preço, o limite e o que ela fez entram juntos.
- **A que responde a uma falha** (o Casaco Vazio) para o ato e pergunta, só a quem a tem: `manha.py casaco larga=PEÇA|prata` ou `manha.py casaco nao`. Sem resposta, na virada a falha vale como sempre valeu.
- **O tempo dela é tempo.** O bloco de praça, a pá da cova, a noite de vela passam no relógio, com a fome e o sono. Se algo acontece no meio, o ato para, e diz por quê.

**A dívida e a palavra.** O que se promete tem dia e tem quem se lembre, e **cobra sozinho na virada**, sem o Mestre:

| A palavra | O que acontece quando vence |
| --- | --- |
| o Fiado | aquela loja não atende mais, quem vendeu lembra (−3), e a notícia corre como a do ladrão; `mercado.py pagar` fecha a conta e abre a porta. Não se ganha prata com ele: paga-se 20 / 15 / 10% a mais sobre o preço à vista (o dos bens, com os 10% que a loja põe neles; o da peça, sem eles: a adaga de 10 de prata deve 12) |
| o Nome no Caderno (e a Letra Miúda) | o Mestre diz se o outro cumpriu ou quebrou (`fala.py caderno QUEM cumpriu\|quebrou`); 7 dias depois do prazo, sem resposta, o caderno conta como quebrada: os que souberam lembram |
| Assinado em Sangue | no dia, o outro paga; ou não paga, e acorda com a praga |
| Vendido no Mato, a Encomenda do Rei | passou o dia, quem encomendou lembra, e a encomenda se perde |
| o Papel que Vale Prata | vence, e é papel |
| Um pelo Outro | dias depois, o dono dá pela falta; sem saber de quem |

**A MESA diz tudo o que se deve e até quando** ("O que deve", "A palavra dada e o que lhe devem", "No caderno"), e o que está pronto para usar ("Tem pronto": a runa na pele, a armadilha no bolso, a chave de um dente, a cara de hoje).

**As verdades.** A única que arranca uma verdade (a Jura que Prende, os Mortos Falam, Vai e Conta, o Pecado Contado, Pelo Telhado) não inventa a resposta. O motor escreve em SÓ O MESTRE quem tem direito a quantas perguntas, a quem, e que **a resposta é verdadeira** (ou "não sei", se quem responde não sabe). O jogador pergunta; o Mestre responde. O oculto nunca vai à mesa por conta do motor.

**O preço das coisas.** Na loja vale o maior dos motivos da venda, não a soma, e nenhum passa do teto dela (80% pelos bens, 60% pelas peças) nem, pelos bens, da folga da loja (8.5); as peças seguem no preço que o jogador decidiu (8.8). O leilão, a medida do freguês, a caça prometida e o porta a porta vendem à gente, e rendem até onde a bolsa dela vai; na medida do freguês, no contrato de sangue e no porta a porta, até um terço dela (`unica_gente.BOLSA_FREGUES`). A prata sempre sai da bolsa de alguém: nenhuma nasce.
- **A Medida do Freguês** vende a quem vai USAR a peça: quem tem mão naquela arma, ou veste aquele material, ou usa escudo, e não tem coisa tão boa (em uso ou guardada). A peça entra em uso nele, no lugar da pior. Cada freguês leva uma de cada tipo por estação.
- **O contrato de sangue** (Assinado em Sangue) paga a mais sobre o que a LOJA pagaria hoje (o preço do dia, unidade a unidade, com a fartura; onde não há loja, a parte que ela lhe daria, no preço de tabela), e só pelo que uma casa de cinco usa numa estação (`unica_gente.sangue_cabe`: 455 de comida, 114 de lenha, 5 de pano, 1 poção).
- **A encomenda** (a do Vendido Ainda Quente, a do Sinete de Mestre, a do Rei) paga pelo valor da peça PEDIDA, com o tamanho dela (a adaga, um terço da espada; a armadura diz o que cobre). Pede peça nova: a que já passou por uma prateleira não serve, e a história da peça o diz. Entregue à loja, ocupa o balcão como qualquer venda.
- **O Gole de Prova** não vale para a dose comprada naquela loja no mesmo dia, e o preço que ele segura fica dentro da folga (8.5).

**A cura.** Nenhuma única tira a ferida: ela adianta o repouso, ou faz a ferida pesar menos na luta. Somadas, com o tratamento de todo dia, a ferida grave ainda leva pelo menos metade dos dias dela.

**A fala.** As únicas entram na conta do pedido como parcela com nome. **Nenhuma compra o sim:** o que levaria a chance acima de 95% não entra (a conta diz "−N: a única não compra o sim").

**O que se leva à luta.** O giz, a runa na pele, a palavra na boca, a faixa, o caldo, o santo, a tala, o ponto, a pedra de tropeço, a armadilha no bolso, o pano e a cova se preparam fora e agem quando a luta abre. A mesa os conta na abertura ("Tino traz: o giz de brasa na espada; as juntas atadas"). O que se gastou, gastou-se.

**As da gente que também se usam na luta** (33.13): `fazer mal em ALIADO` (o Mal em Mim: puxa o pior mal do outro e fica com a parte dele) · `fazer costura em ALVO` (a ferida para de cobrar até o fim da luta) · `fazer atras em ALVO`, dito antes da primeira rodada e com um dos seus na frente (Já Estava Atrás: a primeira rodada sem ser achado e sem agir; quando a segunda abre, bate pelas costas antes de todos) · `fazer sangue em ALIADO` ou `si` (Bebe do Meu) · `fazer tripa em ALIADO` (a Linha de Tripa, junto com o golpe que feriu ou no turno seguinte) · `fazer vai em ALVO` (Vai e Conta) · `fazer bolsa em ALVO` (Quanto Te Pagam) · `fazer passa em ALVO` (Já Tive Isso) · e Hoje Não, que dispara sozinha quando um dos seus cai.

**As passivas** entram no ponto da conta, valem sempre e para todos (a gente do mundo também), e a conta as diz pelo nome: "(com a Mão no Bolso +3)", "(o Chá de Cama +0,5)", "(a Boca de Praça +7 pontos, até o teto da casa)", "(a Mão de Casa: −1 de Mana)".

**O remate do trio, fora da luta** (a cruzada de três mães): com a única feita, a terceira mão dá o seu: parte da matéria volta (o fio), uma peça do grupo recobra durabilidade (a forja), meio dia de repouso (a cura), uma dose a cada tantas (a alquimia), o preço (o comércio), a Mana (o arcano), o sangue que paga o que faltava (o pacto), e os outros que a ficha diz.

**A gente do mundo usa as suas, sem ordem:** o curandeiro com única adianta 0,5 / 1 / 1,5 dia de repouso a mais (além da passiva de cura, se a tem) e deixa a febre pegar 10 / 15 / 20% menos; o mercador puxa 1 / 1,5 / 2 pontos nos bens, e só contra o personagem; o ladrão escapa da guarda 25 / 50 / 75% das vezes em que seria pego; o mercador que lucra leva 1 / 2 / 3 de prata a mais **do lugar**. Quem o personagem conhece, a mesa diz pelo nome da única; quem não conhece, só o que se vê; a Secreta, nunca.

**Medido** (`python3 provas_unicas.py 300 so=CU10,CU11,CU12,CU13,CU14,CU15`):

- **CU10, as ordens:** 77 de 77 funcionam pela ordem delas nos três degraus, com o preço cobrado uma vez só; 77 recusas limpas a quem não as tem.
- **CU11, a prata de uma estação (91 dias), a mais do que vender o mesmo à loja** (Recebida / Firmada / Plena; o teto é a paga de quem trabalha esse tempo: 546 / 1.092 / 1.820; com a loja a 40% pelas peças e o balcão: 8.8): Quem Dá Mais 201 / 292 / 660 · o Papel que Vale Prata 396 / 422 / 448 · a Medida do Freguês 33 / 35 / 37 (um freguês só; o robô que a leva todo dia a cada morador da capital que a possa usar, 331 / 363 / 332, com 10 ou 11 fregueses) · de Porta em Porta 147 / 404 / 404 · a Encomenda do Rei 126 / 144 / 324 · o Sinete de Mestre 14 / 18 / 38 · Assinado em Sangue 16 / −4 / 9 · Vendido Ainda Quente 12 / 17 / 22 · Ler o Bolso 12 / 16 / 22 · Dois Pesos 67 / 67 / 67 · a Boca de Praça 4 / 12 / 14 · Ainda com Orvalho 3 / 34 / 42 · Vendido no Mato 19 / 30 / 39 · o Gole de Prova 2 / 11 / 16 · a Moeda de Esmola −65 (é da fala: a prata é o preço dela). Nenhuma é mina. O teto se julga sempre; o prejuízo, só na Plena e na estação inteira (N = 300): em 28 dias o Assinado em Sangue já saiu a −7, porque um freguês em quatro não pagou, e esse é o risco escrito nele.
- **CU12, a dívida cobra:** 8 de 8 (o fiado, o caderno, o contrato em sangue, a encomenda, a caça prometida, o papel, o favor).
- **CU13, a cura:** a ferida grave, tratada todo dia, leva 4 dias; com a única usada sempre que pode, 4 na maioria, 3 com o Emplastro Mascado (Plena) e a Cadeira ao Pé da Cama, 2 com a Mão do Reino, a Costura em Pé (da Firmada) e a Ferida Repartida. Nenhuma sara no mesmo dia. **A fala:** o pedido médio / grande a quem tem Vontade 50 passa 50% / 28% sem única; a melhor (a Letra Miúda, na Plena), 75% / 50%; nenhuma passa de 95%.
- **CU14, o que se leva à luta, e as nove da gente na luta:** 56 de 56 casos.
- **CU15, a gente do mundo:** 22 de 22 casos.
- **Na luta, com o robô (três contra três, 1.000 lutas por casa; `dados/medida_unicas.json`):** Vai e Conta +5,3 na entrada e +5,9 na Plena, em pontos de vitória (a faixa da Rara: 5 a 10, com 1,5 de folga). A Linha de Tripa (+0,1 / +5,3) e Hoje Não (−1,7 / −2,2) **movem mais a vida dos seus do que a vitória.** Num ensaio de 1.600 lutas por casa, naquelas em que saíram, os mortos do lado dele caíram de 154 a 138 e de 225 a 174 com a Linha de Tripa (entrada, Plena), e de 192 a 160 e a 154 com Hoje Não.

33.17 O veio da única: a sua não é igual à do outro
**Quem tem a mesma classe tem a mesma habilidade única (33.12); o VEIO é como ela mora em cada um.** O mesmo Quebra-Dedo é um em quem bate fundo, outro em quem repete, outro em quem o faz sem pensar. Só o personagem do jogador tem veio; a gente do mundo tem a de todo mundo.

| Veio | O que dá | O que custa |
| --- | --- | --- |
| **FUNDO** | os números do degrau de cima (a Recebida vale a Firmada, a Firmada vale a Plena); **na luta, ainda um quarto a mais por cima deles**. Na Plena, que não tem degrau acima: um quarto a mais fora da luta, metade a mais nela | o preço em **dobro**: o fôlego, a Mana, o PV, o cansaço, o sono, a matéria, a prata, a durabilidade, a dívida. A que não tem preço em pontos paga 2 de fôlego na luta; o Convite, cujo preço é a guarda aberta, abre-a em dobro (−6 na Defesa), sem fôlego e sem ficar exposto por cima. **Na luta, quem a usou fica exposto** (+50% no dano que leva) quando o turno dele acaba, até o fim da rodada. Fora dela, 1 de cansaço (a que já cansava cansa o dobro) |
| **LARGO** | **um uso a mais** na janela dela (a luta, o dia, a noite, a semana, a estação, a saída, a viagem), com os números do degrau dele | a vez a mais custa o **dobro** e 1 de cansaço (o Convite e a Palavra na Boca, cujo preço é a guarda aberta: abrem-na em dobro) |
| **LEVE** | **metade do preço** (o quebrado a favor dele: 1 vira nada) e **sem gastar ação** | os números do degrau de baixo; na Recebida, que não tem degrau abaixo, três quartos |
| **como todo mundo** | a regra de sempre (33.12 a 33.16) | nada |

**O preço, até o fim da conta.** Na única que é ela o golpe da arma, o fôlego que sai é o maior entre o da arma e o dela: com arma de 2, o FUNDO que "paga 2 de fôlego" paga o que o golpe já pagava, e o que pesa é ficar exposto; e o LEVE sem fôlego ainda paga o do golpe (a linha da ordem diz a conta feita com a arma da mão; em Duas na Corda o fôlego é além do tiro). O preço que mora numa escolha segue o veio (o Bebe do Meu, em si mesmo: 16% do PV no FUNDO, 4% no LEVE; na vez a mais, 16% e 1 de cansaço). Na Palavra Engolida, a Mana é a do feitiço do outro: em dobro no FUNDO e na vez a mais, metade no LEVE. A Presa Jurada FUNDA cansa 1 ao jurar.

- **O que não se dobra nem se corta:** o tempo (o bloco, a noite, a espera entre uma vez e outra), a reação, a Sanha, a palavra quebrada, o Vigor e o ano de vida. Uma unidade de matéria não se parte: o LEVE a paga inteira. A ação só o LEVE poupa.
- **O que anda por passos anda um passo:** o número contra o qual se rola, 2; o crítico, 1 (19 vira 18); o dado, um lado (d6 vira d8). O resto se multiplica e se arredonda; o meio vai para o lado da mudança.
- **Os tetos da casa valem para o FUNDO como para tudo:** o dano na TÉCNICA (+40%), o número fixo no +8, a proteção nunca abaixo de um terço, o golpe livre em 1,4 do golpe, o estado no inimigo em 3 turnos, o PV do preço que nunca mata, a escada da obra (33.14). O castigo que a única põe nele mesmo (o acerto a menos) não cresce.
- **O exposto começa quando o turno acaba**, e não no golpe a que ela responde: a Meia-Volta funda não abre a guarda a quem ele está desviando. Quem foi fundo por último na rodada não se expõe a ninguém. A luta diz: "Fulano foi fundo e ficou exposto".
- **De qual habilidade é o veio:** da primeira única que se usa da classe principal. As outras da ficha, as da segunda classe e as passivas são as de todo mundo.
- **Na obra, na saída e na viagem** vale o veio com que a ordem foi dada, até o fim dela, ainda que ele troque de veio no meio.
- **Onde um veio não muda nada, ele não se oferece, e a tela diz por quê** (das 288 que se usam, em algum degrau: o FUNDO serve a todas, o LARGO a 267, o LEVE a 220). O LARGO pede uma conta por vezes numa janela que volta sozinha (a que é "uma por obra", "uma por peça", a jura, a que vale a saída inteira não têm segunda vez). Nas seis que tiram matéria do mato (o Dízimo do Mato, o Palmo a Mais, Onde o Bicho Come, a Raiz que Grita, a Pele Pedida, Ficou no Chão) o LARGO vale só na luta: o mato não dá em dobro no mesmo dia. O LEVE pede um preço que se parta e um efeito que se perca.

**A escolha, ao nascer.** É a sexta pergunta da criação (27.2), igual para todos e **à escolha**: `6a` FUNDO, `6b` LARGO, `6c` LEVE, `6d` como todo mundo. Sem resposta, vale a de todo mundo, e quem não responde não perde nada: a troca da Firmada continua dele. O veio que não serve à única daquela build se diz, não se cobra, e ele nasce como todo mundo. O nascimento diz os números do veio dele, na luta e fora dela.

**A troca, uma vez.** Quando a classe principal chega a **Firmada**, o "Você" da MESA abre a linha "O VEIO DA ÚNICA PODE MUDAR"; `python3 veio.py ver` mostra os quatro jeitos com os números dele, `python3 veio.py troca fundo|largo|leve|comum` muda, e `troca fica` guarda o de hoje. Não custa nada, não rola nada, e fecha: naquela classe, o veio não muda mais. No meio de uma luta, não se troca. Quem larga a classe leva o veio para a nova, e a troca abre outra vez quando ela firmar.

**O que a mesa diz.** Tudo o que se lê já traz os números do veio, e não os de todo mundo: as ORDENS DE AGORA (o efeito, o preço, o exposto, a vez a mais do LARGO quando é ela que vem), a ficha (`unica.py ver`, `classe.py ver`), a oferta de uma classe nova. O que a linha promete é o que a luta faz: os dois leem o mesmo número.

**Quem já tinha nascido** antes de haver veio não tem a marca: tudo dele sai como sempre, letra por letra, dado por dado.
**A luta que ninguém vê** (24.2) não conta o veio: pesa a única pela medida de todo mundo.

**A medida** (100 duelos por casa; 300 nas 238 que ficaram na beira da faixa, 400 em 4 e 900 em 23, na cena que serve a cada única, contra a mesma pessoa sem ela; pontos de vitória; `dados/medida_veio.json`). Todas as únicas de luta que têm número, nos três veios, 720 casas, cada uma dentro da faixa da raridade (33.15) com a folga do dado:

| Raridade | quantas | a faixa: a entrada, o teto da Plena | como todo mundo | FUNDO | LARGO | LEVE |
| --- | --- | --- | --- | --- | --- | --- |
| Comum | 14 | 1 a 5, até 10 | +2,9 e +6,2 | +3,9 e +7,3 | +3,2 e +6,1 | +3,2 e +7,2 |
| Incomum | 11 | 3 a 7, até 12 | +3,7 e +6,3 | +1,9 e +5,1 | +3,0 e +6,2 | +3,8 e +5,9 |
| Rara | 66 | 5 a 10, até 20 | +5,9 e +10,8 | +4,3 e +9,4 | +5,2 e +10,4 | +4,1 e +9,1 |
| Épica | 17 | 10 a 20, até 26 | +9,8 e +14,4 | +9,8 e +11,8 | +10,7 e +13,6 | +6,9 e +12,7 |
| Única | 8 | 10 a 20, até 30 | +9,6 e +15,6 | +8,9 e +13,0 | +11,0 e +16,4 | +5,2 e +11,4 |
| Lendária | 15 | 15 a 25, até 40 | +14,0 e +18,3 | +15,2 e +18,9 | +14,5 e +18,5 | +9,7 e +20,5 |
| Primordial | 1 | 15 a 40, até 40 | +14,8 e +25,0 | +7,2 e +15,2 | +7,2 e +25,2 | +3,2 e +8,2 |
| **todas** | 132 | | +7,1 e +11,6 | +6,3 e +10,5 | +6,5 e +11,1 | +4,9 e +10,4 |

O que passava da faixa perdeu o que passou, e está escrito nas tabelas: na luta, o FUNDO da Haste Fincada, do Tiro de Aviso, do Fel no Vento e do Cuspir Brasa é só o degrau de cima, o do Tombar o Tronco, o do Por Cima de Mim e o do Limo na Pedra crescem menos do que o quarto e a metade dos outros, e o da Guarda do Caído não vai mais longe do que o degrau de cima; a vez a mais do LARGO da Mão do Dono, do Salto da Vara e do Tombar o Tronco vale um degrau menos, e a do Onde a Seta Cai vem sem a segunda flecha; o LEVE do Refrão e do Virote Guardado (um feitiço e um tiro de graça) e o do Frasco de Centelha (a Mana voltaria maior do que entrou) não se oferecem. Fora dela, o FUNDO não melhora na Plena o que faria prata demais (a Gota Forte, o Vendido Ainda Quente, que na Firmada também não adianta a próxima encomendada), o que furaria a escada da obra (a Obra Prometida, o Ferro com Sede) nem o que passaria do teto do mato (ou ficaria encostado nele), de 8 de matéria por dia por cima de quem não a tem (o Dízimo do Mato, o Palmo a Mais, Onde o Bicho Come, a Raiz que Grita, a Semente Guardada e o Sumo do Dia, medidos numa estação de 91 dias). Duas foram ao contrário, porque a funda saía pior do que não ir fundo: o Convite chama o golpe, e exposto ele levaria metade a mais justamente nele (por isso a funda paga só com a guarda); e a Ponta e o Conto, na Recebida, cresce mais do que as outras, porque dois golpes de 4 de fôlego comiam o que ela dá e a funda ficava abaixo da de todo mundo. E em duas a de todo mundo, medida com os mesmos dados, já encosta no teto, e o veio soma pouco a ela: o Passo do Raio funda, na Recebida (+17,1; a de todo mundo, +15,1), e a Mão na Goela larga, na Plena (+24,8; a de todo mundo, +23,9).

**O banco** (`python3 provas_veio.py [N] [ve1 ve2 ...]`): VE1 as tabelas · VE2 a conta dos três veios em toda habilidade · VE3 quem não tem veio não sente nada · VE4 a sexta pergunta · VE5 a troca · VE6 o texto diz o número que vale · VE7 na luta paga-se o que se diz · VE8 as ordens de fora da luta, em cada veio · VE9 as faixas · VE10 o save que já nasceu não sente nada · VE11 do nascimento à luta e de volta ao mundo · VE12 a bolsa, a escada da obra e a estação no mato · VE13 a linha que cabe no celular diz os números do veio e o exposto. **Mudou número de única, de cena ou de veio, a medida se guarda de novo:** `python3 provas_veio.py guarda 100 fora`, e depois `guarda 300 fora` (a VE9 diz quais ficaram velhas).

## 34. O peso: o fio, os laços e o perigo que chega (a etapa do peso)

> O contrato: `projeto/etapa_peso/DESENHO.md`. Os números: `tabelas_fio.py` (o fio) e `tabelas_lacos.py` (os laços e o perigo). O motor: `fio.py`, `peso.py`,
> `gente.py` (ampliado), `frentes.py` e `diretor.py`. O banco: `provas_peso.py` (PS1 a PS9; o PS7 também no `provas_ano.py`).
> Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).

34.1 **O que é.**
O mundo já tinha a memória, a opinião, os laços de família, o querer da semana e as frentes. Faltava PESO: uma história que é do personagem, gente que ama e odeia
por razão, e um perigo que chega até ele. A etapa soma três coisas, e nenhuma mexe na luta nem na Lei do Valor:
- **O FIO** (H1a): o gancho pessoal, tirado da crônica do mundo, com cinco camadas e um inimigo com relógio.
- **OS LAÇOS COM PESO** (H2a): o afeto e o rancor de cada nomeado pelo personagem; o amor, o casamento, o companheiro que quer e pode trair, o inimigo que age, a morte com nome.
- **O PERIGO QUE CHEGA** (H3a): a frente que se espalha, o mundo que não fica quieto perto do personagem, a guerra e a peste; o diretor escolhe pelo peso.

A regra vale num save a partir do **evento de entrada**: `python3 peso.py entrada` (uma vez; a segunda recusa). Antes dele, nada muda (os bancos velhos rodam iguais).

34.2 **A entrada.**
`python3 peso.py entrada` grava, num evento só (`entrada`):
1. o marco `mundo.oculto['entrada/peso']` (o dia);
2. o fio do personagem vivo (34.3), tirado pela semente e pelo estado daquele dia (a mesma cópia do save dá o mesmo fio);
3. o afeto e o rancor de cada nomeado vivo pelo personagem, pelo que a memória dele já guarda (34.5) e pelo laço:
   afeto = 6 × (peso bom) − 4 × (peso ruim) + o laço (pai, mãe, filho 50; irmão 40; jurado, amigo 40; mestre, aprendiz 30; parente 20; cônjuge 60);
   rancor = 8 × (peso ruim) − 2 × (peso bom) + o laço (inimigo 60, rival 20). O afeto começa alimentado no dia do último fato bom (só do laço: no dia da entrada).

A saída inteira vai a `mundo/saidas/entrada_peso.txt` (SÓ O MESTRE): o fio inteiro, quantos têm afeto e rancor, os maiores, os companheiros com o querer e o preço.
O personagem que nasce num mundo que já passou pela entrada (`cria.py nasce`) nasce com o fio e com o afeto que o laço de sangue dá (um evento `gera`).
(LEITURA) O mundo gerado (`gera.py`) não põe o marco: a regra entra pela entrada, como a dos atributos e a das classes; assim o ano dos bancos velhos não muda.

34.3 **O fio.**
**O antepassado, pelo berço.** Forja: um dos mestres da crônica (os que forjaram as peças altas: "O mestre Constança forja o Martelo da Aurora (Lendária)"). Caça, guarda, templo, torre, bruxa, druida:
uma lenda morta. Nobre, mercador, botica, rua: uma casa caída. (Sem mestre, lenda ou casa na crônica, o tipo seguinte.) O berço se lê no `sobre` do personagem, ou pelo pai ferreiro.

**A herança.** Do mestre: a peça que ele forjou, onde ela está hoje (60), ou a bigorna dele (40); da lenda: a peça (70) ou o túmulo (30); da casa: o selo e os papéis.
A peça é a do mundo (quem a tem, tem; a crônica diz qual é). A bigorna, o túmulo e o selo ficam guardados numa masmorra que ninguém limpou (ruína, cripta, mina, toca).

**O erro** (casa com o tipo do antepassado): o aprendiz que traiu · o pacto · a peça que prende alguma coisa · a dívida da casa · a guerra que a peça causou · a prisão.
Cada erro diz que papéis e que frentes casam com ele, e os títulos das camadas do inimigo.

**O herdeiro do erro (o inimigo) e as CAMADAS DO INIMIGO** (1 a 3: pesos 3, 4, 3). Cada camada tem um nível-alvo, do nível do personagem + 10 (a primeira) até
nível × 3 + 20 (a última): "alguém muito forte". Serve quem já existe e casa (o dono de uma frente do tipo do erro, alguém do papel, um rival), vivo, fora da família, com o
nível de 0,75 a 1,6 vezes o alvo; senão nasce um novo (o nível certo, uma arma, e a prata dele SAI do lugar onde nasce: 10% até 60; a prata nunca nasce).
Quando o dono de uma frente do mundo é o inimigo, ela é a RAIZ do erro: cada camada aberta tira um passo dela também.

**AS CINCO CAMADAS** (abrem em ordem; cada uma tem uma chave que o estado confere e DÁ uma coisa pelas portas de hoje):

| # | A chave | O que dá |
| --- | --- | --- |
| 1 | QUEM LEMBRA conta (um ancião, escriba, bardo, sacerdote, curandeiro ou ferreiro que viu o sangue; ele conta se a opinião dele sobre o personagem for 0 ou mais). Morto ele, o que deixou: Percepção contra 27 no lugar dele | o antepassado e o erro; ao ferreiro, a receita do mestre (o preparo da receita até o Raro); a quem não forja, +3 de fama |
| 2 | INVESTIGAR no lugar do antepassado: Percepção contra 27 (+ o por cima da Inteligência), 1 bloco | o caminho até a herança (onde está, com quem) |
| 3 | O FEITO: o ferreiro forja uma peça Rara ou melhor depois da segunda camada; os outros limpam uma masmorra (com ele nela) | o nome do inimigo (e o título da camada dele) |
| 4 | O LUGAR DA HERANÇA: Percepção contra 25 lá (ou na porta da masmorra), 1 bloco | uma alcunha: "o Sangue de Guiomar" (dons.alcunha, boa) |
| 5 | A HERANÇA NA MÃO (a peça com o dono = ele; a masmorra da herança limpa, com ele nela), ou O ERRO DESFEITO (todas as camadas do inimigo mortas) | a peça do mestre leva o legado da Roda (5 lutas de verdade com ela, a porta de hoje); a bigorna vai à forja do lugar dele (o preparo da bigorna até o Épico); o selo e o túmulo: +6 de fama; o erro desfeito: +10 de fama |

`python3 fio.py investigar` abre a camada 1, 2 ou 4 onde ela pede (o dado do jogador, `teste.rola`, uma vez; a camada 1 com quem lembra não rola: ele conta ou não).
As camadas 3 e 5 abrem sozinhas quando o estado as fecha (a virada do dia confere; um evento `fio` por camada).

**O MESTRE ANTEPASSADO É O DO LEGATÁRIO** (o capítulo 33): quando o antepassado é um mestre de peça Única ou Lendária, o fio guarda a chave do Legatário da Bigorna dele
(`L:` + o nome); a quinta camada grava essa chave em `marca.feitos_classe` (a chave do LEGADO da classe fecha) e a peça dele, na mão, leva o legado da Roda.
A cadeia das quatro obras (`classe.py cadeia`) é a do mesmo mestre: o fio a abre (a herança na mão) e o inimigo a guarda (o passo 5 do relógio toma a peça).
O mestre de peça Épica ou menor (no save de hoje: o Guiomar do Martelo da Fome) não tem Legatário: o fio dele dá a bigorna, a receita e a alcunha.

**O RELÓGIO DO INIMIGO**: uma frente do tipo `fio` ("o herdeiro do erro"), dono o inimigo de agora, força 3 a 5 (+ a camada do inimigo). Anda por semana contra a resistência,
COMO AS OUTRAS (2d10 + força contra 17 + resiste + guarda ÷ 20, −3 antes do passo 2). Cada camada aberta tira um passo. Cada passo muda número no mundo, e o que ele leva SAI de alguém:
1. compra metade do metal do lugar do personagem (paga ao lugar); 2. leva um aprendiz do lugar (o laço muda de mestre); 3. põe preço na cabeça: +2 de bando na estrada dele
(e paga 20 de prata a ela); 4. leva um amigo (o de maior afeto, 40 ou mais: muda de lugar e lembra quem o levou); 5. toma a herança (a peça muda de dono; a guardada é tomada);
6. o erro se fecha: sem volta (+5 de fama ao inimigo; o fio fica PERDIDO: só o erro desfeito, ou a herança tirada do inimigo, fecha a quinta).
O sinal de cada passo é notícia no lugar do personagem (ele vê o efeito, não a frente); a frente do fio NÃO entra nas "frentes que você conhece", não se investiga
(`frentes.py investigar` recusa), não tem missão contra ela e o fim dela não vai à janela do mundo.
**Morto o inimigo**, a frente barra e nasce a da camada seguinte do inimigo (dois passos atrás de onde a outra estava); morto o último, o erro está desfeito.
Morto depois do passo 6, o mesmo (a virada confere).

34.4 **O que vai à mesa.**
- No "Você": `**O fio** (fio.py ver): k de 5 camadas · a pista da próxima` (a pista em palavras do mundo: "Ofélia em Castro do Sal conheceu gente do seu sangue, e lembra").
- `fio.py ver`: as camadas abertas e o que cada uma deu (o nome do inimigo só depois da terceira).
- Na gente do lugar: o degrau pelo GESTO ("sorri ao ver você", "abraça você", "vira a cara", "guarda mágoa"); o número do afeto e do rancor, nunca.
- No SÓ O MESTRE: uma linha do fio (o antepassado, o erro, o inimigo e a camada dele, o relógio, a próxima chave), uma dos laços que pesam (os amigos do peito, os inimigos,
  a lealdade baixa) e o mundo quieto em volta dele. `fio.py mestre` e `peso.py ver` mostram tudo. `gente.py ver PID` ganha o afeto, o rancor e a lealdade (SÓ O MESTRE).
- A MESA cresce no máximo 0,6 KB com a entrada (o save de hoje: 309 bytes).

34.5 **Os laços com peso.**
**O afeto e o rancor** (0 a 100 cada, separados: alguém pode amar e guardar mágoa; só pelo personagem). Todo fato da memória move os dois com o MESMO peso que a memória grava
(as portas do Carisma e da Empatia, do capítulo 32, entram por aí): o fato bom, +6 de afeto e −2 de rancor por ponto; o ruim, +8 de rancor e −4 de afeto por ponto.
**A mágoa dura:** o afeto sem fato bom há 28 dias cai 2 por semana (o do sangue não cai abaixo de 30; o do sangue que mora no mesmo lugar não cai); o rancor cai 6 por estação.
**A opinião não muda:** segue a soma da memória, de −10 a +10. A missão oculta (o pedido de confiança selado, opinião 4), o pedido do ferreiro e o exame leem a OPINIÃO; o afeto é
outra conta, que só os atos desta etapa leem.

**Os degraus:** conhecido · amigo (afeto 40) · amigo do peito (70) · inimigo (rancor 60); a mágoa (rancor 30) aparece no gesto mesmo no amigo.
- **O amigo do peito ajuda sem ser pago:** por semana, no mesmo lugar, 30%: dá 10 de prata ao personagem que tem menos de 20 (se tem 30 ou mais), ou avisa do que vem (a verdade que dói).
- **O inimigo age no querer da semana dele** (40%): o boato (−1 na memória de dois do lugar dele), a denúncia, o capanga (paga 5 de prata à estrada), a venda ao inimigo do fio.
- **O presente** (`gente.py presente PID PRATA`): a prata vai a quem recebe; vale +1 (até 5), +2 (até 20), +3 (60 ou mais); um por pessoa por semana conta.

**O amor e o casamento.** A corte (`gente.py corte PID`, 1 bloco): pede o afeto 70, o rancor abaixo de 30, os dois livres, de 16 anos para cima e fora da família;
Carisma contra 29 (−1 a cada 5 de afeto acima de 70). Aceita, vale 91 dias. O pedido (`gente.py pede PID`): quem decide é a outra pessoa (o dado do mundo: 35% + 1% por ponto de
afeto acima de 70 − 2% por ponto de rancor, até 95%); aceito, a festa: 30 de prata ao lugar e 4 blocos; o cônjuge vem morar com ele, a família do cônjuge vira laço (parente).
O cônjuge tem o querer da casa: gasta de 2 a 8 da prata do personagem por semana no lugar; a semana junto, +2 de afeto; longe, +3 de rancor; com o rancor acima do afeto, vai embora
(o laço sai, ele volta para onde veio, lembra "fui embora: não aguentei mais" (−4), a notícia). A volta é possível pelos atos: livre de novo, a corte e o pedido valem como da primeira vez. (Os filhos ficam fora.)

**O companheiro com querer e ganância** (quem tem com o personagem o laço jurado, aprendiz ou amigo): quer prata (40), fama (20), uma peça (15), vingança (15) ou voltar para casa (10),
com um preço (da semente, fixo na pessoa). `gente.py paga PID` paga (a prata do preço; a vingança e a casa, o Mestre atesta); a fama e a peça se pagam pelo estado. Sem paga há 28 dias,
+3 de rancor por semana. **A lealdade** é o afeto menos o rancor: abaixo de 10, com uma OFERTA DE FORA (o inimigo do fio vivo; um rival no lugar dele; o dono de uma frente viva ali),
trai pelo dado do mundo (15% + 1% por ponto abaixo de 10, por semana): o laço vira inimigo, leva até metade da prata do personagem (até 3 vezes o preço; a prata vai para ele),
a notícia; se a oferta foi do inimigo do fio, o relógio anda um passo.

**A inimiga que vira amiga:** o motor não proíbe; o rancor e o afeto mudam pelos atos e pelo tempo. **A morte com nome:** quem morre deixa fato de peso (+3, de quem morreu, o luto)
na memória de quem tinha laço com ele; a notícia diz quem ficou; o amigo do personagem que morre vai ao SÓ O MESTRE.

34.6 **O perigo que chega.**
- **O diretor escolhe pelo peso** (`diretor.py`; continua sem gravar nada): 2 × o passo + a força + 2 × (2 − estradas) + 4 se toca gente de laço do personagem (mora onde a frente está,
  ou tem afeto 40 por ele) + 2 se andou na semana. A pauta diz "toca gente dele".
- **A frente que se espalha:** a de tipo que anda (horda, bando, culto, cartel, praga, peste, guerra, calamidade), no passo 4 ou mais, abre um RAMO num lugar de povo vizinho,
  pelo dado do mundo, 10% por semana, até 2 ramos por frente (o ramo é a mesma frente, com o mesmo dono e a força dela, e anda o primeiro passo).
- **O mundo não fica quieto:** sem frente viva a duas estradas do personagem há 28 dias, a chance de um ramo perto dele é 40% na quarta semana, +20% a cada semana a mais.
  No máximo um ramo novo perto dele a cada 28 dias.
- **A guerra:** o desfecho da ambição do trono vira a frente da guerra, na capital, contra a casa que quis a coroa: o pedido de armas aos ferreiros do lugar (3 armas Comuns,
  pagas a 60% do valor, do bolso do senhor; o metal sai do lugar), e o que ela muda pelo caminho dela.
- **A peste:** 1 em 3 ramos da praga do gado vira a peste (a febre que pega gente): a cada passo que adoece, 3 do lugar perdem 40% do PV máximo; quem já estava fraco morre (a regra do
  corpo). O personagem não adoece por ela: é o Mestre quem diz, na cena (LEITURA).

34.7 **As medidas (o banco).**
PS1 a luta igual com e sem o afeto e o fio nas fichas · PS2 a entrada determinística, um evento, a segunda recusa · PS3 o fio de 12 ferreiros (e dos outros berços) com as cinco chaves
cumpridas pelo estado · PS4 o relógio (anda, recua, o passo 6 sem volta, o inimigo morto passa a camada) · PS5 a prata fecha · PS6 os robôs (o namorador casa, o sovina é traído,
o generoso não; a mágoa dura) · PS7 o morador vê frente perto em cada estação, nenhum mês com dois ramos perto · PS8 o oculto não vaza · PS9 a MESA, até 0,6 KB.

34.8 **Fora desta etapa.**
Os filhos; o reino que o personagem governa; o fio dos rivais (só o personagem tem fio); a reescrita dos dias já jogados (o fio nasce na entrada, como o segredo que já estava lá).

## 35. As peças do mundo: a história, o tesouro, a obra do mundo e os preços (a parte 2, fase 5a)

> O contrato: `projeto/etapa_efeitos/DESENHO.md`, 4.6 (os efeitos com preço), 4.7 (as peças do mundo), a fase 5a da seção 11 e as metas MU1 a MU5.
> Os números: `tabelas_pecas.py` (nenhum número da fase mora fora dela). O motor: `pecas.py` (novo), e os ganchos em `luta.py`, `magia.py`, `pessoas.py`, `estado.py`,
> `itens.py`, `oficio.py`, `maldicao.py`, `ato.py`, `masmorra.py`, `mercado.py`, `rivais.py`, `gente.py`, `efeitos.py`. O banco: `provas_pecas.py` (MU1 a MU5; roda também
> dentro do `provas_mundo.py`). Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).
> A fase 5b (o grau 5 da magia, MU6) fica para depois.

35.1 **O que é.**
Até aqui só a peça que alguém forjou tinha efeito escolhido. O mundo tinha as peças altas da crônica (o Martelo da Aurora, o Arco da Última Noite) com nome e história e
nenhum efeito, o tesouro das masmorras nu, e o rival e o ferreiro do mundo forjando por uma chance fixa. A fase 5a dá efeito ao mundo:
- **As peças da história** ganham efeitos pela SEMENTE (35.3) e, da Lendária para cima, um **poder de lenda** (35.4).
- **O tesouro** da masmorra e do dragão sai com efeito pela chance da categoria (35.5).
- **O rival que forja e o ferreiro do mundo** rolam a mesma Lei do Valor da forja, com a faixa, e escolhem sozinhos; a loja escolhe ao comprar (35.6).
- **Os efeitos com preço** (35.7): a **Sede** do Ferro Rancoroso e a **peça de vidro**. Cada um compra uma porta adiantada; uma porta adiantada por peça (o vidro, a Sede ou o degrau emprestado).

A luta e a Lei do Valor só mudam onde o DESENHO diz: a Sede, o vidro e o poder de lenda. Sem nenhum deles numa luta, a luta é a mesma, dado por dado
(o `provas.py 600` e o `estresse.py 1500` saem iguais).

35.2 **A entrada.**
A regra vale num save a partir do **evento de entrada**: `python3 pecas.py entrada` (o Mestre, uma vez; a segunda recusa: "já rodou neste save"). Num evento só (`entrada`):
1. o marco `mundo.oculto['entrada/5a']` (o dia);
2. cada peça da história sem efeito ganha os efeitos da semente (35.3), e uma linha na história dela ("o que a crônica conta desta peça é verdade");
3. o tesouro que já jaz no mundo rola a chance da categoria (35.5), em rolagem oculta.

A saída inteira vai a `mundo/saidas/entrada_pecas.txt` (SÓ O MESTRE): cada peça da história com o que ganhou, os poderes de lenda e o tesouro que saiu com efeito.
O jogador sabe que as peças da história ganharam efeitos; o que cada uma tem, ele descobre ao ver a peça ou por boato. A MESA não muda (nada da entrada vai a ela).
(LEITURA) O mundo gerado (`gera.py`) não põe o marco e nada ganha efeito sem a entrada, como nas entradas dos atributos, das classes e do peso: os bancos velhos não mudam.
(LEITURA) A peça da história que já tiver efeito na hora da entrada (posto à mão pelo Mestre) fica como está.
(LEITURA) "O tesouro que já jaz": a peça de luta Rara ou melhor, sem dono, sem efeito, numa sala (de masmorra ou de covil), que não é da história nem ficou com o corpo de um morto.

Para olhar sem gravar: `python3 pecas.py ver` (as peças da história, com o que têm ou o que a semente daria) e `python3 pecas.py semente ITEM`
(também `python3 efeitos.py semente ITEM`): só o Mestre.

35.3 **As peças da história, pela semente.**
**Quem é peça da história.** A peça de luta (arma, armadura, escudo, foco, amuleto), da Épica para cima, cujo nome termina numa palavra de tema (35.4) e cuja história
traz a crônica em anos ("Ano 1060: ..."). A peça forjada hoje, com sinete e Dia, não é. (LEITURA: o DESENHO diz "as peças altas da história"; o reconhecimento é este.)

**Os efeitos** saem de uma FUNÇÃO PURA da semente do mundo e do nome da peça (mais o tipo, a arma e a categoria que o nome carrega): a mesma semente dá os mesmos efeitos,
sempre, em qualquer cópia; olhar não grava nada.
- **Quantos:** o teto de efeitos da categoria (são obras-primas). Se a porta da peça não abre tantos (o amuleto Lendário: cabem 5 dos 6), todos os que cabem (LEITURA).
- **O primeiro** é o do **tema do nome**: o primeiro da lista do tema que cabe na peça. Os dois do D1 vêm na frente (da Aurora: Luz e Certeira; do Silêncio: Atar e Aturdir);
  os outros da lista são a LEITURA da construção para o tipo de peça que os dois do D1 não cobrem (a Luz não cabe num escudo; o Atar não cabe numa armadura).
- **Os outros**, entre os que cabem na peça e na porta da categoria dela (sem degrau), na ordem da semente; nunca repetido.
- **Nunca** cheio, nunca efeito com preço (a Sede, o vidro), nunca o defeito nem um dos de antes, nunca apelão de regra do catálogo (o apelão da peça da história é o poder de lenda).
- **A Caçadora** que a semente der leva o tipo pela semente: bicho, morto, gente ou dragão (LEITURA: o povo fica de fora; ele pede um povo com nome).
- **Da Lendária para cima**, também o **poder de lenda** do tema (35.4), por último, fora do teto.

35.4 **Os temas e o poder de lenda.**
O tema é a palavra do nome (D1, 2.12):

| Tema | O nome diz | O primeiro efeito (a ordem) | O poder de lenda |
|---|---|---|---|
| a Aurora | da Aurora, da Vigília | Luz, Certeira, Foco Certeiro, Temível, Coragem | **a primeira luz** |
| o Juramento | do Juramento, da Promessa | Firmeza, Robusta, Firme, Guarda, Não Quebra | **o voto que segura** |
| a Noite | da Última Noite, do Eclipse, do Corvo | Medo, Temível, Coragem, Domínio | **a noite que não acaba** |
| o Rei Velho | do Rei Velho, da Ponte, da Coroa Partida | Guarda, Guardiã, Couraça, Aparadora, Derruba, Firmeza, Foco Certeiro | **ninguém passa** |
| o Inverno | da Serra, do Inverno | Couraça, Expõe, Guarda Mágica, Guarda, Chama | **o frio que prende** |
| o Lobo | do Lobo, do Sangue Antigo, da Viúva, da Fome | Sangria, Vampira, Regenera, Temível, Coragem, Chama | **a lâmina que lembra** |
| as Cinzas | das Cinzas, do Primeiro Fogo | Brasa, Chama, Devolve, Temível, Guarda Mágica | **o fogo que pula** |
| a Maré | da Maré, do Exílio | Arrancada, Ponta Certa, Aparadora, Leve, Não Quebra | **a volta da maré** |
| os Sete | dos Sete | Segundo Golpe, Varredura, Devolve, Guardiã, Foco Certeiro, Coragem | **os sete de uma vez** |
| o Silêncio | do Silêncio | Atar, Aturdir, Refletora, Firmeza, Robusta, Foco Certeiro | **o silêncio** |

**O PODER DE LENDA** é um efeito de regra só daquela peça (a chave `lenda_TEMA`), com o dito do tema. (LEITURA) Conta como o **apelão de regra** da peça: fora do teto
de efeitos, um por peça, ocupa 2 lugares na sintonia, e dorme como o apelão que não é o acordado (EF8). Só entra na peça Lendária ou acima cujo nome diz o tema.
Cada um foi medido no cenário dele (MU5; 2.000 lutas), de 20 a 40 pontos de vitória:

| O poder | O que faz | O cenário | Medido |
|---|---|---|---|
| a primeira luz ("quem anda com o dono não treme, e ele sai antes de todos") | a luta inteira, uma ação a mais por rodada (a Arrancada que não acaba); quem o enfrenta, −8 no acerto (a luz nos olhos); no começo de cada rodada, os aliados a 2 casas saem do abalado e do acuado | o duelo espelhado | 24,1 |
| o voto que segura ("contra quem ele jurou, o dono não cai") | uma vez por luta, o golpe de quem o dono jurou que o derrubaria o deixa com 75% do PV; não gasta o salvamento do dia | o duelo contra o jurado | 24,8 |
| a noite que não acaba ("o escuro é do dono") | no escuro, o escuro não pesa no golpe nem no tiro do dono, e pesa 3 vezes no dos inimigos dele | o duelo no escuro | 25,0 |
| ninguém passa ("enquanto o dono está de pé, ninguém toca em quem ele guarda") | todo golpe em quem o dono guarda, e em todo aliado colado a ele, vai no dono, sem gastar a reação; guardando alguém colado, o dono é o muro: +3 na Defesa e 40% menos de dano em todo golpe que leva | três contra três, o dono de escudo guardando o do lado | 32,0 |
| o frio que prende ("o que o frio toca não anda") | o golpe que fere deixa o alvo exposto até o fim da rodada seguinte, e preso (não anda; a Defesa do preso) enquanto exposto | o duelo | 23,1 |
| a lâmina que lembra ("o terceiro golpe no mesmo corpo não acha armadura") | do 3º golpe que acerta o mesmo alvo em seguida (trocar de alvo zera a conta; o erro não), a armadura não conta | o duelo | 36,3 |
| o fogo que pula ("o fogo dele não fica num corpo só") | o golpe que fere abre um filete de fogo (80% do golpe por rodada, 3 rodadas) no alvo e em cada inimigo colado a ele; no começo de cada rodada, o fogo pula de cada queimado aos colados dele | o Lendário de 120 contra dez Únicos de 60 | 27,4 |
| a volta da maré ("quem tenta o dono leva a volta") | até 2 vezes por rodada, golpeado de perto (acerte ou erre), o dono dá um golpe de graça em quem o golpeou | o duelo | 25,6 |
| os sete de uma vez | uma vez por luta, o golpe que acerta pega também cada outro inimigo colado, com o dano inteiro | o Lendário contra dez | 24,4 |
| o silêncio ("o atado não grita nem chama") | o golpe que fere ata (a carga de Mana do Atar) e cala o alvo até o fim da rodada seguinte; o calado, o atado e quem está a 3 casas do dono não lançam feitiço nem dão ordem (o feitiço que estava saindo se corta); o golpe desfaz o escudo de feitiço do ferido e o que ele canalizava, e solta o dono do feitiço que o prendia ou cegava | o clérigo contra o mago | 31,6 |

(LEITURA) O D1 dá o nome e o dito de cada poder; o número é da construção. Os que a primeira forma deixava abaixo de 20 foram fortalecidos até a faixa, cada um no
espírito do dito: a primeira luz ganhou a ação a mais a luta inteira e a luz nos olhos; o voto, 75% do PV; ninguém passa, o muro (sem ele, no três contra três o dono já é o
alvo da frente, e o redirecionar quase não acontece); a lâmina que lembra não zera no erro; o fogo que pula, o contágio de rodada; a maré, as duas voltas e a volta no erro;
o silêncio, a aura de 3 casas e o corte do feitiço que está saindo (sem eles, o mago lança de longe antes do primeiro golpe).
(LEITURA) "Quem o dono jurou": quem o dono guarda em rancor (o rancor do peso, da mágoa para cima), o rancor das obras dele (`rancor=`) e o das peças dele com Sede.
Vai à luta no `estado.lutador` só de quem veste a peça do Juramento.

35.5 **O tesouro.**
A peça de luta Rara ou melhor que nasce no tesouro (a masmorra, `masmorra.gera`; o covil do dragão) sai com efeito pela chance da categoria, em rolagem oculta:
Rara 1 em 4, Épica 1 em 2, Única 3 em 4, Lendária ou acima sempre; um efeito, dois da Única para cima (até o teto da categoria); entre os que cabem na porta, nunca um apelão
de regra, nunca cheio, nunca preço. O dado é à parte do dado da masmorra (`estado.sorte_fixa`, pela semente e pela chave do tesouro): a masmorra gerada depois da entrada tem
a mesma forma e as mesmas peças que teria antes; só os efeitos são novos. Medido (MU2, 2.000 por categoria): Rara 25,4%, Épica 48,7%, Única 76,5%, Lendária e acima 100%.

35.6 **A obra do mundo: o rival, o ferreiro, a loja.**
- **O rival que forja** (`rivais._r_forja`, o núcleo levado à capital): a obra rola a **Lei do Valor** de quem forja, como a do jogador: a conta do ferreiro mais hábil da
  capital (`oficio.valor`: a mão, a bancada do lugar, a matéria Rara e o núcleo, as ferramentas; o teto pela mão), **os quatro dados do dado do mundo** (o acaso, sem capricho), os dados especiais
  (três 1 perdem; dois 1, uma abaixo; um 1, um efeito a menos; dois 20, a obra-prima), e a faixa: os efeitos, os cheios e o teto pela conta da forja. Sai a chance fixa de antes
  (`forja_chance`). Perdida, o núcleo se vai. (Sem ferreiro na capital: a soma de quem não é do ofício, `SEM_FERREIRO` = **40**, com a matéria e o núcleo.)
- **A oficina do ferreiro do mundo** (a decisão do Mestre sobre a D1: o mestre de uma capital não trabalha sem ferramenta). O ferreiro que não é o jogador forja com as
  ferramentas e o preparo da oficina dele, pela mão (`tabelas_pecas.OFICINA_MUNDO`): o **Mestre** (mão 6 ou mais) com o martelo e a tenaz da categoria do nível da oficina do
  lugar (a grande forja da capital, 3: Épicos, +7 e +7) e os quatro preparos (+8); o **Treinado** (4), uma categoria abaixo e dois preparos (+4); o **Iniciante** (2), duas
  abaixo e nenhum preparo; o Leigo, nada. O preparo só vale na obra até a categoria das ferramentas; de cada coisa, o melhor entre a tabela e o que ele tem de verdade.
  É só conta (`pecas.oficina_do_mundo`, na `pecas.obra`): não nasce item nem prata no save. **Ferord usa as ferramentas dele de verdade**, do save; a tabela não vale para ele.
- **O ferreiro do mundo** (`gente`, a obra da semana para a loja): a obra Comum rola a mesma lei; perdida, o metal se vai sem peça; tosca, sai tosca; os efeitos da faixa
  ficam na peça. (LEITURA) A peça da loja segue Comum (o teto da obra dele é a Comum: a lei decide se sai, tosca e os efeitos), para a prateleira e a prata da loja não mudarem.
- **Quem escolhe:** o mundo escolhe sozinho na hora (5.7, `oficio.escolhe_sozinho`): pelo PAPEL de luta do dono (o guerreiro, o guarda, o caçador, quem lança), senão
  pelo JEITO de quem forjou (sorteado pela semente). Nada fica por escolher.
- **A loja escolhe ao comprar:** a peça com efeitos por escolher que a loja compra (`mercado`, vender_peca) é escolhida ali, pelo jeito da loja. (LEITURA)

Medido (MU3): o mestre da capital leva o núcleo Épico ao Épico em **27% de 2.000 obras** (a meta do Mestre do mundo: 25 a 45%; sem a oficina, 3%);
60 obras do rival em 6 mundos e 120 do ferreiro, todas pela lei e pela faixa, as escolhas todas pelo papel do dono.

35.7 **Os efeitos com preço.**
**A SEDE (o Ferro Rancoroso).** Nasce da obra aberta com rancor declarado: `python3 oficio.py forjar arma ... rancor=QUEM` (a vingança contra alguém com nome, ou o luto de
alguém com nome morto; não quem forja). Se a peça sai arma Épica ou acima com pelo menos um efeito por escolher, a Sede toma o lugar de um deles e a peça sai **maldita**
(a maldição "a Sede", míngua, da categoria da peça). Não nasce com degrau emprestado nem com vidro (a porta adiantada é uma só).
- **Na luta:** a ordem `sede` (1 ação, uma vez por luta) acorda a Sede: +50% de dano até o fim da luta (no grupo PEÇAS da pilha). Quem o jogador não comanda acorda a Sede
  quando o PV cai abaixo da metade (LEITURA).
- **O preço:** a mão não larga a peça enquanto a maldição dura (13.3, a peça maldita); a maldição **não anda na virada**: anda **um passo por luta em que a Sede acorda**
  (a luta que volta ao estado, `ato.luta_fecha`), e **desce um passo a cada 7 dias sem ela**. No passo 5 come o PV como as outras; no 6, mata, na virada (LEITURA: a morte
  vem no relógio, como nas outras maldições, não no meio da luta).
- **A contrapeça** a quebra: uma arma de quem carrega o ferro, da mesma categoria ou acima, **forjada em paz** (com sinete, sem Sede, não maldita), **em uso na mão**
  (a arma ou a segunda arma). Na virada (ou no `maldicao.confere`), a maldição se desfaz, a Sede sai da peça e ela deixa de ser maldita. (LEITURA: "forjada em paz" = tem
  sinete e não tem Sede; "posta na mão" = em uso como arma ou segunda arma.) Ferord pode forjá-la e vendê-la a quem carrega um ferro.

**A PEÇA DE VIDRO.** `python3 oficio.py efeito ITEM CHAVE vidro`: um efeito de regra **da força de cima** (um forte numa Rara) ou um de número com o **valor de duas
categorias acima** (o Gume de +40% numa Rara: perto de +16 pontos). Nunca cheio, nunca degrau emprestado, uma porta adiantada por peça; (LEITURA) nunca apelão de regra
(os apelões do catálogo são todos da porta Lendária: o "apelão numa Única" do DESENHO não tem efeito hoje).
- **O preço:** quando o dono cai numa luta (caído ou morto; não o que se rende nem o que foge; o salvo pelo Imortal não caiu), cada peça de vidro que ele veste
  **se parte** (durabilidade 0) e o efeito de vidro some para sempre (a luta que volta ao estado o tira). Consertar devolve a peça sem ele.

35.8 **O que vai à mesa e o que não vai.**
Vai: a peça que o jogador vê (`itens.py ver`, `efeitos.py ver`) com os efeitos e o poder de lenda em palavras; o vidro dito ("de VIDRO: some se o dono cai numa luta");
a Sede e o frio da maldição ao pôr em uso; o vidro que se parte e a Sede que acorda, na narração da luta.
Não vai: a saída da entrada, o tesouro que ainda ninguém achou, a semente (`pecas.py ver|semente`), o passo da maldição (o jogador sente, não conta).
Medido na cópia do save (Dia 157): a MESA não cresce (0 bytes).

35.9 **As notas do Mestre (confirmadas).**
- **O rival que forja pela lei (a D1, decidida):** pela lei sem ferramenta, o mestre da capital levava o núcleo Épico ao Épico em 3% das obras (pela chance de antes, 60%).
  O Mestre aceitou a Lei do Valor para o rival e para o ferreiro (o mundo é igual para todos) e deu ao ferreiro do mundo a oficina dele pela mão (35.6): agora, 27%.
  Efeito ao lado: o ferreiro da loja, com as ferramentas, perde menos metal e põe mais efeitos na peça Comum (120 obras: nenhuma perdida e 113 com efeito).
- **O poder de lenda fora do `TE.EFEITOS`:** as chaves novas (`lenda_*`, `sede`) moram em `tabelas_pecas` e no catálogo da peça (`itens`), não no catálogo de luta
  (`tabelas_efeitos.EFEITOS`), para o EF1/EF2 do `provas.py` e o dado do `estresse.py` não mudarem.
- **A Sede e as condições:** a condição nova da maldição (`contrapeca`) entra em `CONDICOES_VALEM`, ao lado de `MALDICAO_CONDICOES` (que o estresse sorteia e não muda).

## 36. O grau 5 da magia e a régua dos 24 (a parte 2, fase 5b)

> O desenho: `projeto/etapa_magia5/DESENHO.md` (as respostas do jogador, seção 10: **1a · 2a · 3a**). As metas: a seção 7 do desenho (MU6 a MU12) e a MU13 (a entrada).
> Os números: `tabelas.py` (os cinco no `FEITICOS`, `GRAU_MAX`), `tabelas_magia.py` (a régua, os cinco na luta, `GRAU5`, `RAIO`, `ROBO`) e `tabelas_magia_mundo.py`
> (`ESTUDO`, `DIVIDA_GRAU`, `GRAU5`, `ESCRITOS5`, `NOMES5`, `MARCO5`). Nenhum número da fase mora fora deles.
> O motor: `magia.py` (a régua, o robô, os cinco, o preço na luta, o retrochoque), `luta.py` (o turno a mais da Hora Parada), `magia_mundo.py` (o estudo, o preço no mundo, a virada),
> `magia5.py` (novo: a entrada), `estado.py` (a `mana_funda`, as moedas do preço no `lutador`, os anos no evento da luta), `pessoas.py` (as moedas vão à ficha), `ato.py`
> (a luta que volta ao estado chama o `magia_mundo.volta5`), `encanto.py` (o grau 5 não se grava), `estresse.py` (o acaso dele só sorteia do grau 1 ao 4).
> O banco: `provas.py [N] magia5` (MU6, MU7, MU9 a MU12, na luta) e `provas_magia5.py` (MU8, MU10 no mundo, MU13; roda também dentro do `provas_mundo.py`).
> Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).

36.1 **O que é.**
A magia tinha 24 feitiços numa régua de cabeça para baixo (os mais fortes eram de grau 1) e o quinto degrau vazio. A fase 5b faz duas coisas:
- **A régua dos 24** (36.3): os fracos sobem até o piso do grau deles, o único acima do teto (o medo) desce um ponto, e o robô (quem o jogador não comanda) para de errar
  em cinco feitiços. A faixa: grau 1, de 5 a 20 pontos; graus 2 e 3, de 10 a 20; a cura, a arma de quem lança, os ritos e o truque ficam fora da régua (mostrados).
- **O grau 5** (36.4 a 36.8): cinco feitiços, um por tradição (o arcano tem dois), que valem um apelão (de 20 a 40 pontos), saem uma vez por luta e cobram **um preço que fica no mundo**:
  um núcleo Lendário, um décimo da vida do povo, ou a Mana máxima à metade por uma lua. Ninguém vivo os sabe nem os ensina; os cinco escritos estão nos tesouros do mundo.

**A luta sem magia é a de hoje, dado por dado** (o `provas.py 600` e as linhas sem magia do `estresse.py 1500` saem iguais). A luta com magia muda onde o desenho manda (36.3, 36.4).

36.2 **A entrada.**
A magia de grau 5 entra num save **só pelo evento de entrada**: `python3 magia5.py entrada` (o Mestre, uma vez; a segunda recusa: "já rodou neste save"). Num evento só (`entrada`):
1. o marco `mundo.oculto['entrada/magia5']` (o dia);
2. os **cinco escritos de grau 5** nascem nas salas do mundo, sem dono, **pela semente** (a mesma semente, o mesmo plano; `estado.sorte_fixa`).

**Os lugares**, na ordem do desenho (8): o **covil da calamidade** (a sala do dragão que não é jovem nem filhote), o **fundo da masmorra mais funda** (os níveis, depois a categoria),
o **tesouro do dragão jovem**, os **túmulos da crônica** (as criptas) e, se ainda faltar lugar, **os outros fundos** (da mais funda para a mais rasa). Um escrito por masmorra;
a semente escolhe qual escrito vai a qual lugar. O fundo de uma masmorra é a sala do dragão; senão, a do chefe mais fundo; senão, a sala mais funda e mais forte.
(LEITURA) "Os túmulos da crônica" são as masmorras de molde `cripta`; "o tesouro" é a sala, e o escrito fica solto nela (como o tesouro que já jaz): quem limpa a sala o acha.
(LEITURA) O escrito de grau 5 é **Único** (a categoria do escrito é o grau menos 1: `itens.cat_escrito`), um feitiço por escrito, com o nome de `ESCRITOS5`.

A saída inteira vai a `mundo/saidas/entrada_magia5.txt` (SÓ O MESTRE): cada escrito, a sala, a masmorra e o porquê. **Nenhuma pessoa viva ganha um grau 5.**
O jogador sabe que a magia de grau 5 existe e que ninguém vivo a ensina; onde estão os escritos, descobre por boato, pelo `ler` ou achando. A MESA não muda.
Para olhar: `python3 magia5.py ver` (SÓ O MESTRE: os escritos e onde estão, ou onde a semente os poria antes da entrada; quem sabe um grau 5).
**No mesmo commit da fase**, o gravador já aceita o grau 5 e o campo `mana_funda`: o save de hoje carrega sem erro antes da entrada (o `estado.py valida` diz "inteiro").

36.3 **A régua dos 24.**
36.3.1 *As subidas (`tabelas_magia.py`).*
| Feitiço | O que muda |
| --- | --- |
| escudo | o guardado dá **+6** na Defesa (era +4) |
| bênção | **em área**: todos os aliados de pé a até 4 casas (o alcance dela) |
| medo | o teste de coragem **26 → 25** (`MEDO`) |
| lança de fogo | **2d8 → 2d10** (a pergunta 3a) |
| guarda | dura **até o fim da luta**; quem ela guarda soma a **Guarda Mágica da categoria do foco** de quem lança (vale a maior: a da peça ou a do feitiço) |
| nó | o nó que **pega pela primeira vez** seca **metade da Mana** que o alvo tem (`NO_SECA`); cada feitiço do enodado custa **2 a mais** (`NO_CUSTO`, era 1) |
| raio | **o raio que tira PV tira o turno inteiro** (a família cabeça, com os freios dela: 36.8) e deixa o alvo **exposto** até o fim da rodada seguinte (`RAIO`); o dado fica 2d10 |
| chamar | o bicho vem com **um terço do PV** (vem de longe, ferido da caça) |
| seiva | **em área**: o alvo e os aliados a até 2 casas dele |
| sangria | a **6 casas** (era 4), como os outros do pacto |

36.3.2 *O robô (`magia.escolhe`, `magia._alvo_robo`, `magia.ORDEM_ROBO`).*
- **R1** o prender e as raízes **nunca em quem lança** (o preso lança igual).
- **R2** a seiva vem **antes do dano**.
- **R3** a névoa entra na ordem: a **lama** contra quem vem a pé, de 2 casas para lá, sem arma de tiro e sem feitiço, se o campo ainda não a tem.
- **R4** o escudo em si quando algum inimigo **o alcança no turno dele** (o que lança, o que atira, ou o que está a 4 casas).
- **R5 · R6** o chamar quando o lado **não tem mais gente** que o outro, **antes do dano**.
- A guarda sai com **um** aliado desguardado na casa; a bênção, quando **dois** ou mais ao alcance estão sem ela (`ROBO`).
O robô do jogador não existe: quem o jogador comanda lança o que ele manda.

36.4 **O grau 5 na luta.**
| Feitiço | Tradição | O que faz |
| --- | --- | --- |
| **A HORA PARADA** | arcano | os outros, de pé, **perdem o próximo turno** (a família cabeça: 36.8); os **inimigos** ficam **expostos** até o fim da rodada seguinte; quem lançou **age de novo** logo depois deste turno: um turno inteiro **com uma ação a mais** (3) |
| **A CHUVA DE BRASA** | arcano | **3d8** em todo **inimigo** de três casas seguidas (a do alvo e as duas do lado: o fogo escolhe), contra a Defesa sem escudo e sem arma, como a área; a ferida **queima** |
| **O CHAMADO DE VOLTA** | fé | quem caiu nesta luta do lado de quem lança, **mesmo morto nela**, volta de pé com o **PV inteiro e sem as feridas da luta** (uma vez na vida de cada um: `marca.voltou`); quem está de pé recobra **três quartos** do PV máximo (fora do teto do dia) |
| **O ERMO EM ARMAS** | verde | **três bichos** do ermo onde se luta, até **uma categoria abaixo** do foco, vêm lutar ao lado, **inteiros**; o ermo paga no mundo (36.6) |
| **A DÍVIDA PASSADA** | pacto | contra a **Firmeza**: pegou, o alvo perde **12% do PV máximo por ponto da dívida** de quem lança (no mínimo 4: 48%), fica com o **mau-olhado** (até o fim da luta), o calejo e **exposto** até o fim da rodada seguinte; não pegou, metade do dano. A dívida **passa ao alvo** (zera em quem lança) e vira nele **a Conta**, a maldição da dívida, da categoria do foco |

**As regras do quinto degrau** (`tabelas_magia.GRAU5`, `magia.pode5`):
- **Sai na hora**, com as **duas ações** do turno (`ACOES[5]`) e **10 de Mana** (`tabelas.FEITICOS`). Não é longo: não se perde pelo golpe.
- **Nunca forçado:** pede a mão de **Lendário** na tradição (`MAO[5]`). Abaixo dela, a ordem recusa antes do dado.
- **Um por luta**, por pessoa (`por_luta`). O segundo é recusado antes do dado.
- **O Domínio não o solta** (o preço não se dispensa); **a peça encantada não o leva** (o grau 5 não se grava: o `encanto.py gravar` recusa, e o gravador recusa um encanto de grau 5);
  **a poção de Mana** paga os 10 de Mana, nunca o preço.
- **O retrochoque:** **um 1 no primeiro dado** (1 em 20; o de hoje pede dois 1). O de sempre (ao chão, uma ação perdida, o foco gasta 1) e o feitiço pega quem lançou:
  a Chuva, nele e nos vizinhos; a Hora, só ele perde o turno; a Dívida, a dívida dele **dobra**. **O preço já foi.**
- **A ordem de quem o jogador comanda:** `Nome: lancar FEITICO [em ALVO] preco=nucleo|anos|mana`. A mesa já a escreve com o preço (a primeira moeda que não mata: 40.8). Sem o `preco=`, a luta não anda: a ordem diz as moedas que a pessoa pode pagar
  agora (e se os anos passam do máximo do povo: "morre no fim da luta"). O `preco=` num feitiço que não é de grau 5 é recusado.
- **O robô** (`magia._robo5`) lança o grau 5 antes de tudo, quando cabe (as duas ações, os 10 de Mana, uma moeda): a Hora, a Chuva e a Dívida no inimigo mais perto ao alcance;
  o Chamado quando alguém do lado caiu, ou quando os de pé já perderam mais que 40% do PV do lado inteiro (`ROBO['volta']`); o Ermo, numa luta no ermo. Paga com a primeira
  moeda que tem, na ordem: o núcleo, **os anos que não o matam**, a Mana funda; **o robô nunca paga com a vida** (se só tem os anos que matam, não lança).
(LEITURA) "Os outros perdem o próximo turno": os aliados também (a hora para para todos); só os inimigos ficam expostos.
(LEITURA) A luta do banco (sem mundo) não tem moedas: o preço conta como pago (`moeda: banco`), e nada volta ao estado.

36.5 **O preço (a pergunta 1a).**
O preço é pago **ao lançar, fora da Mana da luta**, numa de três moedas, à escolha de quem lança. A luta só anota (`g5_pagos`); **o mundo cobra quando a luta volta ao estado**
(`ato.luta_fecha` → `magia_mundo.volta5`, no mesmo evento "luta"):

| A moeda | O que pode pagar (o `estado.lutador` a põe na ficha: `g5_moedas`) | O que a luta deixa no mundo |
| --- | --- | --- |
| **O NÚCLEO** | um núcleo da pessoa, **Lendário ou maior** (`GRAU5['nucleo']`), que não está numa obra aberta (o menor que paga) | o núcleo **some** (`['item', id, 'some']`) |
| **OS ANOS** | quem tem a idade escrita: **um décimo do máximo da vida do povo** (humano 9, anão 30, elfo 80, meio-orc 7, pequenino 13, gnomo 40) | a idade **soma** os anos; quem passa do máximo do povo **morre no fim da luta** (a idade fica no máximo) |
| **A MANA FUNDA** | quem não está pagando uma Mana funda | `mana_funda` = o dia + 28: a **Mana máxima à metade** até lá (a de agora cabe na nova); o segundo grau 5 no prazo não paga com ela |

- A idade só se grava em evento "gera" ou "mestre" (o 4b); **a exceção** é a dos anos do grau 5, no evento "luta", de quem sabe um feitiço de grau 5, no valor exato (`estado._anos_do_grau5`).
- **Sem moeda nenhuma**, o grau 5 não sai (`pode5`: "não há com que pagar o preço").
- **A virada** tira a Mana funda vencida (a máxima volta inteira).
(LEITURA) Quem morre pelos anos morre como quem morre na luta: o mesmo evento, PV 0, o estado "morto".

36.6 **A marca no mundo.**
No mesmo evento da luta, de quem pagou o preço (`magia_mundo.volta5`):
- **O lugar onde se lançou** (`estado.onde`: a sala, o ermo da saída, a vila) **fica maldito por uma estação** (91 dias), da categoria do foco: o molde "o rastro da Hora Parada"
  (tipo azar, quebra ficando longe), com `ate` e `grau5`. **A virada o tira** quando a estação passa. (LEITURA) Se o lugar já é maldito, o grau 5 não o sobrescreve.
- **A notícia corre** a todo povoado (`janela`), de peso 3: "Fulano lançou a Hora Parada na sala do senhor: o lugar ficou maldito". O rei e as guildas ficam sabendo quem foi.
  (A Jura do Nome Calado a segura, como a toda notícia de feito dele.)
- **A marca** `marca.grau5` = {dia, feitiço, moeda}.
- **O Ermo em Armas:** o ermo onde se lutou perde **a fartura de uma estação** (um quarto do teto de cada espécie, `GRAU5['fartura']`), e os bichos chamados que morreram saem da contagem.
- **O Chamado de Volta:** quem voltou fica com `marca.voltou` (o dia): não volta de novo, em luta nenhuma.

36.7 **Quem chega ao grau 5.**
- **A porta:** a mão de **Lendário** na tradição e **um feito de tradição** (o feito que vira notícia, com a tradição, diante de alguém com nome). O feito, **o Mestre o registra**:
  `marca.feito5_TRADICAO` (evento "mestre"). Sem os dois, o `estudar` recusa e diz o que falta. (LEITURA: o motor não reconhece o feito sozinho.)
- **As fontes:** só **o escrito achado** (`escrito=ITEM`, que a pessoa leva) ou **o túmulo de um mestre morto** que o sabia (`tumulo=PESSOA`, estudando no lugar onde ele jaz).
  **Ninguém vivo ensina:** com quem vive (`com=`), no santuário e no ermo do laço, o grau 5 é recusado.
- **O estudo:** **486 blocos** (a escada × 3: `ESTUDO` 3 · 6 · 18 · 54 · 162 · 486), vezes o talento, encurtados pela Inteligência como os outros.
- **O pacto** soma **+4** de dívida ao lançar um grau 5 (`DIVIDA_GRAU[5]`); a Dívida Passada a passa adiante.
- **Ninguém vivo sabe** um grau 5 no começo (a entrada não dá a ninguém).
(LEITURA) O rival que acha um escrito ainda não estuda sozinho (o desenho, 4.3: "o rival que acha um pode aprender"): fica para o ano dos rivais (36.11).

36.8 **O calejo e o sangue.**
- **A Hora Parada e o raio são da família CABEÇA** (`magia.tira_turno`): quem perde o turno fica aberto e ganha o **calejo de cabeça** (+4); **ninguém perde mais de 1 turno em cada 3**;
  **a cabeça firme** de dois turnos vale; **o chefe e o bicho grande não perdem o turno: ficam só expostos**. O turno da Hora e o do raio são o mesmo freio.
- **A Dívida Passada** vai contra a Firmeza e dá o calejo de hoje (+4), como o mau-olhado: sem família.
- **A Chuva, o Chamado e o Ermo** não são controle: sem calejo.
- **O nó** seca a Mana uma vez por pega; o calejo de mana segura o segundo.
- **O sangue (a pergunta 2a):** o "um grau acima" do Modo Rubro e da Jura do Sangue no Feitiço **para no grau 4, para sempre**. Num feitiço de grau 5, **o sangue paga só os 10 de Mana**
  (a Jura: a ferida leve no braço; o Rubro: a vida a 80%), **nunca o preço**, e **o efeito não sobe** (não há grau 6). Os textos do `tabelas_dons.py` e do `tabelas_classes.py` dizem isso.

36.9 **O que não muda.**
- **A Lei do Valor:** o núcleo que paga o grau 5 é um item do mundo, gasto como bem; a forja não o vê.
- **"O item decide":** o lançador Raro com o grau 5 contra o igual de foco, couro e amuleto **Épicos**, sem ele: o Épico vence 60% ou mais (MU7).
- **A luta de quem não usa magia:** o `luta.py` só chama a magia numa luta com magia; o turno a mais da Hora é o único toque no `luta._turno`, e só acende com ela.
- **O estresse:** o acaso do `estresse.py` sorteia os feitiços do grau 1 ao 4 (o grau 5 não entra no sorteio), e as linhas sem magia saem iguais. As duas linhas da magia mudam
  com a régua nova (as lutas de magia do estresse são as mesmas, e os feitiços nelas valem outra coisa).

36.10 **Os comandos.**
- `python3 magia5.py entrada` (o Mestre, uma vez) · `python3 magia5.py ver` (SÓ O MESTRE).
- `python3 magia_mundo.py estudar FEITICO escrito=ITEM|tumulo=MORTO [blocos=N]` (o grau 5).
- Na luta: `Nome: lancar FEITICO [em ALVO] preco=nucleo|anos|mana`.
- `python3 magia_mundo.py ver [ID]` mostra a Mana funda ("a máxima à metade até o Dia N").

36.11 **O banco.**
- `python3 provas.py [N] magia5` (N lutas por linha, 4.000 no mínimo): **MU6** a régua dos 24 · **MU7** o grau 5 (de 20 a 40 cada, no cenário do desenho) e o item que decide ·
  **MU9** o calejo da cabeça · **MU10** os freios na luta (o forçado, o segundo, o encanto, o Domínio, a moeda, o retrochoque de 4 a 6%) · **MU11** o robô · **MU12** o sangue no grau 5.
- `python3 provas_magia5.py` (dentro do `provas_mundo.py`): **MU8** o preço no mundo (1.000 lances por moeda) · **MU10** os freios no mundo (a porta do estudo) · **MU13** a entrada
  (seis mundos gerados e a cópia do `mundo/`: a MESA não cresce mais de 0,6 KB).
- `python3 provas.py 600 magia`: as de hoje (M1 a M21, P1 a P9, E1 a E3, as fases, a ordem, a luta que volta ao estado), com **a M2 aberta para 30–55% · 12–30% · 4–20%** (a pergunta 3a).
- Fica para depois (LEITURA): o rival que estuda um escrito de grau 5 no ano (a B1 com os escritos no mundo).

36.12 **As leituras da construção, juntas.**
1. **Os botões do desenho (6.2), postos pelo banco:** a Hora Parada com **uma ação a mais** no turno a mais (só os expostos de uma rodada a mais não chegavam: +16,5);
   o Chamado de Volta com **três quartos** do PV aos de pé, e o robô o solta quando os de pé perderam **40%** do PV do lado (era 60% no protótipo); a Dívida Passada com
   **o mau-olhado e o exposto**; o raio com **o turno e o exposto**.
2. O escudo (+6) mede **+4,2** no cenário dele: fica na folga do grau 1 (5 − 1); o desenho mediu +6,1 com o kit de antes. O Chamado de Volta fica em **+19,0**, na folga do grau 5 (20 − 1).
3. O retrochoque do grau 5 (um 1 no primeiro dado) também vale para o robô; o protótipo não o tinha.
4. A Dívida Passada passa a dívida ao alvo de verdade (ela soma na dívida dele, no mundo), e a Conta dele quebra quando ele a paga (`magia_mundo.py divida N pv`).
5. A Hora para os aliados também; só os inimigos ficam expostos.
6. O lugar maldito pelo grau 5 não sobrescreve um lugar que já é maldito.
7. O feito de tradição é uma marca que o Mestre põe (`marca.feito5_TRADICAO`).
8. O túmulo: o morto que sabia o feitiço, estudando no lugar onde ele está no registro.
9. Os escritos ficam soltos na sala do fundo (o covil: a câmara do tesouro do dragão); cada masmorra recebe um só.
10. O rival ainda não estuda o grau 5 sozinho.
11. O robô nunca paga o preço com a vida; os anos que matam, só por ordem do jogador.
12. **A B0** (nos bancos `provas.py`, `provas_dons.py` e `provas_habilidades.py`) sorteia também lançadores, e a régua nova muda a luta com magia: ela confere dado por dado só
    a luta **sem** magia (as com magia são contadas, não julgadas), como diz 36.9. O grau 5 fica fora do sorteio dela.
13. **As três metas de antes que a régua tirou da faixa voltam pelo número do efeito** (a decisão do Mestre: a faixa é a de hoje; a régua dos 24 e o grau 5 não se mexem):
    - **a Refletora** do escudo (forte, 10 a 20): o feitiço devolvido volta com **um quarto do dano** (`tabelas_efeitos.REFLETORA_DANO = 0.25`; era o dano inteiro).
      Media +26,8; agora **+17,4** (20.000 lutas; com 0,35, +18,4; com 0, +15,9).
    - **o Domínio** do foco (forte): o feitiço que ele solta ganha **+3 na Conjuração** (`tabelas_efeitos.DOMINIO_CONJ = 3`; era 0), contra o escudo que os dois magos erguem no duelo (R4).
      Media +7,1; agora **+13,3** (com +2, +11,7; com +4, +17,2).
    - **a Corrente** (HB13): o grau 0 empilha **1** feitiço seguido, não 2 (`tabelas_habilidades`, corrente, `pilha = (1, 3, 3, 4, 5, 6)`; era `(2, 3, 3, 4, 5, 6)`).
      O grau 0 media +8,6 (o teto é 5 + 1,5); agora **+5,1**. Os graus de cima ficam na escada de antes (+9,8 · +10,9 · +13,8 · +13,9 · +13,1, todos no teto).

## 37. O peso dos atributos e a build (a etapa dos ramos, turnos 41 a 43)

> O pedido: `projeto/etapa_ramos/PEDIDO.md`; o rascunho e o diagnóstico de Ferord: `projeto/etapa_ramos/RASCUNHO_BUILD.md`. Os números: `tabelas.py` (o peso), `tabelas_arvore.py` (a build). O motor: `arvore.py`. O banco: `provas_arvore.py` (AR1 a AR5) e o `provas.py` de sempre.

37.1 **O peso dos atributos** (o jogador, turno 41: "um mix de A e C", "em tudo"; turno 50: o dado é o d6; Dia 310: ligado fora da luta). Fora da luta e fora da obra, o atributo entra no teste de dois jeitos ao mesmo tempo:

- **o bônus**: 5 + (atributo − 50) ÷ 5, para baixo (`tabelas.bonus`);
- **os dados**: 1d6 a cada 10 acima de 40 (`tabelas.dados_atr`), e **meio dado, 1d3**, para quem está no 5 do meio (45 a 49, 55 a 59, 65 a 69...: `tabelas.meio_dado`). O meio dado é o que alisa a escada: sem ele, o ponto que leva de 49 a 50 valia 20 em cem de uma vez.

| Atributo | O que põe no teste | A média |
| --- | --- | --- |
| 40 | +3 | 3 |
| 45 | 1d3 + 4 | 6 |
| 50 | 1d6 + 5 | 8,5 |
| 55 | 1d6 + 1d3 + 6 | 11,5 |
| 60 | 2d6 + 7 | 14 |
| 65 | 2d6 + 1d3 + 8 | 17 |
| 70 | 3d6 + 9 | 19,5 |
| 75 | 3d6 + 1d3 + 10 | 22,5 |
| 80 | 4d6 + 11 | 25 |
| 90 | 5d6 + 13 | 30,5 |
| 100 | 6d6 + 15 | 36 |

**As dificuldades fixas subiram 3** (`tabelas.cd`), a média do 1d6 de quem tem 50: o mediano fica onde estava, quem tem 40 perde, e quem tem 70 ganha muito.

| O teste (o número de antes → o de hoje) | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- |
| fácil (20 → 23: o rastro, a coleta Comum, achar o Comum, escapar da armadilha Comum) | 74 → 57% | 77 → 79% | 80 → 92% | 83 → 99% | 86 → 100% |
| comum (24 → 27: o exame da classe, o fio, a frente) | 57 → 40% | 62 → 64% | 66 → 83% | 70 → 94% | 74 → 99% |
| difícil (28 → 31: o sono que derruba, a poção a mais) | 40 → 26% | 44 → 46% | 48 → 69% | 52 → 86% | 57 → 96% |
| duro (34 → 37) | 20 → 12% | 23 → 25% | 26 → 44% | 29 → 67% | 32 → 85% |
| quase impossível (40 → 43) | 9 → 5% | 10 → 11% | 12 → 23% | 13 → 43% | 15 → 65% |

**Quem não rola leva metade** (`tabelas.passivo`). O bicho de quem se foge, quem ouve o pedido, o vigia, o dragão: o atributo deles está no número contra, e não no dado. O número leva metade do que o peso novo lhes daria a mais: 40: 3 · 50: 6 · 60: 10 · 70: 13 · 75: 14 · 80: 16 · 90: 19 · 100: 23. Assim a mesma força não conta duas vezes.

**A luta não muda**: o golpe, o acerto, a Defesa, o fôlego, a Mana, a Firmeza, a coragem e a iniciativa seguem no atributo ÷ 10 (`PESO_NA_LUTA` e `D4_NA_LUTA` desligados).

**A obra** (a forja e o couro) tem conta própria (`tabelas_oficio.bonus_parte`, 7.3): o mesmo 5 + (atributo − 50) ÷ 5, sem dado do atributo, com a chave ligada ou desligada. **O teste de passar da bancada** (o encanto, a alquimia, a gravação, a runa, o ajuste) fica no ÷ 10 (`tabelas_oficio.bonus_teste`), sem dado do atributo: a conta da mesa e o dado são a mesma, com a chave ligada ou desligada (o banco, Q5). `PESO_NA_OBRA`, `bonus_obra` e `dados_obra` saíram.

**Os seis novos** (32.3) somam por cima o dobro de antes: (atributo − 50) ÷ 5, de −4 a +10.

**O rito e a praga** contam meio atributo (a Conjuração é metade do bônus), e por isso rolam **metade dos dados** (`tabelas.dados_meia`: 50, 1d3 · 60, 1d6 · 80, 2d6). O rito de quebrar vai contra 33 + a força (era 28 sem dado).

**A mesa diz o dado.** A conta que se lê antes de rolar (a caça, a coleta, a fuga, a fala, a estrada) traz os dados e o bônus ("2d20 + 3d6 + 9 contra 32"), com as mesmas parcelas de quem rola (a manha: 18.2; o rastro: 9.3; a fuga do bicho: 9.8); a linha do teste traz o que caiu ("2d6+1d3 (4+2+3)"); a chance mostrada (a fala, a manha) é a exata, com os dados dentro.

**O número do Mestre** no teste solto (`teste.py ... contra=N`): **23** o fácil, **27** o comum, **31** o difícil, **37** o duro, **43** o quase impossível (a tabela de cima diz o que cada um pede).

### O que +10 num atributo muda, fora da luta

"Um dado e mais 2" é +1d6 e +2 no bônus: **5,5 em média no teste**. Num teste difícil (31), de 50 para 60 são mais 23 em cem; de 60 para 70, mais 17; de 70 para 80, mais 10.

| Atributo | Onde entra | O que +10 dá |
| --- | --- | --- |
| **Força** | a coleta de minério e de madeira; arrombar; o jeito duro de ameaça na fala | um dado e mais 2 |
| **Agilidade** | fugir do bicho e na estrada; andar escondido; a gazua e desarmar; escapar do fosso e da pedra | um dado e mais 2 (no bicho de quem se foge, e em quem embosca: +3 a +4 no número contra) |
| **Vigor** | aguentar a poção a mais; o gás da masmorra; o exame de classe que o pede | um dado e mais 2 |
| **Percepção** | o rastro e o sangue; a coleta da erva; achar, escutar, notar a emboscada; investigar a frente e o fio | um dado e mais 2 (no vigia e no dragão: +3 a +4 no número contra) |
| **Vontade** | a fala; não cair de sono; o rito de quebrar a maldição | um dado e mais 2 (no rito, metade: +1 e meio dado); em quem ouve o pedido, +1 a +2 no número contra; em quem recebe a praga, +1 a +2 |
| **Afinidade** | a praga e a Conjuração do pacto fora da luta; o exame que a pede; a obra (a conta dela, 7.3) | na praga, +1 e meio dado |
| **Inteligência** | investigar, a Conjuração do arcano fora da luta | +2 por cima; **na leva da alquimia, +1** (a régua da bancada); o resto do 32.3 (a receita, o estudo) não muda |
| **Sabedoria** | a Conjuração da fé e do verde fora da luta, o dado da cura, tratar a ferida | +2 por cima (na ferida, um dia de repouso a menos); a estrada não muda |
| **Carisma** | a corte e o exame que o pede; o jeito manso da fala | na corte e no exame, um dado e mais 2; na fala, +2 por cima; vender não muda |
| **Astúcia** | a barganha; fugir na estrada | +2 por cima; comprar não muda |
| **Empatia** | aprender com um mestre; ler o querer | não muda (as portas do 32.3 são por cento) |
| **Sorte** | o achado; o dom raro | não muda |

Na obra da forja e do couro a régua é a da 7.3: dez pontos a mais num atributo valem +2 no total; na Sorte e na Vontade, +4.

37.2 **A build** (as respostas do turno 42: 1c · 2a · 3b · 4a). **Uma árvore por caminho** (os 17), cada uma com **três ramos** de quatro degraus (I a IV), a **forquilha** no degrau II de cada ramo (dois nós, um só), o **selo** no topo (pede o IV em dois ramos) e os **cruzamentos** entre duas árvores (pedem o II nas duas; 20 hoje).
- **Os pontos (1c):** cada nível dá **pontos livres pela faixa** (turno 49, as FAIXAS de `tabelas_arvore.FAIXAS`: os níveis baixos dão menos, os altos mais) até o 150: 1 ponto livre a cada 2 níveis e 1 vaga a cada 25; do 151 ao 300: 1 ponto por nível e 1 vaga a cada 15; do 301 ao 500: 2 pontos por nível e 1 vaga a cada 10. No 5: 2 pontos e 4 vagas · no 100: 50 e 8 · no 150: 75 e 10 · no 300: 225 e 20 · no 500: 625 e 40; cada ponto de maestria num caminho dá **1 ponto só para a árvore dele**. O nó gasta primeiro os da árvore, depois os livres; o cruzamento gasta os livres. Os nós de nascença (27.1) não gastam ponto.
- **O custo e a porta:** I 1 ponto (mão Leigo), II 2 (Iniciante), III 3 (Treinado), IV 4 (Mestre), o selo 5, o cruzamento 3. O degrau pede o de baixo no mesmo ramo.
- **O nó** dá uma **habilidade do catálogo** (29; só as que o motor já usa) nascida no grau do degrau (I Aprendiz, II Adepto, III Perito, IV Mestre sem o feito; a Roda, o apelão, nasce Iniciante), que depois sobe pelo uso como toda habilidade (origem `arvore`, teto Grão-Mestre; a de quem tem o talento negado no caminho nasce até o Adepto; a que a pessoa já tinha sobe um grau: 29.12); ou **soma num número** (o gancho): na luta, o acerto, a Defesa, o dano, o PV máximo, o fôlego, a iniciativa, a coragem, a Firmeza, a Mana, a Conjuração; fora dela, a soma da obra e o prumo do ofício da árvore, a coleta, o rastro, a manha, a fala, o preço de venda, o desconto da compra, os dias do tratar. Nas árvores de arma, o gancho da mão (o acerto, o dano, a Defesa, o fôlego, a iniciativa, a coragem, a Firmeza) vale só com a arma da família da árvore; o do corpo (o PV, a Mana, a Conjuração), com qualquer uma. Cada gancho tem teto (`tabelas_arvore.TETO`). Nas quatro árvores de arma, cada ramo tem mais dois nós, as **Artes** (29.11): a pequena no II e a grande no IV, sem forquilha.
- **Nenhum nó morto:** o que o teto engole vira outra coisa, escrita no nó: o prumo que passa de 5 vira cheio.
- **As vagas (3b):** **4, mais as da faixa** (acima); a habilidade que o nó dá ocupa vaga; o nó de número, não; a da classe, não. A regra vale para todos (quem já tinha mais segue com o que tem). (com a variedade: as passivas de regra e os combinados têm vaga própria, e as ativas de fora se escolhem em "o que levo", cap. 50)
- **Refazer (4a): nunca.** A forquilha é para a vida; o nó não se tira.
- **A gente do mundo:** a build dela vem depois, pela semente e pela vida (a próxima parte da etapa); até lá, só o personagem tem árvore.

37.3 **O banco** (`provas_arvore.py`, metas escritas antes): AR1 cada ramo de arma cheio, de +3 a +30 pontos (medido, com 4.000 lutas: de +4,4, o Passo do tiro, a +27,9, a Mira do tiro); AR2 a árvore cheia, até +40 (com 6.000 lutas ou mais: o Fio +37,5, o Peso +37,5, o Tiro +38,1, a Haste +36,7); AR3 o item decide: a arma uma acima, sem árvore, vence a árvore cheia em 55% ou mais (de 55,4% a 70,6%, com 8.000 lutas; o selo do Peso desceu de +6% de dano e +4% de PV para +3% e +2%, que com ele ela ficava em 54,8%); AR4 as regras da compra; AR5 o gravador num mundo de prova. AR6 as Artes na árvore (as regras da compra); AR7 o ramo cheio com as duas Artes dele, até +40 (a AR1 e a AR2 medem sem elas). O nó que não serve com a arma de hoje diz isso antes da compra e pede `mesmo`; o que dá uma habilidade que a pessoa já tem sobe um grau dela, até um grau acima do que ele dá; daí em diante, soma as marcas do nó (CT17).

37.4 **Os comandos.** `arvore.py ver [CAMINHO]` · `arvore.py pontos` · `arvore.py poe CHAVE [mesmo]` (evento "arvore": o nó e a habilidade que ele dá; a que a pessoa já tem sobe um grau; o `mesmo` compra o nó que não serve com a arma de hoje) · `arvore.py cruzamentos`. A MESA mostra, em "Você", a linha "BUILD: N pontos livres; da mão: ...; vagas X de Y; nós: ...". O verbo: `['pessoa', id, 'arvore', 'poe', CHAVE]` (eventos arvore, mestre, gera, entrada).

## 38. A matéria Rara e a gente a soldo (a etapa do Dia 310)

> O desenho: `projeto/etapa_310/DESENHO.md`, seção 5 (a resposta 3c do jogador: a matéria Rara à venda, pouca e cara, e o coletor contratado). Os números: `tabelas_mercado.py` (o fim do arquivo: `FEIRA_RARA_*`, `CONTRATO_*`, `COLETORES`, `COLETOR_MAO`); nenhum número mora fora dali. O motor: `mercado.py` (`efeitos_rara`, `funda_rara`, a linha da feira na MESA), `contrato.py`, `caca.py` (`tira=`, `contrata`), `masmorra.py` (uma linha no `descer`), `gera.py` (a feira e os coletores de nascença). O banco: `provas_mercado.py` (A FEIRA RARA, A FEIRA RARA NÃO É MINA) e `provas_caca.py` (as cinco provas do contrato; só elas: `python3 provas_caca.py contrato 300`).

Dois personagens do jogador morreram no ermo atrás de matéria, sozinhos. Desde o Dia 310 a matéria Rara tem três caminhos, e cada um cobra uma coisa diferente:

| O caminho | O que cobra | O que dá |
| --- | --- | --- |
| **a feira rara** (38.1) | prata: ~200 por unidade de metal | na hora, sem risco; poucas unidades, e a seguinte mais cara |
| **a gente a soldo** (38.2 a 38.4) | 36 de prata por dia por cabeça, um dia de estrada, e um risco que se reparte | perto de 1 unidade por ida, enquanto o veio durar |
| **a própria mão** (9.12, 9.14) | 160 blocos de coleta até o Treinado | tudo o que o veio der, sem pagar a ninguém |

38.1 **A FEIRA RARA** (`mercado.py rara`; no mundo gerado e no save depois da entrada, já aberta). Só a **capital** e as **cidades** têm matéria Rara à venda: metal, couro, osso, madeira e erva.
As caravanas trazem **55% do que o povo de lá gasta** dela; por isso o estoque se assenta em perto de 30% do alvo e o preço em perto de 1,8 vez a base:

| Lugar | metal Raro que há | a unidade, comprando | três (uma espada) |
| --- | --- | --- | --- |
| capital (4.000 de povo) | 8 a 12 | ~220 | ~710 |
| cidade (1.500 de povo) | 3 a 5 | ~210 a 260 | ~810 a 840 |

- **Cada unidade comprada encarece a seguinte** (8.2). Quem leva 8 da capital paga mais de 350 pela nona, e a feira demora perto de dois meses para voltar a 6.
- **Não é mina.** Três de metal custam mais do que a loja paga pela espada Rara (432 ao Leigo em comércio, 648 ao Lendário). A peça que paga a matéria (o talismã, a varinha, o cajado) paga uma vez: o balcão da loja come o ganho (8.8).
- Na MESA, a feira é **uma linha só**, com o que há, o preço e o que a loja paga. Os comandos são os de sempre: `mercado.py comprar metal:2 3`.
- Não se abre duas vezes, nem em vila, nem em lugar sem mercado. A prata não mexe.

38.2 **QUEM SE CONTRATA.** Quem mora no lugar onde o personagem está e tem mão de Iniciante ou mais em **coleta**, em **caça** ou em **arma**. A MESA diz, numa linha, os três primeiros (`contrato.py ver` diz todos): o nome, o nível, **o que sabe** (e até que categoria tira) e **quanto pede por dia**.
De quem tira a Rara, diz também a **chance dele por bloco**, com o corpo em dia, no ermo mais perto que a tem (a mesma conta do dado: atributo mediano dá uns 10%, bom dá uns 30%). Se ninguém ali tira a Rara, ela diz quem é o coletor Treinado mais perto que a tira em 15% dos blocos ou mais (`COLETOR_SERVE`; não havendo, o mais perto), a chance dele, e a quantos dias de estrada. No `oficio.py pede` de uma obra Rara, a matéria diz de onde vem: a feira rara mais perto e o coletor mais em conta, com a estrada, a diária e a chance. Não vai a soldo: quem manda (o senhor, o capitão, o nobre, o mestre de guilda), a criança, o ancião, o aventureiro do ranking, quem está ferido, quem já tem contrato com outro.
O mundo tem **quatro coletores de mão Treinada** ao nascer: dois mineiros, um lenhador e um ervateiro, dos que moram mais perto do ermo que dá a Rara do ofício deles. São gente: morrem, e aí faltam.

38.3 **O CONTRATO** (`caca.py contrata ID dias=N`; o mesmo que `contrato.py contrata`).
- **A diária** é o salário oficial do grau da mão dele (Iniciante: aprendiz, 3 por bloco; Treinado: oficial, 6; Mestre: 10; ou o do grau de ofício, se for maior), vezes a jornada de 2 blocos, vezes **o risco do ermo vizinho** de onde ele mora (a borda 2, o interior 3, o coração 4).
  O coletor Treinado de Castro Branco pede 36 por dia; a caçadora Treinada, também.
- **Paga-se adiantado**, por 1 a 7 dias. A prata sai de quem paga e entra na mão de quem vai: a do mundo fecha. Contratar de novo quem já está a soldo soma os dias.
- **A opinião decide se ele vai, e por quanto:**

| A opinião dele sobre você | A diária |
| --- | --- |
| −6 ou menos | não vai por prata nenhuma, enquanto a opinião for essa (o presente, o favor e o tempo a mudam) |
| −5 a −1 | o dobro |
| 0 a 3 | a cheia |
| 4 a 6 | quatro quintos |
| 7 ou mais | vai de graça |

- **A fala baixa o preço** (capítulo 30, os dois passos): `caca.py contrata ID dias=N jeito=manso|firme|duro conta` mostra a chance e os preços; sem o `conta`, rola. Passou bem: a diária desce um degrau da tabela. Passou por pouco: meio degrau. Não passou: nada se assina, e ele segue indo pelo preço de antes.
  Ofendeu-se: não há conversa até amanhã. Não há recusa eterna.
- **O contrato acaba na hora marcada,** ou com a morte de quem pagou. A saída que não cabe no tempo que falta é recusada antes de sair. Quem ficou longe de casa quando o prazo acabou volta pela estrada, nos dias que o caminho pede.
- **Quem morre a seu serviço fica onde caiu,** e a família dele lembra quem o levou (−3).
- SÓ O MESTRE: `contrato.py favor ID dias=N "por quê"`: a cena decidiu que ele vai sem soldo.

38.4 **ESTRANHO NÃO VAI DE GRAÇA.** No mundo novo, quem o personagem leva ao ermo (`caca.py ... com=`) ou à masmorra (`masmorra.py descer com=`) está **a soldo**, ou é dos seus: a família, o cônjuge, o companheiro, o da mesma guilda, quem faria tudo por ele (opinião 7 ou mais).
O comando recusa antes de sair, e diz o preço. **Na estrada (`viagem.py`) nada muda:** a caravana e a escolta de missão seguem como eram. Na vila de teste, que não tem opinião nem laço, a regra não vale.
- O contratado **luta junto**, passa os mesmos blocos e tem parte no despojo do que ajudou a matar (9.10). A diária compra o risco dele, não a parte dele.

38.5 **QUEM TIRA PODE SER OUTRO** (`caca.py coletar BEM ERMO blocos=4 tira=ID com=ID`). O `tira=` é o coletor: **a trava da mão, o atributo, o dado, o achado da sorte e o treino são dele; a carga é de quem comanda.** Vai junto sem precisar do `com=`; no `com=` vai a escolta.
Serve também para os seus (o irmão que tem mão tira por você, sem soldo). Se o coletor morre lá fora, quem comanda segue tirando, se tem mão; se não tem, volta-se.

38.6 **O risco, medido.** Na cópia do save, o recém-nascido que sai de Castro Branco para as Grutas do Vento por um dia inteiro (1 bloco de ida, 4 de coleta, 1 de volta), em 200 idas (100 só com a Inês), medidas duas vezes:

| Quem vai com ele | Morre | Volta com metal Raro | Por ida |
| --- | --- | --- | --- |
| Inês (tira) e Noémia (escolta), 72 de prata | em 2,0 a 3,5% | em 57 a 63,5% | 0,83 a 0,86 |
| só Inês, 36 de prata | em 6 a 9% | em 60 a 64% | sem medida |

O bicho aparece em perto de uma ida em nove. Nem o acaso do ermo nem o preço precisaram ceder. **Não é mina:** o veio das Grutas tem 6 de metal Raro e volta 0,4% por dia. O robô que contrata sempre que a conta paga, sem nenhum bicho no caminho e sem errar a forja,
ganha em média, nas mesmas duas medidas, de 13,7 a 14,9 de prata por dia nos 30 primeiros dias só com o coletor, e de 3,4 a 3,9 por dia em 120 (a meta: até 24 e até 6; o jornal do oficial são 12); com a escolta, de 0,1 a 4,6 por dia nos 30 primeiros, e de −0,1 a 1,0 em 120. O contrato é para quem precisa da matéria, não para quem quer vendê-la: cada metal Raro sai por perto de 85 de prata a dois, contra mais de 200 na feira.

38.8 **O COLETOR DA OFICINA E A FERRAMENTA DE COLETA** (o jogador, Dia 402: "2a", vale; no motor desde o Dia 412: `contrato.py`, `caca.ferramenta_coleta`; as provas: `provas_coletor.py`).
- **O coletor** (`contrato.py coletor ID MATÉRIA [ermo=ERMO] [conta]`, `contrato.py pega`): pede a oficina própria e os dois nela. São 7 diárias de sempre (38.3), adiantadas. Todo dia que vira, ele vai sozinho ao ermo vizinho, com um dado por bloco, pela conta de sempre; o que tira sai do ermo e fica na oficina. Os blocos são os que cabem no dia: 4 no ermo a 1 bloco, 2 no que fica a 2.
- **O risco** é o acaso do ermo a cada bloco (9.5). O bicho acaba o dia dele: ele foge pela regra da fuga (o bicho vem ou não atrás; a Agilidade no dado). Alcançado, luta pela conta do motor, e quem perde morre ou volta ferido como quem anda sozinho no mundo (`tabelas_regiao.RIVAL`). Ferido, não sai até sarar, e a semana corre. Morto, a família lembra (−3). Medido: Inês nas Grutas com o veio cheio (6), 180 semanas: 4,8 de metal Raro por semana e 7 mortes (perto de 4%).
- **A ferramenta** (`oficio.py forjar ferramenta picareta|serrote|foice CAT`): 2 de metal e 1 de madeira, a obra do martelo de forja. Soma no teste de coleta de quem a leva, só na matéria dela (metal, madeira, erva): Comum +1, Incomum +3, Rara +5, Épica +7, Única +9, Lendária +11, Mítica +13 (as quatro de cima: o jogador, Dia 424, "2a"); vale a melhor inteira. Não entra na conta da forja.

38.9 **A OFICINA PRÓPRIA** (o jogador, Dia 398: "vale"; no motor desde o Dia 412: `oficina_propria.py ergue [N]`). Num povoado: 300 de prata ao lugar, no começo, e 18 blocos pesados, que param quando o corpo pede e seguem depois de onde pararam. Uma por vez. Custa 5 de prata por semana, que saem sozinhas da bolsa quando o dia vira; sem prata a conta espera, e 28 dias depois de vencida a oficina se perde.

38.10 **OS EFEITOS DA FERRAMENTA DE COLETA** (o jogador, Dia 417: "3a, porém falta efeitos para rara, única, lendária e mítica"; e no Dia 424: "os efeitos têm que ser mais apelões [...] a pessoa que tiver uma lendária [...] tem que ter a força de um exército, uma mítica então"; no motor: `tabelas_oficio.COLETA_EFEITOS`, `coleta_fx.py`; as provas: `provas_coleta_fx.py`). A picareta, o serrote e a foice só sorteiam estes, e nenhuma outra ferramenta os leva. Entra o efeito da categoria dela ou de baixo, com a mesma chance; quantos saem, a faixa e os dados dizem (7.3, até o teto de sempre).

| Categoria | Efeito | O que faz |
| --- | --- | --- |
| Comum | Cabo Leve | o bloco de coleta não cansa (só quem leva a ferramenta) |
| Comum | Passo Manso | na coleta, a chance de aparecer bicho cai pela metade |
| Incomum | Olho do Veio | o veio meio vazio não atrapalha nada |
| Incomum | Mão que Aprende | cada bloco de coleta conta 2 para a mão |
| Rara | Insistência | cada bloco que falha dá +5 no seguinte do mesmo dia, e soma até passar |
| Rara | Pé na Trilha | +8 para fugir do bicho que aparece na coleta |
| Épica | Segunda Batida | todo teste de coleta que falha se refaz uma vez |
| Épica | Veio Farto | todo bloco que passa rende o dobro (até o que o ermo tem) |
| Única | Braço de Pedra | o cansaço, a fome e o sono não tiram nada do teste de coleta, e ele leva +5 |
| Única | Veio Irmão | todo bloco que passa traz também 3 da mesma matéria, da categoria de baixo, sem gastar o ermo |
| Lendária | Terra Calma | na coleta nunca aparece bicho, e o bloco que passa rende 5 vezes, sem gastar o veio |
| Lendária | Veio Vivo | o bloco que passa rende 10 vezes, sem gastar o veio |
| Mítica | Golpe Certo | todo bloco de coleta passa, e rende 30 vezes, sem gastar o veio |
| Mítica | Sangue da Terra | o bloco que passa rende 30 vezes, sem gastar o veio, e sai tudo da categoria de cima (até a Rara) |

- Vale a ferramenta em uso de quem tira (a melhor inteira daquela matéria), também na mão do coletor da oficina; nele o Cabo Leve não muda nada, porque o contrato não conta o cansaço dele.
- "Rende 10 vezes" é dez vezes o que o bloco daria (1 de metal, 2 de madeira, 1 de erva). Dois que multiplicam somam as vezes a mais (o dobro com o de 10 dá 11). O que a sorte e a classe dão é por fora, e não se multiplica.
- "Sem gastar o veio": o ermo não perde nada, e o que resta nele não limita; basta haver 1. Esgotado, não rende.
- Os da Lendária e da Mítica são apelões de regra: um só por peça (7.14). Ninguém forja a Mítica (a forja vai até a Lendária): os dela só saem na Mítica achada, ou, um deles, na Lendária que nasce com o degrau emprestado. (com a variedade: a Mítica se forja, pela saga, cap. 50)
- Nenhum tem número que cresce: o cheio se perde ao nascer. A chance que a mesa diz já conta todos, menos a Insistência, que é a mais.
- Medido (metal Raro num dia de 4 blocos, mão de Treinado, nas Grutas com o veio cheio): sem efeito 3,6 · Veio Farto 5,4 · Terra Calma 19 · Veio Vivo 38 · as Míticas 117 a 120.
- **Na luta, o exército já era assim** (medido no Dia 424, malha, espada e escudo da mesma categoria, nível 12, sozinho em campo aberto): o conjunto Lendário vence 300 soldados de nível 10 de Comum e 100 de nível 20 de Incomum; contra 60 veteranos de nível 50 de Raro cai, depois de derrubar 35. O Mítico vence esses 60 em 8 de cada 10. É o CONJUNTO que faz o exército: só a armadura Lendária ainda vence 50 soldados Comuns; só a arma Lendária, com armadura Rara, vence 20 em 4 de cada 10.

38.7 **A entrada no save.** A entrada da etapa no save é uma só: `python3 etapa310.py entrada` (o marco `mundo.oculto['entrada/310']`; a segunda vez, recusa). Ela chama a matéria (`contrato.efeitos_entrada_materia`) e depois a Maré, que tem o marco dela (`entrada/mare`). Só depois da entrada se roda o `python3 cria.py reabre` (as perguntas do personagem).
A parte da matéria, por eventos do Mestre, abre a feira rara na capital e nas cidades e põe a mão de Treinado em coleta em dois mineiros, um lenhador e um ervateiro que já vivem no mundo. No save do Dia 310:
Vale do Corvo, Várzea da Névoa e Ribeira da Névoa; Inês (Castro Branco), Olímpia (Ribeira do Lobo), Ferorada (Coval do Vento) e Baltasar (Ribeira da Névoa). Nenhuma prata, gente ou peça nasce; o que nasce é a matéria da feira.

### O que esta etapa não resolve (fica dito)
- **O coletor não sai sozinho por conta de quem paga:** quem quer a matéria vai junto. Mandar buscar e esperar em casa daria a Rara sem risco nenhum.
- **O contratado não foge nem cobra mais no meio do caminho:** a luta tem a moral dela (capítulo 3), e o preço é o combinado.
- **Na masmorra, o contrato cobre a ida, um dia lá embaixo e a volta.** A descida que passa disso não perde a escolta no meio: o prazo só se confere na saída, e o contrato acaba quando se volta.
- **Os coletores que morrem não se repõem:** a mão de Treinado no mundo sobe pelos 160 blocos, como a de todos.


## 39. O mundo mágico e a Maré (a etapa do Dia 310)

39.1 **Quem sabe magia.** De cada dez pessoas com nome, sete ou oito sabem um TRUQUE DA CASA (grau 0), e uma em cinco sabe magia que serve na luta (um feitiço de grau 1 ou mais, ou uma Arte). Fora dessa conta, cada uma das 24 Artes tem no mundo uma pessoa que a ensina (`mestres.py`), escolhida primeiro entre quem já sabe magia de luta: perto de uma em cada treze. A MESA mostra na lista de quem está aqui a classe e a magia que se veem: "Fábio, sacerdote (Benzedor; cura, bênção)". A classe Secreta não aparece.

39.2 **Os truques da casa.** São oito: os cinco daqui e, da segunda leva, o limpar, o achar e o vigiar (40.2). Custam 1 de Mana e nenhum bloco. Não pedem voto, laço, foco nem mão, não contam como treino e não entram na luta. Cada um pega uma vez por dia em quem recebe (o remendar, uma vez por dia de quem o faz). `magia_mundo.py lancar TRUQUE [alvo=ID] [quem=ID] [paga=N]`; pedido a outra pessoa, custa 1 de prata.

| truque | o que faz |
|---|---|
| acender | o fogo pega com a mão: por um dia (6 blocos), cada bloco dormido no chão tira 1 a mais de sono e de cansaço (o chão vale a cama, nunca mais que ela); na saída ao ermo, vale para todos os que estão nela |
| benzedura | a ferida leve ganha meio dia de repouso (a grave não: essa se trata) |
| conservar | a próxima refeição da própria carga, dentro de um dia, não gasta a comida |
| remendar | a peça Comum gasta (não a quebrada) ganha 2 de durabilidade |
| aquietar | o bicho de casa vem à mão e dá o leite ou o ovo: tira 1 de fome (só onde há gente) |

Qualquer um que saiba ensina: 3 blocos de estudo (vezes o talento), ao salário de quem ensina.

39.3 **Onde mora a magia.** Em toda vila, uma benzedeira com a fé ou o verde. Na aldeia e no posto, uma curandeira (metade delas com a fé ou o verde). Na capital e nas cidades, a torre de um mago com dois aprendizes, um templo com mais de um sacerdote, um alquimista e um encantador. Dois druidas e duas bruxas na região, cada um com o seu ermo, um querer e um aprendiz, morando no lugar de povo colado no ermo. A lista de feitiços de cada um sai da semente e da pessoa: um da base da tradição, os outros sorteados entre os que a mão alcança (na mão de Iniciante, 2 a 3; de Treinado, 3 a 5; de Mestre, 4 a 5; de Lendário, 5 a 6). O sacerdote tem voto, o druida tem laço, a bruxa tem dívida.

39.4 **A poção de cura.** Em todo lugar de povo. A botica da vila faz a Comum; a das cidades e a da capital, também a Incomum. Onde não há botica, a curandeira a faz na panela: a prateleira da aldeia guarda de 2 a 4, e a repõe devagar: se alguém leva todas, a primeira volta em 1 a 10 dias, e duas em até sete semanas (medido). O preço é o do estoque (a Comum vale 6 de tabela). A de Mana também se repõe, onde há botica. Na MESA, as poções da mesma categoria com o mesmo tanto e o mesmo preço saem numa linha só ("antídoto, poção de Mana Comum (de cada)").

39.5 **Os rivais.** Dos 37 que não são Lenda, doze seguem uma das quatro tradições (três de cada), com o foco dela. De quem chega a cada estação, 3 em 10, e o novato já entra com classe. O núcleo de quem luta pelo foco vira um foco, e não uma espada, pelo mesmo ferreiro da capital e pela mesma conta (24.3). A notícia diz a magia quando ela decidiu ("mata o ogro no Brejo do Ferro; a magia decidiu (lança de fogo)"). O rival de arma sabe uma Arte 12 vezes em 100 (a pequena com a mão de Treinado, a grande com a de Mestre), quando o catálogo de habilidades a tem (`arte=True`).

39.6 **As classes da gente.** A raridade sai da mão e da sorte (`tabelas_classes.GENTE`); a classe, pela semente, entre TODAS as da raridade que servem à pessoa (a do caminho do papel pesa 4, a do segundo caminho da mão 1), e a que já tem muita gente viva pesa menos (dividida pelo quadrado de um mais quantos a têm). As VARIANTES do molde (37: `C:caminho:N` e `I:caminho:N`) são Comuns e Incomuns com outra habilidade da lista da mãe e uma única só delas (33.15); o personagem também as pode receber, com o dobro do trabalho visto da de base. As faixas: sem classe 15 a 30%, Comum 40 a 60, Incomum 15 a 28, Rara 4 a 12, Épica 0,5 a 3; cerca de 60 nomes de classe num mundo, e nenhum com mais de 8% da gente.

39.7 **Os onze berços.** Aos seis de antes (a letra deles não muda) somam-se: **g)** o aprendiz da torre (arcano), **h)** o de criação da bruxa (pacto), **i)** o criado pelo druida (verde), **j)** o aprendiz de botica (alquimia) e **k)** o criado na rua (manha). Os três de tradição nascem com ela, o foco Comum em uso, a mão de Iniciante, um truque e os feitiços de grau 1 da casa, dois deles de ferir (e escolhem mais um de cada na última lição: 40.6), e o que ela pede: o laço com o ermo de quem o criou, ou a dívida do pacto (1). Quem o criou é o mestre dele, não o pai: não há casa.

39.8 **A Maré.** Na noite do Dia 310 a Mana subiu nas pedras. Quem tinha jeito acordou sabendo um truque; as boticas aprenderam a cura; a gente dos ermos desceu à estrada. É a entrada no save que já existe (`mare.efeitos_entrada_magia`, uma vez: a segunda recusa). A gente que conhecia um personagem do jogador (o de agora, ou um que já morreu; o boato não conta) segue quem era: ganha só o truque, a classe se não tinha nenhuma, e o voto, o laço ou a dívida que faltava escrever a quem já seguia uma tradição. Dos outros, os que passavam de três na mesma classe Comum ou Incomum acordam com outra que lhes serve. A prata de quem chega sai do lugar. A notícia corre a região inteira no mesmo dia.

39.9 **A entrada no save.** A Maré não se roda sozinha: ela entra com a etapa, que é uma entrada só, `python3 etapa310.py entrada` (o marco `mundo.oculto['entrada/310']`; a segunda vez, recusa: 38.7). A entrada chama a matéria e depois a Maré, que tem o marco dela, `mundo.oculto['entrada/mare']`. A Maré vem por último, e sem criar item no meio: assim a gente nova já nasce com os povos, as peças e as Artes da etapa, e as peças dela levam o número da vez do Livro de Itens. As perguntas da criação que estavam abertas mostravam os seis berços de antes: só DEPOIS da entrada se roda o `python3 cria.py reabre`, que abre as perguntas do personagem de novo, com os onze berços (27.2).


## 40. A segunda leva da magia (a etapa do Dia 310)

40.1 **O que muda para quem joga.** São 42 feitiços novos (29 de luta e 13 de cena; três destes são truques da casa) por cima dos de sempre, que não mudaram. E sete coisas em volta deles: os elementos **se combinam** (40.3); cada feitiço comum tem
o jeito **curto e o cheio** (40.4); quem tem a mão faz **o feitiço do seu jeito**, com o nome que der (40.5); todo personagem escolhe **a última lição** ao nascer (40.6); a lição de magia se ganha **na fala** (40.7);
o mago **não anda sozinho** para o inimigo, e a mesa só oferece o que faria alguma coisa (40.8); e a magia **se vê na rua** (40.9).

40.2 **Os feitiços novos.** O nome vale como se escreve: com espaço, com hífen, sem acento, em maiúscula. "Longo" quer dizer que ele começa agora e sai no começo do próximo turno, com a concentração do raio (11.4). A área pega até 4 pessoas, menos onde a linha diz outra coisa.

**Arcano**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| clarão | 1 | 4 | 6 | cega os inimigos de uma casa por 3 turnos: −4 no golpe, −8 no tiro e no feitiço que voa, e não acertam em cheio |
| rajada | 1 | 2 | 4 | joga o inimigo 3 casas para trás e o derruba; sai antes do golpe de quem está colado; leva a névoa que alguém pôs |
| breu | 1 | 2 | 8 | 4 turnos andando 1 casa por ação, e o próximo fogo fere 30% mais e segue ardendo |
| faísca | 1 | 2 | 5 | 1d6 de fogo no alvo e em mais um a 1 casa dele, um lance para cada |
| fio aceso | 1 | 2 | 4 | a arma de um dos seus fere 35% mais, abre um filete de fogo (15% do golpe, 3 rodadas) e conta inteira contra o que não tem corpo; até o fim da luta |
| estilhaço | 2 | 4 | 8 | 2d8 de gelo, e 3 turnos andando 1 casa por ação |
| passo curto | 2 | 4 | | some e aparece até 8 casas longe (`casa N`), sem golpe livre, e solto do feitiço que o prendia (agarrado, não sai: quem o segura vai junto) |
| desfazer | 2 | 4 | 6 | tira dos seus o que prende, cega, cala, amarra ou amaldiçoa a mira; do inimigo, contra a Firmeza, o escudo, a guarda, a bênção, a seiva, a arma acesa, a casca; e o campo que o outro lado mantém |
| tremor | 3 | 6 | 6 | longo: 1d8 em todos de uma casa, amigo ou inimigo, e os derruba |
| queda de estrela | 4 | 8 | 8 | longo: 1d12 de fogo na casa e em mais uma de cada lado; queima, e não toca os seus |
| destrancar | 1 | 2 | cena | uma fechadura da descida, sem chave e sem barulho; falhar por 5 ou mais emperra a porta |
| ver através | 2 | 4 | cena | quem está do outro lado da porta (quantos, e de que espécie); quem lança magia lá dentro sente |
| fogo manso | 1 | 3 | cena | o fogo da bancada conta como um preparo a mais (+2) na obra que se remata hoje, até a categoria do foco |
| porta da torre | 4 | 8 | cena | marca um lugar de povo (`alvo=marcar`) e depois abre a porta até ele: uma vez por semana, até 3 pessoas, sem a carga |

**Fé**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| juízo | 1 | 2 | 4 | 1d6; no maldito e no morto-vivo, 1d10 (60% mais) |
| muralha de luz | 2 | 6 | | +6 na Defesa, por 5 turnos, em você e nos seus a até 2 casas |
| cura em roda | 2 | 6 | 2 | a cura (1d8) em você e em todos os seus a até 2 casas |
| esconjuro | 3 | 6 | 6 | longo: 2d6 na casa e em mais uma de cada lado, só no maldito e no morto-vivo, até 3 deles |
| círculo santo | 4 | 8 | | longo: você e os seus a até 2 casas ganham, por 7 turnos, o escudo, a guarda contra feitiço e a seiva |
| casa benta | 1 | 2 | cena | a noite na estrada ou na descida traz metade dos encontros, e morto não entra |
| palavra verdadeira | 2 | 4 | cena | contra a Firmeza: uma resposta de sim ou não que não pode ser mentira; ela sabe o que lhe foi feito (−1 na opinião), uma vez por semana em cada pessoa; e a notícia corre: cada pessoa a quem já a pôs nesta semana dá +4 à Firmeza da seguinte |

**Verde**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| vinha | 1 | 2 | 6 | puxa o inimigo 3 casas para perto de você |
| casca | 1 | 2 | 4 | num dos seus, até o fim da luta: o golpe de aço tira 25% menos; o fogo, 30% mais |
| granizo | 1 | 2 | 6 | 1d6 de gelo que cai do alto: só o terreno mais alto e a cegueira de quem lança pesam na mira |
| aguaceiro | 1 | 2 | | faz chover: −4 no tiro e no feitiço que voa, e todos ficam molhados |
| enxame | 2 | 6 | 6 | 1d4 e veneno (metade do golpe por rodada, 3 rodadas) em até 3 de uma casa, amigo ou inimigo |
| inverno | 3 | 6 | 6 | longo: 1d10 de gelo na casa e em mais uma de cada lado, e 2 turnos quase sem andar; não toca os seus |
| velho do ermo | 4 | 8 | | longo: vem o Velho do Ermo, um javali da categoria do seu foco, e luta por você até o fim; um por luta; não sai da contagem do ermo |
| olho de gavião | 1 | 2 | cena | o que espera nos 2 próximos trechos da estrada |
| língua de bicho | 1 | 2 | cena | a conta certa dos bichos do ermo, e +4 no rastro de hoje |

**Pacto**

| feitiço | grau | Mana | alcance | o que faz |
|---|---|---|---|---|
| sombra | 1 | 3 | | apaga a luz da luta: quem não vê no escuro erra, os seus também; quem lança enxerga nela |
| unha da noite | 1 | 2 | 6 | 1d6 de sombra; o escuro não atrapalha, e nele fere 30% mais |
| mordaça | 2 | 4 | 6 | 3 turnos sem voz: não lança, e perde o feitiço que preparava |
| sono | 1 | 3 | 6 | o alvo perde o próximo turno, se ninguém bater nele antes (o sem vida não dorme) |
| sanguessuga | 2 | 4 | 6 | 2d6, e devolve a você tudo o que tirou |
| cão de sombra | 3 | 6 | | longo: um lobo de sombra da categoria do foco, com 60% do corpo; some se você cair, ou com a luz de um feitiço |
| fome da cova | 4 | 8 | 6 | longo: 1d12 em todos de uma casa, amigo ou inimigo, e devolve a você metade do que tirou |
| fio de cabelo | 2 | 4 | cena | com uma coisa da pessoa na mão, onde ela está hoje; quem lança magia sente o puxão; uma vez por semana |
| sonho emprestado | 2 | 4 | cena | contra a Firmeza dela, a qualquer hora do dia: ela sonha com você, e o que você pedir a ela amanhã tem +4; se falha, −2; uma vez por semana |

**Os três truques novos da casa** (com os de 39.2, são oito, mais a luz; 1 de Mana, um de cada por dia, sem voto, laço, foco nem mão): **limpar** (o corpo e a roupa: +1 no que se pede hoje), **achar** (+2 em procurar armadilha e passagem, hoje) e **vigiar** (quem vier de noite não pega ninguém dormindo).
A ordem de cada feitiço de cena: `magia_mundo.py lancar NOME [alvo=...]` (a lista inteira, no começo do `magia_cena.py`). O dado é o do rito: 2d20 + metade dos dados do atributo + a Conjuração. Tudo o que não cabe é recusado antes de gastar.

**A chance antes do dado.** O feitiço que rola (destrancar, a palavra verdadeira, o sonho emprestado, a praga, quebrar a maldição) mostra a conta com `conta` no fim da mesma ordem: a chance e o que custa falhar. Não rola, não gasta, não grava. O que sai sempre diz que não rola dado.

40.3 **A combinação.** O que já está no alvo, ou no tempo, muda o feitiço que chega. A mesa diz quando está armada ("molhado: o raio fere 30% mais").

| o que está | o que chega | o que acontece |
|---|---|---|
| molhado (a chuva, a água, o aguaceiro) | raio | fere 30% mais |
| molhado | gelo (granizo, estilhaço, inverno) | prende 1 turno, além do que o feitiço já deixa |
| molhado | fogo | fere 30% menos, e não pega |
| coberto de breu | fogo (lança, bola, faísca, estrela) | fere 30% mais, segue ardendo (15% por rodada, 3 rodadas), e o breu se gasta |
| com pele de casca | fogo | fere 30% mais |
| no escuro (a noite, a caverna, a sombra) | sombra (unha da noite) | fere 30% mais |

Quem é ardente não se molha. O resto (dobrar o dano, encadear) não existe: uma combinação por lance a favor, e nunca duas.

40.4 **Curto ou cheio.** Doze dos feitiços de sempre têm dois jeitos. O curto é o que se conhece. O **cheio** (`lancar seta cheia em NOME`; `cheio`, `cheia` e `cheias` valem todos) gasta **o turno todo** e a Mana da tabela, sai um por turno, e é só de quem o jogador comanda. O de grau 2, que já gastava o turno, começa agora e sai no começo do próximo.
A mesa mostra a segunda linha só na cena que a pede: a seta cheia no escuro, na chuva ou com gente no caminho; a cura cheia quando o ferido está longe; o prender cheio em quem vem chegando, se há mais de um inimigo (num duelo, dois curtos rendem mais). A ordem escrita à mão vale sempre.

| feitiço | Mana | o cheio faz |
|---|---|---|
| seta cheia | 3 | o escuro, a chuva, a cobertura e gente no caminho não atrapalham, e +4 no lance |
| escudo cheio | 3 | em você e num dos seus a até 4 casas |
| cura cheia | 5 | alcança 4 casas |
| amparo cheio | 3 | todos os seus caídos, sangrando ou com veneno a até 2 casas |
| medo cheio | 5 | no alvo e em mais um a 1 casa dele |
| afugentar cheio | 5 | no alvo e em mais um bicho a 1 casa dele |
| espinho cheio | 3 | +4 no lance, e o veneno morde o dobro (metade do golpe) por 5 rodadas |
| sangria cheia | 3 | devolve tudo o que tirou, e quem está colado não bate antes |
| prender cheio | 4 | 4 turnos em vez de 2, e puxa o alvo 1 casa |
| raízes cheias | 4 | 4 turnos em vez de 2, e puxam o alvo 1 casa |
| lança de fogo cheia | 6 | atravessa: fere cada inimigo na linha até o alvo, e cada corpo tira 30% da força dela |
| bola de fogo cheia | 8 | poupa os seus |

40.5 **O feitiço do seu jeito** (`tempero.py ver`; `tempero.py faz FEITIÇO GANHO PERDA "o nome que você der"`). Quem sabe um feitiço de luta e tem a mão que o grau pede (Treinado para os graus 1 e 2, Mestre para o 3, Lendário para o 4) faz outro, dele, com **um ganho e uma perda**. Estuda os blocos do grau (40.7) e, no fim, rola a Conjuração contra 28 + 6 por grau; o `ver` diz a chance de hoje antes de começar. Passou, nasce, e é dele: ninguém mais o sabe até ele ensinar (`magia_mundo.py estudar NOME com=ELE quem=QUEM`: quem aprende paga o salário dele por bloco). Falhou: estoura na mão (uma ferida leve no braço), e metade do estudo se perde. O que fica a meio guarda o nome, o ganho e a perda (a MESA diz; `tempero.py segue` continua); começar um de outro feitiço antes de acabar pede `larga=sim`. Cabem 2 na cabeça de um Treinado, 4 na de um Mestre, 6 na de um Lendário. O nome que já existe é recusado, de qualquer jeito que se escreva.
- **Os ganhos:** longe (3 casas a mais) · fundo (fere 20% mais; não no que pega uma casa inteira, nem na sanguessuga, que devolve tudo) · demorado (1 turno a mais; não no que cega, cala ou adormece) · ligeiro (sem golpe livre de quem está colado) · barato (1 de Mana a menos; não nos do grau 4) · fogo, raio ou gelo (ganha o elemento, e com ele a combinação).
- **As perdas:** caro (+1 de Mana; do grau 3 para cima, +2) · curto (3 casas a menos) · raso (fere 20% menos) · breve (1 turno a menos) · sangrento (tira 4% do PV máximo de quem lança, a cada lance). Gravado numa peça (`encanto.py gravar`), o sangrento sangra quem o solta do mesmo jeito; o caro não se grava (a peça não gasta Mana, e ele ficaria só com o ganho). O nome não pode ser o de outro feitiço, nem o de um feitiço seguido do que a ordem lê ("Seta Cheia", "Prender em Casa").
- O ganho e a perda que se desfazem (longe e curto, fundo e raso, barato e caro, demorado e breve) são recusados. Nenhum par sai melhor que o feitiço de sempre em toda cena (FE4).

40.6 **A última lição.** Todo personagem que nasce escolhe **um truque da casa**, e quem nasce numa tradição escolhe também **um feitiço de grau 1 dela**. São as primeiras perguntas do jogo, com as letras e a frase de cada opção; a letra (ou o nome, escrito como se quiser) **já aplica a escolha**: nada rola, o relógio não anda. O comando `magia_mundo.py licao FEITIÇO` faz o mesmo. Enquanto falta escolher, o "Você" da MESA lembra. O personagem que morre leva a pergunta dele.
**Todo mago nasce com dois feitiços que ferem, ou mais:** o da torre, a seta e a faísca; o da bruxa, a sangria e a unha da noite; o do druida, o espinho e o granizo. As duas builds que lutam com a arma e levam a magia ao lado nascem com um: a Flecha do Ermo (o arco), o granizo; o Martelo do Altar (a maça), o juízo.

40.7 **A lição de magia** (`ensino.py`). Um feitiço se aprende de quem o sabe, ao salário dele por bloco (3 blocos o truque, 6 o grau 1, 18 o 2, 54 o 3, 162 o 4, vezes o talento). Duas portas abrem a lição por menos:
- **A casa.** Quem criou o personagem (mestre, pai ou mãe) não cobra dele os truques nem **o primeiro feitiço**, à escolha dele: a escolha é uma só, e vale no primeiro bloco de estudo. O resto sai pelo preço de sempre.
- **O pedido ganho na fala.** `fala.py conta QUEM ensina=FEITIÇO` mostra a chance, e `fala.py pede QUEM ensina=FEITIÇO` rola, uma vez. O tamanho do pedido é o do feitiço: o truque e o grau 1, médio; o grau 2, grande; o 3 e o 4, absurdo. **Ganhou por 6 ou mais: de graça. Ganhou com um preço:** o jogador escolhe pela letra, e a letra já vale: em serviço (1 bloco de trabalho por bloco de lição), daqui a 7 dias de graça, por metade da prata, ou desiste. O "não" vale 7 dias. O combinado é daquele feitiço, com aquela pessoa, e dura até ele aprender.
- O que se combina na cena sem dado, o Mestre registra: `ensino.py combina FEITIÇO com=QUEM graca|servico|metade|prazo "por quê"`.
- **Quem não segue tradição** vê no "Você" a Mana que todo mundo tem, o que sabe, e quem ensina o arcano ali, com o preço. A primeira lição do arcano escolhe a tradição, uma só na vida.

40.8 **O mago na luta.**
- **Sem ordem, quem luta de longe com a magia segura onde está,** e a luta pergunta; lançado o feitiço de uma vez, também segura (antes, ele andava sozinho para o inimigo). Quem luta com o aço segue como sempre, o clérigo da maça também. A ordem do grupo (`atacar`) continua mandando.
- **A mesa só oferece o que faria alguma coisa agora:** o amparo só com quem sangra, tem veneno ou caiu; a cura, enquanto há o que curar e o teto do dia deixa; a bênção, a guarda, a casca, a arma acesa e o mau-olhado, em quem ainda não os tem; a sombra e o aguaceiro, se ainda não está escuro nem chove; a mordaça e o nó, só em quem já se mostrou mago (o foco na mão, o feitiço que lançou ou prepara). **A ordem escrita à toa é recusada, com o porquê (e em quem ela faria alguma coisa), e nada se gasta.** Se a cena muda entre a ordem e a vez de quem lança (quem a vinha ia puxar já chegou, o sangue já parou), o feitiço não sai: a Mana fica, e a luta para e pergunta.
- **O que é segredo não se entrega:** a mesa não aponta a maldição escondida de ninguém. Quem desconfia manda o esconjuro ou o castigo assim mesmo, e paga a resposta com a Mana e o turno ("ninguém sente nada: ali não há maldito nem morto-vivo").
- **O medo que pega** ainda passa pela coragem do alvo, e a tela diz o que foi: tremeu, fugiu ou aguentou (antes, dizia só "PEGA").
- **O grau 5** (o capítulo 36): a mesa já escreve a ordem inteira, com `preco=` na primeira moeda que não mata; o `preco=` dito vale (era sempre recusado). O Chamado de Volta não pede alvo: vale por todos os seus, e é recusado se ninguém caiu nem está ferido. O Chamar e o Ermo em Armas são recusados, sem gastar, quando nenhum bicho daquele ermo atende ao seu foco.

40.9 **A magia no mundo.**
- **Na rua, agora:** onde há quem saiba, a MESA mostra numa linha uma ou duas pessoas dali fazendo o que **sabem de verdade** ("Tomásia acende os lampiões da rua com o dedo"). De noite, a rua não mostra nada.
- **De quem se aprende:** quem o sabe; o escrito; o santuário (a fé; o grau 4, só o da capital); o ermo do laço (o verde; o grau 4, só com a fartura em 90% ou mais). Nenhum feitiço novo fica sem quem o ensine: o que nenhuma pessoa viva sabe dorme num escrito, no fundo de uma masmorra (`leva_magia.py ver` diz onde: SÓ O MESTRE). Dos feitiços velhos também: na entrada, o que ninguém ensina (nem pessoa, nem escrito, nem santuário, nem ermo) passa a quem tem mais mão naquela tradição; no save que já entrou, `leva_magia.py orfaos` faz o mesmo, num evento, e recusa se não há órfão. O feitiço do arcano ou do pacto que uma pessoa só sabe pode se perder com ela.
- **Os escritos no tesouro:** 15 em 100 das peças de um tesouro novo são um escrito, no lugar da peça (e não a mais), com um ou dois feitiços de uma tradição.
- **O feitiço que alguém inventou** só se aprende dele, ou de um escrito dele.

40.10 **A entrada** (`leva_magia.efeitos_entrada`, no `etapa310.FRENTES`; o marco `mundo.oculto['entrada/magia']`). No save que já existe, quem seguia uma tradição acorda, na Noite da Maré, sabendo um ou dois dos novos, pela mão que tem; quem sabia um truque, três vezes em dez, sabe outro; as lojas ganham os escritos novos; e o que ninguém vivo ensina desce ao fundo das masmorras. O mundo que nasce do zero também a tem (a gente dele já nasce com os feitiços novos). **A prata e a matéria não mudam;** a segunda vez, recusa. Sem o marco, a rua fica calada.

40.11 **A régua** (os pontos de vitória, em 100 lutas, que o feitiço soma ao kit de sempre, na cena que o pede; o lançador e os outros no nível 50, tudo Raro; de 300 a 1.800 lutas por linha, com erro de 2 a 4 pontos; a mira: de 5 a 15 na cena certa, e nada novo acima de 15 sozinho; a FE15 mede tudo de novo).

| Arcano | Fé | Verde | Pacto |
|---|---|---|---|
| clarão +4 (contra a arqueira, +12) · rajada +10 · breu +10 com a lança de fogo · faísca 0 a +3 · fio aceso +1 com três, +10 com cinco · estilhaço +10 · passo curto +12 · desfazer +12 contra a bruxa · tremor +13 · queda de estrela +15 | juízo +1 (contra o maldito, +14) · muralha +9 · cura em roda +2 com três, +6 com cinco · esconjuro +14 contra seis mortos-vivos · círculo santo +10 | vinha +8 contra o mago lá atrás · casca +4 a +6 · granizo 0 (de noite, +7) · aguaceiro +1 sozinho · enxame +13 · inverno +14 · velho do ermo +12 (com três de cada lado, +1) | sombra +9 a +11 · unha da noite 0 (de noite, +9) · mordaça +8 contra o mago · sono +7 · sanguessuga +8 · cão de sombra +8 · fome da cova +7 |

O que vale 0 na régua vale noutra coisa: a faísca, o granizo e a unha da noite são o segundo feitiço que fere de quem nasce mago (e os dois últimos, os que o escuro não atrapalha), e o aguaceiro arma o gelo e o raio.
O cheio contra o curto, na cena em que a mesa o mostra: de −6 a +7 (o melhor, a lança de fogo que atravessa; o pior, o escudo com três de cada lado). A luta sem nada disso sai igual à de antes, dado por dado.
O feitiço do seu jeito fica na mesma régua. Os pares que mais somam: a sanguessuga barata e curta, +15; o estilhaço fundo, +13 a +15; o clarão barato, +15 contra a arqueira; o Velho do Ermo ligeiro, +16 (o de sempre dá o mesmo); o tremor barato e sangrento, +15; a queda de estrela longa, o mesmo que a de sempre. O barato no grau 4 passava do teto (a queda de estrela ia a +24: duas numa luta), e não se oferece. (De 200 a 600 lutas por linha.)

## 41. O céu do dia e a magia de improviso (a equipe do Dia 310)

41.1 **O céu do dia.** Chove, venta, a neblina desce, e isso pesa na luta a céu aberto, dos dois lados. A primeira linha da MESA diz o céu de agora e o que vem ("céu: chuva, para à tarde e
deixa lama"). A linha de baixo diz o que ele muda para o PERSONAGEM, com os números dele, e só aparece se muda alguma coisa: quem só bate de perto, ou só trabalha na forja, quase nunca a lê.
A última linha de cada comando e a chegada de uma viagem também dizem o céu.
**A promessa não mente:** o céu sai da semente do mundo, da terra, do dia e da estação, e é o mesmo para quem espera e para quem vai. Na estrada entre duas terras, a linha diz as duas coisas: o que
vem para quem para ali, e o que vem "seguindo viagem". Ir agora ou esperar é escolha dele: quando o céu é contra ele, a linha traz o comando inteiro (`ato.py esperar 2`), e só se o bloco de lá é
mesmo melhor do que este. O escuro entra nessa conta (−8 no tiro, mais do que qualquer céu): a chuva que só para de noite manda "esperar passar e clarear".
Com um improviso de pé que muda a próxima luta (41.6), a linha diz a luta que ele vai abrir, e não o céu que ele tirou dela; com a luta já aberta, ela cala: o quadro da luta tem o tempo dela.

41.2 **O que cada céu faz.** São os tempos do 3.9, com os números de sempre (só a neblina do céu é mais rala do que a do feitiço): o céu escolhe qual vale.

| o céu | o que faz na luta | quando cai | a favor de |
|---|---|---|---|
| chuva | −4 no tiro e no feitiço mirado; todos ficam molhados: o raio fere 30% mais e não perde a mira, o gelo prende, o fogo fere 30% menos | começa a qualquer hora antes da noite, e dura de 2 a 4 blocos | o verde |
| vento | −2 no tiro e no feitiço mirado | começa da alvorada ao entardecer, e dura 2 ou 3 blocos | o arcano |
| neblina | −4 no tiro e no feitiço mirado, e a flecha não acha ninguém a mais de 6 casas (na névoa do feitiço, que é mais grossa, 3): só nas DUAS PRIMEIRAS rodadas | só na alvorada e na manhã | o pacto |
| lama | cada ação de andar leva 1 casa, não 2; se a luta não começa longe, só da SEGUNDA rodada em diante | nos 2 blocos depois da chuva | ninguém |
| calor | a armadura de metal cansa 1 a mais por rodada | tarde e entardecer (ou manhã e tarde), na primavera e no verão | a fé |
| limpo | nada | o resto | a fé, só na alvorada |

**O céu de cada tradição:** na luta, cada feitiço dela custa 1 de Mana a menos (nunca abaixo de 1), para quem quer que o lance, dos dois lados. O quadro da luta avisa quando é alguém seu.
O feitiço cuja linha diz que o tempo não o atrapalha segue assim, com céu e sem céu.

41.3 **De quantos em quantos.** De cada 100 blocos do ano: 63 limpos, 15 de chuva, 9 de lama, 7 de vento, 4 de neblina, 2 de calor. O dia tem um tempo só (de cada 100 dias do inverno, 28 são de
chuva, 20 de vento, 21 de neblina e 31 limpos; o verão tem 22 de calor). São três terras (a da capital e a de cada cidade), cada uma com o seu céu: em mais da metade dos blocos, o céu de
duas delas não é o mesmo. O nome da cidade puxa: na terra de uma cidade "da Névoa", o dia de
neblina pesa uma vez e meia no sorteio. O ermo tem o céu do povoado de onde se sai para ele; a estrada entre duas terras tem, até o meio, o de onde se saiu, e do meio em diante o de para onde se vai.

41.4 **Onde vale.** Na luta a céu aberto: a praça, a estrada, o ermo, a caçada. Não há céu na masmorra nem na gruta. **A luta debaixo de teto (a taverna, a casa, o templo) leva
`"teto": true` no cenário:** é o Mestre quem diz. Na caçada e na estrada vale o céu do bloco em que o bicho apareceu, como o escuro: a tela do encontro o diz, e a primeira linha da MESA também, se
o de agora já é outro ("céu: limpo; na luta deste encontro: vento forte"). O `"tempo"` que o Mestre escreve
à mão no cenário manda no do céu e vale a luta inteira (`"tempo": ["limpo"]` tira o céu). Fora da luta o céu é cena: não muda o passo da viagem, o rastro, a coleta nem a obra.

41.5 **O freio, medido** (quem nasce contra o guarda, e o par contra o par de guardas; de 500 a 3.000 lutas por casa, com as mesmas sementes em cada céu). Em pontos de vitória: chuva até −13 em
quem atira ou mira feitiço (o par de magos, −16: no molhado eles perdem também a faísca); vento −2 a −9; neblina −2 a −10; lama −2 a +9; calor −1 a +5. Nenhum céu tira mais de 15 de quem nasce,
sozinho. Sem o freio, a neblina de luta inteira tirava 24 do arqueiro, e a
lama desde a primeira rodada dava 31 ao mago que começa perto: por isso uma abre e a outra demora a pegar. Quem vive da caça tira, num mês, 2,3 diárias por dia com o céu, e 2,7 sem ele.

41.6 **A magia de improviso.** O feitiço faz o que a página diz. O improviso faz o que a CENA pede, pequeno e uma vez. Cada tradição mexe em quatro coisas, e o jogador diz o que faz com elas:

| tradição | mexe em |
|---|---|
| arcano | fogo, luz, ferro, ar |
| verde | planta, bicho, água, terra |
| fé | corpo, medo, palavra, mortos |
| pacto | sombra, sono, sangue, osso |

**Quem só sabe um truque da casa também improvisa,** na coisa do truque e só no tamanho miúdo: acender e luz (fogo, luz), benzedura (corpo), conservar (planta), remendar (ferro), aquietar (bicho),
limpar (água), achar (terra), vigiar (sono). O ferreiro e o guarda têm a sua magia miúda. Quem não sabe nada não improvisa, e o comando diz quem ali ensina um truque (3 blocos leves, pagos).
O voto quebrado e o verde sem laço não mexem em nada: sobra o truque.

| tamanho | contra | Mana | o que dá (um só) |
|---|---|---|---|
| miúdo: o que cabe na mão | 23 (19 na coisa de um truque que ele sabe) | 1 | +4 no próximo teste, dele |
| médio: uma pessoa, uma porta | 27 | 2 | +6 no próximo teste (também de outro, com `em=ID`), ou tira um estorvo da cena: frio, escuro, fumaça ou barulho |
| grande: uma sala, um bando | 31 (37 se é o que alguém esconde, com `contra=ID`) | 4 | UMA VERDADE, que o Mestre tem de dar; ou a próxima luta começa com neblina, lama, luz ou tempo bom |

41.7 **O dado** é o da praga: 2d20, metade dos dados do atributo e a Conjuração da tradição. **A chance vai à mesa antes,** com o mesmo número do dado. A Mana se paga, dê certo ou não.
**O retrochoque:** quem falha por 10 ou mais, ou tira dois 1, gasta 1 de durabilidade do foco (se o usa), e leva −4 no próximo teste da cena. A chance dele também vai à mesa.

| quem acabou de nascer | truque 19 | miúdo 23 | médio 27 | grande 31 | escondido 37 |
|---|---|---|---|---|---|
| o guarda ou o caçador que sabem acender | 44% | . | . | . | . |
| o ferreiro que sabe acender | 75% | . | . | . | . |
| a bruxa | 86% | 74% | 57% | 40% | 20% |
| o druida | 92% | 82% | 68% | 50% | 28% |
| o mago da Torre | 96% | 89% | 78% | 63% | 38% |
| o noviço do templo | 98% | 92% | 82% | 68% | 42% |

41.8 **O freio do improviso.** Um por bloco e três por dia, de quem faz e de quem recebe (o que é da cena, feito por um companheiro, conta no dia do personagem). Um ganho de pé por vez. Vale no
bloco em que foi feito e no seguinte, **num teste só**, e some. **O teto é +8,** com tudo o que já ajuda aquele teste: a habilidade, a árvore, o povo, a única, a sola virada, o truque de casa (o atributo e
a mão não contam). A conta já diz o número certo ("+3, e não +6: ele já leva +5 nele"), e, onde ele não daria nada, o comando recusa antes do dado: o pequenino que anda escondido (+8) não precisa do ar.
Não treina atributo nem tradição. Não se faz com a luta aberta.

41.9 **Onde o ganho entra,** e em mais lugar nenhum: no `teste.py` (no teste de preço, de obra, de cura ou de estudo, não: ele fica de pé, e o comando o diz); no pedido da `fala.py` (no preço, não); na
fuga da estrada e do bicho (o dado é um só, o de quem comanda a saída: em quem vai junto, o comando recusa); em andar escondido, escutar à porta, procurar (vale a procura inteira da sala; o rastro da caçada e a coleta, não: dão matéria), abrir com a gazua, desarmar e arrombar; e na
abertura da próxima luta. O estorvo do escuro deixa procurar, abrir e desarmar sem luz na masmorra; o frio, a fumaça e o barulho são do Mestre:
ele não cobra pena nem teste por isso. **O comando recusa antes do dado,** e nada se gasta: prata, matéria, peça, comida, cura, preço, obra, estudo e cópia; e o que não mudaria a luta: o tempo bom no céu limpo, a neblina na neblina, a luz de dia (com um bicho à
frente, conta o bloco em que ele apareceu).

41.10 **O comando** (do personagem, ou `quem=ID`):
- `magia_mundo.py improviso`: o que ele mexe, a chance de cada tamanho e para que serve.
- `magia_mundo.py improviso COISA TAMANHO [PARA] "o que ele faz"`: a conta e a chance, sem dado, e a linha pronta da opção "(magia)" para a pergunta. PARA é o teste em que o ganho entra: `teste`
  (o padrão), `fala`, `fuga`, `escondido`, `escutar`, `achar`, `gazua`, `desarmar`, `arrombar`; no médio, também `frio`, `escuro`, `fumaça`, `barulho`; no grande, `fato` (o padrão), `neblina`, `lama`,
  `luz`, `limpo`. O que se preparou para andar escondido, escutar e os outros entra também no `teste.py`, se o nome do teste o diz ("passar escondido pelo guarda").
- `magia_mundo.py improviso rola`: rola o que foi mostrado neste bloco. Se o jogador já escolheu a opção "(magia)" na pergunta, o comando inteiro com `rola` no fim mostra e rola de uma vez;
  se a chance caiu desde a pergunta (o corpo cansou, o foco gastou), ele não rola: mostra a nova.

41.11 **Três exemplos, rolados de verdade** (as saídas são do motor):

**O mago.** Ivo, aprendiz da torre, de noite, com chuva, quer sair sem que os guardas o vejam.
`magia_mundo.py improviso ar miúdo escondido "o ar leva o som dos meus passos"` diz: 89%, por 1 de Mana. O jogador quer.
`improviso do ar (miúdo): 5 e 11, 1d6+1d3 (6+1), +7 de Conjuração do arcano = 30 contra 23: PASSA. DEU CERTO: +4 no próximo andar escondido de Ivo, uma vez, até o fim da madrugada.`
O Mestre pede o teste: `passar escondido pelos guardas da porta: 1 e 20+1, 1d3 (3), +4 de Agilidade, +4 (com o ar, de improviso, +4) = 33 contra 29: PASSA`. Na madrugada ele pergunta ao vento quem subiu a
rua (grande, 63%, 4 de Mana): `28 contra 31: FALHA. Não deu: a Mana foi, e mais nada.` Se desse, o Mestre lhe devia uma verdade.

**O ferreiro que sabe acender.** Bento quer dois homens do senhor para abrir a mina velha. Com o truque ele só mexe no fogo, e só no miúdo.
`magia_mundo.py improviso fogo miúdo fala "a brasa se levanta quando eu falo"` diz: 75%, por 1 de Mana. `6 e 17, 1d6 (2) = 25 contra 19: PASSA: +4 no próximo pedido.` A conta do pedido já o traz: `+6 de Vontade +4 do fogo, de improviso,
contra 35: passa 59%`. E o dado: `34 contra 35: FALHA. não ganha.` A magia ajuda; não obriga ninguém. Ao pedir o médio, ouve: `com o truque (acender) Bento só faz o miúdo com o fogo`.

**Quem não sabe nada.** Tomé, filho de caçador, pede o mesmo e lê: `Tomé não tem magia com que improvisar: quem sabe um truque que seja já mexe na coisa dele. Um truque se aprende em 3 blocos leves, com quem o sabe, que cobra a hora dele.
Aqui: Bilita sabe conservar (magia_mundo.py estudar conservar com=bilita)`. Ele paga 9 de prata, estuda 3 blocos, e na manhã seguinte já mexe na planta: `improviso planta miúdo achar "o capim pisado se levanta e mostra o
rastro"`, 44%, 1 de Mana (e 20% de voltar contra ele). `17 e 18, −4 = 31 contra 19: PASSA`, e o teste que o Mestre lhe pede (`teste.py "procurar o rastro do ladrão" Percepção contra=26`) leva +4. O rastro da caçada (`caca.py`) não o leva.

41.12 **O que é do Mestre.**
- **A verdade** é uma frase, e é verdadeira: o que a coisa viu ou sente ali (a água do poço viu quem bebeu; o osso sabe como morreu). Se não há o que saber, é isso que ele diz. O pedido fica na
  MESA, como nota "(só o Mestre)", até o turno fechar.
- **O tamanho** é o da cena: o que o jogador descreve tem de caber nele. Apagar as velas da sala é médio; calar a rua inteira, não é improviso.
- **O companheiro que sabe magia** improvisa com `quem=ID`, com a Mana e o dia dele. O script não paga a quem ajuda: isso é conversa.

**De fora, de propósito:** o passo da viagem, o rastro da caça e o vapor não mudam com o céu (o contrato manda valer num lugar só, a luta), e não há granizo, neve nem raio que cai.

## 42. O gesto da arma, a Hora Certa e as técnicas dos ofícios (a etapa do Dia 310)

42.1 **O que muda na parada da luta.** Quem o jogador comanda tem, além do que aprendeu, três coisas que não se aprendem: o **gesto** da arma que está na mão, a **Guarda Fechada** e a **Hora Certa**. E há 19 técnicas novas para aprender, dos ofícios, das tradições, das armas pobres e das mãos nuas. **Uma por turno**: a Arte (29.11), a técnica nova e o gesto dividem a mesma vez, e o resto do turno segue a ordem de antes (bate).

42.2 **A Hora Certa e a Guarda Fechada: o ciclo de um contra um.** Bater sempre deixou de ser a única resposta certa.

- **A Guarda Fechada** (`Nome: fazer guarda fechada`) troca as ações do turno por Defesa até o próximo turno (+5 a +7, no teto de +8 com a Guarda do escudo e a de Bigorna) e devolve 1 de fôlego. Quem errar nela **a até 2 casas** fica **ABERTO** até o fim da rodada seguinte, e a luta faz uma parada: é a hora de cobrar (uma parada por guarda: quem mais se abrir depois do primeiro fica no quadro, e pode ser cobrado do mesmo jeito). A ação a mais de quem se esforça ainda sai, e cobra o fôlego dela: ele golpeia pouco, e não nada (quem quer juntar fôlego guarda com a postura defensiva, em que ninguém se esforça: `Nome: atacar defensiva` e `Nome: fazer guarda fechada`).
- **A Hora Certa** (`Nome: fazer hora certa em ALVO`) é o golpe com o corpo inteiro. Só vai em quem está **no chão, tonto, preso, sem fôlego** ou **que errou na sua guarda**. A mesa só a mostra quando há de quem cobrar, e diz por quê. Com `sempre` no fim da ordem, ela espera e sai cada vez que ele se abre.
- **Fechar a guarda não é perder a vez, e não é de graça.** No berço (as três builds do guarda, no nível 5, tudo Comum, contra outro guarda), quem a fecha leva de 25 a 30% menos dano na rodada, e dá de um terço a metade do que daria; o outro erra e se abre em mais de 9 de 10 rodadas; e a Hora Certa fere de 15 a 35% mais que o golpe comum em quem está caído. Fechar e cobrar vence tanto quanto só bater (de 48 a 60% contra de 50 a 57%): é outro jeito de lutar, e não o jeito certo. No nível 20 e no 50, contra uma espada igual (300 lutas por casa, ±6), dá no mesmo com a espada e com o malho (de 1 ponto a menos a 5 a mais); a adaga, que fere pouco por golpe, ganha uns 9 pontos com ele (de 32 para 41%), e ainda perde da espada.

42.3 **O gesto da arma.** Um por família: um golpe mais fraco que faz outra coisa. Não ocupa vaga, não tem grau nem marca, ninguém o ensina nem copia, e o robô não o usa. O número sobe com a **mão** na arma (0 ou 1 · 2 · 3 · 4 ou 5 · 6 ou mais); no cajado, com a melhor entre a mão da maça e a da tradição. O gesto que saiu **descansa um turno**.

| O gesto | A arma | O preço | O que faz | Os números pela mão |
| --- | --- | --- | --- | --- |
| **A Hora Certa** | qualquer arma | 1 de fôlego (além do da arma), 1 ação | só em quem está no chão, tonto, preso, sem fôlego ou errou na sua guarda: o golpe vai com o corpo inteiro | dano 130%·133%·135%·138%·140%; acerto +4 |
| **A Guarda Fechada** | qualquer arma | nenhum fôlego, as ações do turno | as ações do turno atrás da arma: mais Defesa até o próximo turno e 1 de fôlego de volta; quem erra em você, a até 2 casas, se abre para a Hora Certa | Defesa +5·+5·+6·+6·+7; fôlego de volta 1 |
| **O Passo de Lado** | espada ou adaga | 1 de fôlego (além do da arma), 1 ação | golpeia e sai uma casa sem dar abertura: ele gasta passo para voltar | dano 75%·77%·78%·80%·82%; acerto +1·+1·+1·+2·+2; recua (casas) 1 |
| **O Cabo no Queixo** | machado ou montante | 1 de fôlego (além do da arma), 1 ação | o outro lado da arma, de perto: fere menos e vai deixando tonto | dano 70%·72%·73%·75%·78%; acerto +1·+1·+1·+2·+2; carga de cabeça 4·4·5·5·6 |
| **A Ponta Baixa** | lança ou alabarda | 1 de fôlego (além do da arma), 1 ação | a ponta vai na perna: vai desequilibrando até ele cair | dano 75%·77%·78%·80%·82%; acerto +1·+1·+1·+2·+2; carga de pernas 5·5·6·6·7 |
| **A Pancada no Elmo** | maça ou martelo ou malho | 1 de fôlego (além do da arma), 1 ação | na cabeça, sempre na cabeça: vai deixando tonto até ele perder o turno | dano 75%·77%·78%·80%·82%; acerto +0·+0·+0·+1·+1; carga de cabeça 5·5·6·6·7 |
| **O Tiro na Perna** | arco ou besta | 1 de fôlego (além do da arma), 1 ação | a seta vai na perna de quem vem: vai desequilibrando, e quem cai não chega | dano 75%·77%·78%·80%·82%; acerto +1·+1·+1·+2·+2; carga de pernas 6·6·7·7·8 |
| **O Soco Seco** | punho | 1 de fôlego (além do da arma), 1 ação | no queixo, curto: vai deixando tonto | dano 90%·92%·95%·100%·100%; acerto +1·+1·+2·+2·+3; carga de cabeça 5·5·6·6·7 |
| **A Ponta do Cajado** | cajado | 1 de fôlego (além do da arma), 1 ação | empurra uma casa quem colou: o mago volta a ter espaço | dano 90%·92%·95%·97%·100%; acerto +2·+2·+2·+3·+3; afasta (casas) 1 |

42.4 **As 19 técnicas.** São habilidades do catálogo como as Artes (29.11): têm grau, que sobe pelo uso, ocupam vaga e podem ser esquecidas. As dos ofícios e das tradições valem com **qualquer arma na mão**, e o nó delas mora no degrau II do ramo; as da adaga, do arco, da besta e do escudo, no degrau III; as duas das mãos nuas não têm nó. A que paga **fôlego** é um golpe da arma (a conta do golpe de sempre); a que paga **Mana** é um lance miúdo, com 1 ação: é o que o mago faz quando não é hora do feitiço grande, e o que o ferreiro ou a curandeira têm para fazer numa briga. Os números vão do Iniciante ao Grão-Mestre, e nenhum grau é mudo.

| De onde | A técnica | O preço | O que faz | Os números por grau | O banco (I · Ap · Ad · P) |
| --- | --- | --- | --- | --- | --- |
| a Forja, a Liga | **O Carvão Vivo** | 1 de fôlego (além do da arma), 1 ação | a brasa da forja, da tenaz para o peito do outro, a até 2 casas: o golpe é raso, e o fogo fica por 3 rodadas | dano 80%·80%·82%·82%·85%·85%; acerto +4·+4·+5·+5·+5·+6; queima 50%·52%·55%·60%·60%·65% do dano por 3 rodadas | +5,0 · +6,3 · +11,5 · +11,9 (o duelo de espada) |
| o Couro, a Costura | **A Correia no Pé** | 1 de fôlego (além do da arma), 1 ação | o laço de couro pega o tornozelo a até 2 casas: fere como um golpe e enche a carga de pernas, até ele cair | dano 110%·110%·115%·115%·120%·120%; acerto +5·+5·+6·+6·+6·+7; carga de pernas 8·9·10·11·12·13 | +3,3 · +4,3 · +6,5 · +5,1 (o duelo de espada) |
| a Caça, o Bote | **O Bote da Tocaia** | 1 de fôlego (além do da arma), 1 ação | o caçador espera o bicho falhar: só sai em quem está no chão, preso, sangrando, ardendo ou tonto, e então acerta e fere muito mais | dano 130%·133%·135%·138%·140%·140%; acerto +5·+5·+6·+6·+7·+8 | +4,5 · +2,4 · +4,7 · +4,8 (o duelo de espada, os dois com o Corte Fundo) |
| a Coleta, a Mão | **A Veia da Pedra** | 1 de fôlego (além do da arma), 1 ação | bate na armadura como se bate na rocha, onde ela racha: a armadura melhor que a arma protege menos | dano 115%·115%·120%·125%·125%·130%; acerto +4·+5·+5·+5·+6·+6; a armadura melhor que a arma vale só 60%·60%·50%·50%·40%·33% | +3,9 · +8,0 · +7,9 · +8,1 (o martelo contra a armadura uma acima) |
| o Comércio, a Estrada | **O Berro de Feira** | 2 de Mana (não volta na luta), sem ação | a voz que cala uma praça, em cima de quem ataca: os que a Firmeza não segura golpeiam pior no turno seguinte deles | acerto +2·+3·+4·+4·+5·+6; até 3·3·4·4·5·6 alvos; o outro golpeia pior, −3·−4·−4·−5·−5·−6 no turno seguinte | +8,0 · +8,2 · +8,6 · +11,3 (um contra quatro mais fracos) |
| a Cura, a Vigília | **O Dedo no Nervo** | 1 de fôlego (além do da arma), 1 ação | quem sabe onde sara sabe onde dói: o golpe curto deixa o braço dele dormente, e ele golpeia pior no turno seguinte | dano 118%·120%·122%·125%·125%·130%; acerto +6·+6·+6·+6·+7·+7; o outro golpeia pior, −3·−3·−4·−4·−5·−6 no turno seguinte | +3,1 · +3,9 · +6,3 · +7,7 (o duelo de espada) |
| a Alquimia, o Corpo | **A Dose Ruim** | 1 de fôlego (além do da arma), 1 ação | o resto azedo do tacho, jogado a até 2 casas: come a pele por 3 rodadas (sangra) e arde nos olhos, e ele golpeia pior no turno seguinte | dano 85%·85%·90%·90%·95%·100%; acerto +5·+5·+5·+5·+6·+6; sangra 35%·38%·40%·42%·45%·50% do dano por 3 rodadas; o outro golpeia pior, −1·−1·−1·−2·−2·−2 no turno seguinte | +6,8 · +5,4 · +8,2 · +9,5 (o duelo de espada) |
| o Encanto, a Guarda | **O Sinal de Amarra** | 3 de Mana (não volta na luta), 1 ação | um risco no ar e o nome da perna dele: quem a Firmeza não segura fica PRESO no lugar por um turno | acerto −1·+0·+1·+2·+3·+4; preso (turnos) 1 | +5,4 · +9,2 · +7,4 · +6,2 (o arco contra a espada que chega) |
| a Manha, a Faca | **A Areia nos Olhos** | nenhum fôlego (a outra mão é que faz), sem ação | um punhado do chão na cara dele: não gasta ação nem fôlego, mas cada inimigo só cai nela uma vez por luta. Se pega, ele golpeia pior no turno seguinte | dano 10%·10%·15%·15%·20%·20%; acerto +5·+6·+7·+7·+8·+8; o outro golpeia pior, −5·−6·−6·−7·−7·−8 no turno seguinte | +1,5 · +3,9 · +3,4 · +4,3 (o duelo de espada) |
| o Arcano, o Rito | **O Dardo de Mana** | 1 de Mana (não volta na luta), 1 ação | uma lasca de Mana, da ponta da mão, a até 5 casas: fere pouco, custa pouco e sai enquanto houver 1 de Mana | dado 1d4·1d4·1d4·1d4·1d6·1d6; acerto +2·+3·+4·+5·+5·+6 | +6,3 · +4,7 · +5,5 · +6,1 (o duelo de cajado) |
| a Fé, a Palavra | **O Ajoelha** | 2 de Mana (não volta na luta), 1 ação | uma palavra só, dita como no altar: não fere, e quem a Firmeza não segura dobra os joelhos e está no chão (do Mestre em diante, perde também 1 ação) | acerto +1·+2·+3·+4·+4·+5; tira (ações) 0·0·0·0·1·1 | +5,0 · +4,7 · +5,3 · +5,6 (o duelo de martelo) |
| o Verde, a Seiva | **O Cipó de Espinho** | 2 de Mana (não volta na luta), 1 ação | o cipó sai da manga, morde e puxa: fere, sangra por 3 rodadas e traz o inimigo uma casa | dado 1d3·1d3·1d4·1d4·1d4·1d4; acerto +2·+2·+3·+3·+4·+4; sangra 22%·25%·28%·30%·32%·35% do dano por 3 rodadas; puxa (casas) 1 | +3,5 · +5,7 · +10,3 · +10,1 (o duelo de cajado) |
| o Pacto, o Preço | **A Cobrança** | 2 de Mana (não volta na luta) e 5% do PV, 1 ação | quem o acertou deve: só vai em quem o acertou por último, custa Mana e um pouco do próprio sangue, e vai contra a Firmeza, não contra a Defesa | dado 1d4·1d4·1d4·1d6·1d6·1d6; acerto +0·+1·+2·+2·+3·+4 | +4,5 · +3,4 · +4,3 · +10,2 (o duelo de cajado) |
| o Fio, a Lâmina | **A Faca na Costela** | 1 de fôlego (além do da arma), 1 ação | por dentro da guarda, na junta da couraça: a armadura melhor que a adaga protege menos | dano 125%·125%·130%·130%·135%·140%; acerto +5·+6·+6·+6·+7·+7; a armadura melhor que a arma vale só 55%·55%·45%·40%·33%·33% | +5,1 · +5,8 · +7,8 · +6,3 (a adaga contra a armadura uma acima) |
| o Tiro, o Passo | **As Duas Setas** | 2 de fôlego (além do da arma), 1 ação | duas setas na mesma puxada, cada uma mais fraca que o tiro inteiro (caiu o primeiro alvo, a outra vai no seguinte) | dano 75%·76%·78%·80%·82%·85%; golpes 2; acerto −1·−1·+0·+0·+1·+1 | +7,5 · +6,5 · +7,3 · +6,2 (o duelo de arco) |
| o Tiro, o Caçador | **O Virote que Joga** | 1 de fôlego (além do da arma), 1 ação | o virote pesado bate como coice: joga para trás e vai desequilibrando | dano 110%·110%·115%·115%·120%·125%; acerto +3·+3·+4·+4·+4·+5; carga de pernas 3·4·4·5·6·7; afasta (casas) 1 | +4,2 · +5,8 · +8,4 · +12,6 (a besta contra a espada que chega) |
| o Peso, o Tranco | **A Ombrada** | 1 de fôlego (além do da arma), 1 ação | o escudo na frente e o corpo atrás: empurra uma casa e vai deixando o outro tonto (só com o escudo no braço) | dano 120%·125%·125%·130%·130%·135%; acerto +5·+6·+6·+6·+7·+7; carga de cabeça 5·5·6·7·8·9; afasta (casas) 1 | +1,7 · +7,3 · +9,3 · +8,8 (o duelo de espada) |
| punho | **O Agarrão** | 1 de fôlego (além do da arma), 1 ação | abraça, trava e torce: ele não sai do lugar no turno seguinte e vai perdendo o pé | dano 100%·105%·105%·110%·112%·120%; acerto +2·+2·+3·+3·+4·+4; carga de pernas 6·7·8·9·9·11; preso (turnos) 1 | +8,6 · +8,0 · +9,7 · +12,8 (o duelo de mãos, sem armadura) |
| punho | **A Cabeçada** | 1 de fôlego (além do da arma), 1 ação | testa na testa: enche a carga de cabeça até ele ficar tonto e perder o turno | dano 105%·105%·105%·108%·112%·120%; acerto +1·+2·+2·+2·+3·+4; carga de cabeça 3·3·4·4·4·4 | +4,3 · +6,7 · +9,5 · +7,5 (o duelo de mãos, sem armadura) |

42.5 **As miudezas que valem para todas.**

- **O nome diz onde bate.** O Tiro na Perna fere a perna, a Pancada no Elmo fere a cabeça. A peça que protege continua a que o dado achou: mirar na cabeça de quem não tem elmo não multiplica o golpe (quem luta sem elmo guarda a cabeça primeiro).
- **"O outro golpeia pior"** tira do acerto dele no turno seguinte, e só nele (a areia, o ácido, o braço dormente, a voz). Pesa no golpe, no tiro, no lance da Arte e no feitiço que voa. Duas não somam: vale a pior.
- **"A armadura melhor que a arma vale só tanto"** é a lei do Golpe de Quebra: não soma com ele, vale a mais forte.
- **A Areia nos Olhos** pega cada inimigo uma vez por luta, pegue ou não. É da mão livre: nada da arma que está na outra vai junto nem se gasta (o efeito da peça, o veneno na lâmina, o fio), a besta continua carregada, e o primeiro golpe da luta ainda está por vir. **A Cobrança** nunca mata quem a faz: deixa 1 de PV. **O Berro de Feira** e a Areia não gastam ação, mas são a técnica do turno.
- **Na besta**, que dá um tiro e recarrega, a técnica do turno pesa em quase todo tiro, e não num de dois ou três. Por isso o Tiro Firme, a Flecha de Brasa e a Veia da Pedra, nela, somam **a metade**: no acerto, no que ferem a mais e no fogo (e a trança de fôlego que leva uma delas, também; a linha da luta o diz). O Virote que Joga, que é dela, vai inteiro.
- **Preso** pela técnica não anda nem recua; bate em quem está ao alcance. Solta-se no fim do turno dele.
- **A ordem:** `Nome: fazer TÉCNICA [em ALVO] [sempre]`, com ou sem acento, e um pedaço do nome basta se só uma das dele o tem (entre a técnica que ele aprendeu e o gesto da arma, vale a técnica: `fazer passo` é o Passo Fantasma de quem o sabe). **O nome inteiro é sempre da técnica**; a primeira palavra sozinha é da habilidade única da classe, quando ela começa igual (`fazer correia no pé` e `fazer correia`). O que não pode é recusado antes do dado, com a frase.

42.6 **As nove Artes pequenas que subiram.** Eram a escolha que não mudava nada: valiam de 0 a 5 pontos de vitória, e duas ou três graduações delas eram iguais à de baixo. Subiram para a mesma conta das novas. O Tiro Andando, a Guarda de Ponta e a Pele de Ferro já rendiam, e ficam como estavam. Quem já tem uma das nove, no mundo de hoje, sente a subida no mesmo dia: o jogador, o rival e o bando. A tabela da 29.11 já traz as nove como são hoje: o Corte de Brasa, o Passo Fantasma, o Arco de Aço, a Estocada Longa, o Gancho, o Giro do Malho, o Empurrão, o Tiro Firme e a Flecha de Brasa.

42.7 **O lance do berço.** Dez das 33 builds nasciam com técnicas que trabalham sozinhas ou que só servem depois da ferida, e na primeira parada não tinham o que mandar. Cada uma ganhou uma técnica a mais, no Iniciante, na terceira vaga (de quatro): Tocaia (o Bote da Tocaia); Alabarda da Ronda (a Varrida); Mão que Fecha (o Dedo no Nervo); Voz da Torre (o Dardo de Mana); Riscador da Torre (o Sinal de Amarra); Erva Ruim (a Cobrança); Mão de Folha (o Cipó de Espinho); Faca e Frasco (a Dose Ruim); Foice Curta (o Dedo no Nervo); Duelista de Taverna (a Areia nos Olhos). As outras 23 nascem como antes. A oferta inteira (`cria.py ofertas`) diz, ao lado de cada técnica, o que a ordem faz, com os números; a MESA da criação o diz em duas ou três palavras, na primeira vez que a técnica aparece (ela cabe em 13.000 bytes, para se ler no celular). E as 33 têm pelo menos três ordens próprias na primeira parada. Na 27.1, onde se lê "duas técnicas de luta", ler "duas técnicas de luta (em dez builds, três)".

42.8 **Quem ensina.** No mundo, o mestre de ofício ou de tradição com a mão 5 ou mais tem a técnica do ramo dele; e cada uma das 19 tem pelo menos duas pessoas que a ensinam, em lugares diferentes quando há (as de melhor mão; na besta, os arqueiros também; nas mãos nuas e na Ombrada, quem vive da luta). O ensino é o de sempre (29.7: `habilidade.py ensina QUEM CHAVE`): de graça a quem ele estima, por bloco aos outros. A linha "Ensinam aqui" da MESA diz quem é, quanto cobra e, em poucas palavras, o que a técnica faz (até três pessoas: primeiro o que serve à arma dele, e entre iguais quem ensina de graça, depois o mais barato; a técnica que outro ali ensina por menos não se repete); a dos ofícios e das tradições aparece também a quem não tem a mão deles (aprende-se até o Adepto sem ela), a Ombrada a quem leva escudo, e as das mãos nuas a quem não leva arma. As duas das mãos nuas nascem também do estalo. No save que já existe, isso entra uma vez só (`novas.efeitos_entrada`, o marco `entrada/novas`), sem dado e sem prata. **As de antes também** (`mestres.py`, a entrada `entrada/mestres`): cada técnica cuja tela diz "de um mestre" tem no mundo quem a ensine, duas pessoas quando há mão para isso, em lugares diferentes, e cada pessoa ganha no máximo uma; as 24 Artes das armas têm uma pessoa só cada (39.1); eram 37 de 53 sem mestre que bastasse. As apelonas continuam sem mestre. (CT20)

42.9 **Os outros também as usam.** A gente do mundo, o rival e o bando soltam as técnicas novas pela regra curta das Artes: quem lança feitiço guarda a Mana para ele, ninguém prende quem já está preso nem derruba quem já caiu, e quem luta de adaga guarda a Veia da Pedra e a Faca na Costela para a armadura melhor que a arma dele (contra a igual, o fôlego a mais não se paga). Os gestos, a Guarda Fechada e a Hora Certa são só de quem o jogador comanda. A luta em que ninguém faz um gesto é a de antes, dado por dado.

42.10 **O que o banco mediu.** Cada técnica, sozinha, dá de 1,5 a 12,8 pontos de vitória entre iguais, do Iniciante ao Perito (1.500 lutas por casa, ±1,3 no duelo e ±1,8 nas outras cenas); no Iniciante, que é como ela chega a alguém, de 1,5 a 8,6. Quem usa os gestos com juízo na masmorra e na caça vence tanto quanto quem só bate: em oito cenas de 1.200 lutas, de 2 pontos a menos a meio ponto a mais. Nas 33 builds, contra um guarda e contra dois ladrões, a parada do jogador tem em média 9,1 ordens possíveis, das quais 3,0 pesam diferente uma da outra no que tiram, no que levam ou no que abrem (60 ensaios de cada ordem, na mesma parada); em 69% das paradas há três ou mais.

## 43. A bancada inteira (a equipe do Dia 310)

O que os quatro ofícios (a forja, o couro, a alquimia, o encanto) e a panela ganham em cima do que já havia. Quem não usa nada disto não sente nada: a mesma luta, com a mesma semente, sai igual golpe por golpe.

43.1 **A botica nova.** Dez receitas a mais, do Comum ao Raro. A leva é a de sempre (12.2): 1, 3 e 9 blocos pesados, 2 doses (ou 2 frascos), a matéria na categoria da leva, a queda por pouco para a categoria de baixo. A dose Comum vale 6 de prata, vezes 6 por categoria. Do Épico para cima só a de beber existe, como elixir.

| Receita | Leva | O que faz (Comum · Incomum · Rara) |
| --- | --- | --- |
| poção de fôlego | 3 de erva, 2 de osso | devolve 6 · 9 · 12 de fôlego. Só na luta |
| poção de cinza | 4 de madeira, 1 de carvão | o fogo fere 25% · 35% · 50% menos |
| poção de sapo | 2 de peçonha, 2 de erva | o veneno pesa 25% · 35% · 50% menos |
| poção de coruja | 4 de osso, 2 de erva | o escuro não pesa na luta |
| óleo de brasa | 3 de madeira, 2 de osso, 1 de carvão | na arma: os primeiros 3 · 4 · 5 golpes que ferem pegam fogo (15% do golpe por rodada, 3 rodadas) |
| óleo de fera | 2 de couro, 4 de osso | na arma: os primeiros 3 · 4 · 5 golpes em bicho ferem 20% · 25% · 30% a mais |
| frasco de fogo | 4 de madeira, 1 de carvão | 1d6 em todos da casa, e queima |
| frasco de ácido | 3 de peçonha, 2 de osso | 1d4 em todos da casa, gasta 1 · 2 · 3 da armadura do tronco, e deixa exposto (+50% no dano que leva) até o fim da rodada |
| frasco de visgo | 2 de madeira, 4 de osso | prende todos da casa por 2 turnos (1, o grande e o chefe dos bichos) |
| frasco de fumo | 2 de erva, 2 de madeira | cega todos da casa por 1 · 2 · 2 turnos: erram mais, não acertam em cheio, e não dão golpe livre em quem sai |

- **A cinza, o sapo e a coruja** valem até o fim da luta. Bebidas antes dela (`alquimia.py beber cinza`), valem 2 blocos; a mais fraca por cima da mais forte se recusa. As quatro gastam a dose do dia, como as outras poções (12.4).
- **A cinza vale contra todo fogo:** o feitiço, o sopro do dragão, o corpo que arde e a queimadura dele, o frasco, o óleo de brasa, a arma acesa. O bafo da serpe e o do verme do brejo não são fogo nem veneno: nenhuma das duas os segura. **O sapo, contra todo veneno:** a presa, a lâmina, o espinho, o enxame. A mesa da luta só as oferece depois que o fogo ou o veneno do outro lado se mostrou: o feitiço que o mago inimigo sabe e ainda não lançou é SÓ O MESTRE.
- **O óleo** passa-se antes da luta: `alquimia.py oleo brasa|fera [na ARMA] [CATEGORIA]`. A arma leva UM banho só: o óleo tira o veneno, e o veneno tira o óleo. Seca em um dia, ou com os golpes que rende, ou no fim da luta em que se usou. Na arma de categoria acima da dose, rende um terço por degrau. O óleo não é crime; o veneno de lâmina segue sendo (12.5).
- **O frasco** é a ordem `atirar fogo em NOME` ou `atirar fogo casa N`: 1 ação, um por turno, a até 4 casas. **Pega todos da casa, amigo ou inimigo, até 4** (com mais gente ali, o alvo dito e mais três, à sorte). O dado: 2d20 + a melhor mão de quem atira (a de arma ou a de alquimia) + metade do bônus de Agilidade + o bônus da categoria do frasco, contra a Defesa sem escudo e sem arma. O fumo não erra. Ninguém atira aos próprios pés, nem numa casa longe de toda a gente (a ordem é recusada antes do dado). Quem o jogador não comanda também atira o que leva, e o frasco gasto sai da carga dele.

43.2 **A pedra de feitiço** (`encanto.py pedra FEITIÇO CATEGORIA [conta] [com=QUEM_SABE] [blocos=N]`). O feitiço solto numa pedra, que qualquer um usa uma vez: na luta, `usar pedra de seta em NOME`. Ela solta o feitiço e se parte.

| Feitiço | A menor categoria | Quantas saem | Preço de cada (na menor) |
| --- | --- | --- | --- |
| seta, escudo, prender, medo, bênção | Comum | 2 | 6 |
| lança-de-fogo, bola-de-fogo, guarda | Incomum | 1 | 72 |
| raio | Rara | 1 | 432 |

- Pede mesa de runas, o feitiço sabido (ou `com=` quem o sabe, ali ao lado), 4 de osso e 2 de erva da categoria, e os blocos da obra (1, 3, 9). O teste é o da gravação (12.7). Por pouco, sai uma categoria abaixo; se o feitiço não cabe nela, racha e se perde. Vai do Comum ao Raro. A cura não se guarda em pedra.
- **Na luta, só duas estão à mão** (as melhores, uma de cada antes de repetir); as outras ficam no fundo da bolsa. A mão da pedra é a dela: conta como grau 1, 2 ou 3 de quem gravou, pela categoria.

43.3 **O fogo brando ou alto** (`fogo=brando`, `fogo=alto`, ao abrir a leva ou a pedra). Brando: metade a mais dos blocos, +4 no teste. Alto: um terço a menos, −4. Nunca muda quantas doses saem. Com 1 bloco só, o alto não existe. A conta mostra os dois antes de abrir. Dito numa obra que não o tem (a forja, o foco, a gravação), a ordem se recusa.

43.4 **O elixir de sangue** (só do Épico para cima: 4 de osso, 2 de erva e um núcleo; rende UM). É treino engolido: 480, 1.440 ou 4.320 (Épico, Único, Lendário) num atributo à escolha: `alquimia.py beber ID atributo=Força`. **Um de cada categoria na vida**, e nunca acima de 100, que é o teto do treino. O corpo rola o Vigor contra 24, 30 ou 36: se recusa, entra a metade, e vêm 8 de cansaço e a perda de 30% do PV. Sem dizer o atributo, a ordem mostra a chance e não gasta nada. Quem já teve as doses do dia (12.4) é recusado, e o elixir fica para amanhã. A leva Épica que falha por pouco coalha: não há elixir de sangue Raro.

43.5 **A peça que cresce com o dono (o laço).** A arma, o escudo, a armadura ou o foco usado em luta de verdade ganha pontos pela dureza dela: 0, 1, 2, 3, 4 (a dureza 1, menos de 10% de perder, não dá nada). A arma e o foco contam se foram usados; o que se veste, se esteve na luta; a peça que quebrou nela não ganha. Quem fugiu, se rendeu ou morreu não ganha. **Cada pessoa tem laço com duas peças**, as primeiras que lutam com ela (a arma, o foco, a armadura, o escudo, nesta ordem). `bancada.py larga ITEM` abre a vaga, e os pontos se perdem: a vaga é da próxima que lutar com ela e que ela ainda não largou (a largada só volta se não houver outra). A MESA avisa quando uma peça fora de uso segura a vaga. O laço é da pessoa com a peça: outro dono recomeça do zero.

| Grau | Pontos | E ainda | O que muda |
| --- | --- | --- | --- |
| 1, conhece a mão | 5 | | assenta em quem a usa como se fosse sob medida: pede 10 a menos do atributo, e a arma acerta 1 a mais, o escudo guarda 1 a mais, a armadura protege um décimo a mais, o foco lança com 1 a mais. E a peça aceita um nome (`oficio.py batiza ITEM "Nome"`) |
| 2, tem vontade própria | 15 | uma vitória de dureza 3 com ela | um efeito por escolher, uma casa acima do teto dela (`oficio.py efeito ITEM`) |
| 3, cresce com o dono | 40 | uma vitória de dureza 4 com ela | aceita o REFORÇO |

- **O reforço** (`oficio.py forjar PEÇA CATEGORIA reforca=ITEM`; o foco, também `encanto.py fazer foco FORMA CATEGORIA reforca=ITEM`): a matéria, os blocos e o dado são os da obra nova da mesma peça. Sai acima dela: a peça sobe, volta para onde estava em uso e guarda o nome, a história, os efeitos, os encantos, o sob medida e o efeito que faltava escolher. Sai igual ou abaixo: a velha fica como estava, e a matéria se gasta. **A categoria nunca sobe de graça.** A família, o material e o que ela cobre têm de ser os mesmos (o capuz não vira cota).
- A peça reforçada volta ao grau 2, com 15 pontos: para subir outra vez, é preciso lutar outra vez. A que chega a Épica ocupa lugar na sintonia (2.9), como toda outra.
- **O assento é da pessoa, e não da peça:** na mão de outro, e na loja, ela serve e vale o mesmo que antes (a que a oficina cortou, 2.8, é que rende e vale uma categoria a menos). Sobre a que já foi cortada para ele, soma um grau, até o quarto. Quem larga o laço perde o assento; o nome e o efeito ficam na peça, e o laço refeito com ela não dá o efeito outra vez.

43.6 **A receita própria** (`oficio.py batiza ITEM|BEM "Nome"`). A obra que saiu da mão dele e ganha nome vira receita: as próximas iguais (a mesma família, o mesmo material, a mesma forma de foco, o amuleto, a mesma poção, a mesma pedra) saem melhores. Com 1, 3 e 8 obras feitas: +1, +2 e +3 de prumo na forja e no couro (só mexe nos efeitos, 7.14), ou no teste da leva, da pedra, do foco e do amuleto. A conta e o dado levam a mesma parcela ("a sua receita").
- As vagas, pela maior mão de ofício: Iniciante 1, Treinado 2, Mestre 3, Lendário 4. `batiza esquece "Nome"` abre a vaga, e a conta das obras se perde.
- **Na 5ª obra a receita corre o mundo:** a notícia sai com o nome dela, e pode chegar encomenda por ela (43.7, "A peça com o seu nome"), mesmo sem fama. Do foco, do veneno de lâmina e do elixir de sangue a fama corre, mas ninguém os encomenda. As quatro primeiras receitas que correm dão +2 de fama cada; as outras, só a notícia. Uma vez na vida por obra: esquecer e batizar de novo não paga outra vez.

43.7 **A encomenda com história.** Alguém com nome pede a mão do personagem por um motivo que o mundo já guarda. Chega pela caixa a quem tem mão de Iniciante num dos quatro ofícios: a primeira, 3 a 7 dias depois do nascimento (ou da entrada), ou assim que a mão chega a Iniciante; as outras, 9 a 18 dias depois do desfecho da anterior (dá uma a cada 3 ou 4 semanas). Uma aberta por vez. A quem está na estrada, no ermo ou na descida o pedido não chega: espera a volta. Quem pede mora onde ele está, ou a até três estradas (vale o motivo mais perto), e a entrega é na mão de quem pediu, onde a pessoa mora. Quem guarda mágoa dele não pede; e o doente, o filho ou o aprendiz por quem se pede vivem no mesmo lugar que quem pede.
- **A resposta** (5 dias; calar é não): aceita pela prata · faz de graça, e a pessoa fica devendo · diz não. Quem não pode pagar nem a metade só pede de graça. A criança também pede, pelo doente de casa, dos 7 anos para cima (na conta dos humanos): sempre de graça, e o pedido diz que é uma criança.
- **O que se pede** cabe na mão de quem ouve: o ofício de maior maestria; a arma na família de quem vai usar; a pedra de um feitiço que ele sabe (ou um amuleto). A categoria é a maior em que a mão dele, descansada, acerta pelo menos metade das vezes (até a metade da maestria, e no máximo Rara), se a bolsa de quem pede a paga. Já no pedido, a MESA escreve a ordem que faz a obra, com a chance de hoje e a matéria que falta.
- **A paga** sai da bolsa de quem pede, e nunca passa de 60% dela: 70% do valor pela peça (a loja paga de 40% a 60%), 90% pela poção, pelo frasco e pela pedra (a loja, de 60% a 80%). Se a bolsa encolheu até a entrega, paga o que tem, e a frase diz.
- **A entrega** (`oficio.py entrega [ITEM|BEM]`; sem dizer qual, vai a que ele tem e serve): obra nova, da mão dele, da categoria pedida ou melhor. O prazo: 14 dias depois do último dia da resposta (o remédio, 5). Dá +1 de fama, e a pessoa lembra (+1 se pagou, +3 se foi de graça). Aceitar e não entregar: −2 na memória dela, e a história acontece sem a obra.
- **O desfecho** cai dias depois, com o dado do mundo, e corre como notícia: chega à MESA um dia depois por estrada de distância. Cada categoria acima da pedida soma 15 pontos à chance (menos na vingança, em que quem decide é a conta da luta). O desfecho bom dá +1 de fama a quem fez a obra; na do luto e na do nome, +2; na da chave, nada.

| A história | Quem pede, e por quê | Bom com a obra | Sem ela | O que fica no mundo |
| --- | --- | --- | --- | --- |
| A lâmina da conta velha | quem guarda uma ofensa funda de alguém vivo | a conta da luta dos dois, com a arma na mão (a obra que não é arma soma 10 pontos) | a mesma, sem a obra | um dos dois morre. Quem vence com a obra lembra (+3); a casa do morto sabe de quem é a peça (−3). Se perde, a peça anda na mão do outro, que também lembra (−3) |
| A guarda sem escudo | a capitania de um lugar com ameaça de pé | 55% | 25% | a ameaça recua um passo |
| O filho que vai | quem tem filho ou aprendiz de 14 a 30 anos, na conta dos humanos (o elfo de 80 conta 16) | 90% | 70% | bom: com a obra, os dois lhe devem a vida (+4). Mau: quem foi morre na estrada |
| A febre de casa (só a alquimia) | quem tem um dos seus de cama | 95% | 55% | bom: com o remédio, os dois lhe devem a vida (+4). Mau: o doente morre |
| O nome do morto | quem perdeu alguém | 65% | | bom: a peça à vista de quem entra, e a memória (+3). Mau: ela volta com metade da durabilidade |
| A chave perdida (a forja e a alquimia) | um ladino, que mente | 70% | | a casa de alguém é aberta: 25% da bolsa, até 150. Em 35% das vezes a guarda acha a peça e conhece a mão: −2 de fama, e a memória da capitania e da vítima |
| A peça com o seu nome | um aventureiro; pede 10 de fama, ou uma receita que já corre o mundo | 60% | | bom: a fama corre, e a memória (+2). Mau: a peça vai a uma mesa de dados |

- Quem disse não e viu a pessoa morrer fica com a memória da recusa (−3); quem aceitou e faltou, com a da obra que não chegou.
- **A mentira da chave:** quem tem 60 de Empatia ou de Percepção a lê no pedido, antes de aceitar. Os outros, não; o SÓ O MESTRE sabe sempre.
- Se quem pediu morre antes da entrega, a encomenda acaba, e a obra fica com ele. O desfecho espera quem está na estrada com o personagem: ninguém morre em casa andando ao lado dele.
- Se o personagem morre, o pedido sai da caixa (o herdeiro não responde por ele), o que ele aceitou e não entregou não chega, e a obra entregue segue o caminho dela: a notícia corre do mesmo jeito.

43.8 **O prato do dia** (`ato.py comer PRATO`; um por pessoa e por dia, com a matéria da bolsa; no ermo, +1 de lenha). É uma refeição (fome −3) que ainda ajuda até o fim da alvorada seguinte. Não se guarda e não se vende.

| Prato | Leva | O que faz |
| --- | --- | --- |
| caldo | 1 de comida, 1 de osso | −2 de cansaço, na hora |
| chá (não mata a fome) | 2 de erva | −2 de sono, na hora |
| assado | 2 de comida, 1 de lenha, 1 de sal | +2 de fôlego em toda luta do dia |
| ensopado | 1 de comida, 1 de erva | a noite de sono cura uma vez e meia |
| pão | 2 de comida, 1 de sal | a fome não sobe por 12 blocos |
| bucho | 1 de comida, 1 de peçonha | o veneno fere 25% menos na luta |
| azul | 1 de comida, 1 de erva, 1 de osso | +10% da Mana, na hora |
| mesa | 5 de comida, 1 de sal, 2 de lenha | chama até 5 pessoas do lugar: cada uma lembra (+1), uma vez a cada 10 dias |

- O prato que hoje não faria nada (o caldo sem cansaço, o azul com a Mana cheia) é recusado antes de gastar, e não aparece na MESA. A palavra que não é prato também: `ato.py comer`, sem mais nada, segue sendo a refeição do lugar.

43.9 **A MESA.** "O que é seu" traz, uma linha de cada e só quando há: as peças que crescem, com o que falta a cada uma; as receitas próprias (no ermo, não); e **a bancada de agora**: o que a matéria que ele leva já dá na bancada daquele lugar, na maior categoria em que a mão acerta pelo menos metade das vezes, com a chance (a mesma do dado) e a ordem pronta. As que não couberam, uma por linha: `python3 bancada.py agora` (toda leva, toda pedra que ele sabe gravar, o amuleto, o foco, a arma da mão dele, o escudo, o elmo e o gibão; as outras peças seguem no `oficio.py pede`). O `oficio.py pede` fecha com **a prata**: quanto custa comprar ali o que falta e quanto a loja paga pela peça hoje; o `mercado.py preco ITEM` diz o mesmo de uma peça já feita. A encomenda aberta, o que se espera dela e o que ela fez vêm em "Encomendas".

43.10 **A loja.** As boticas vendem as novas até a categoria que fazem para o povo (a de vila a Comum, a de cidade a Incomum, o laboratório a Rara; no mundo novo do `gera.py`, a prateleira nasce também com uma de cada da categoria de cima, como a das poções velhas); a pedra se compra na vila e na cidade até a Incomum, na capital até a Rara, no posto a Comum, e na aldeia nenhuma. O povo gasta um pouco de cada, e a prateleira volta a encher. A venda segue a regra dos bens (8.2). Na MESA do mercado, todas elas vêm numa linha só, por categoria: quantas há, o preço de uma e o que a loja paga; das que a bolsa de hoje não paga, só quantas são, e de quanto a quanto.

43.11 **Não é mina** (o banco `BA14`, e 30 dias jogados por um robô que só vive de obra nova e de encomenda, em três mundos).
- A encomenda, com a mão no topo, paga além da matéria, por dia: a forja 0,8 (até 1,8 no melhor lugar), o couro 1,0 (até 1,7), a alquimia 0,2 (até 0,5), o encanto 0,4 (até 0,7). O jornal do aprendiz paga 6 por dia.
- O robô, do quinto dia em diante, por dia (encomenda mais venda, menos a matéria; 36 partidas, a média e os extremos): a forja 0,6 (de −1,2 a 3,0), o couro 1,1 (de 0,0 a 2,7), a alquimia −0,1 (de −1,6 a 0,5), o encanto 0,4 (de −1,0 a 1,3). Com a receita própria já no topo, o mesmo: 0,7, −0,2 e −1,1 na forja, na alquimia e no encanto. Nos cinco primeiros dias, a mão de Iniciante faz até 2,4, a de Treinado até 18,4 e a de Mestre até 31,6, na forja: é o balcão novo de sempre (8.8). A meta da casa é 12 e 4 por dia para o Iniciante, 27 para o Treinado e 36 para o Mestre.
- **A poção e a pedra encomendadas** só se pagam, na média, a quem acerta três em quatro: com a mão mais curta, elas rendem fama, amigo e história, e não prata. A chance e a matéria vão no pedido, antes da resposta.
- Comprada na loja e vendida à loja, nenhuma leva nova paga a matéria: 8 de base entram, 12 saem, e a loja paga de 60% a 80%.

43.12 **Na luta** (pontos de vitória a mais num duelo de iguais, nível 5 com a Comum e nível 50 com a Rara; 1.500 lutas cada; a do ácido é da conferência, já com o conserto dele, e as outras são de quem propôs): pedra de seta +3,8 e +6,7 · de escudo +2,8 e +6,5 · de medo +3,9 e +7,5 · de lança-de-fogo +11,5 (a Rara) · de raio +8,2 (a Rara) · frasco de fogo +4,2 e +5,9 · de ácido +2,0 e +6,7 · óleo de brasa +7,1 e +7,5 · fôlego +5,8 e +4,5 · o assado +4,6 e +1,1. Tudo junto (cura, 2 frascos, 2 pedras, brasa e assado, contra quem não leva nada): +24,6 e +27,8. A régua: 5 é fraco, 10 normal, 20 forte, 40 apelão. O freio, se um dia pesar, é um número: `PEDRA_LUTA`, de 2 para 1.

43.13 **A entrada** (SÓ O MESTRE, uma vez): vem dentro do `python3 etapa310.py entrada`, ou sozinha com `python3 bancada.py entrada`. Põe as novas nas lojas e o marco `entrada/bancada`; a prata do mundo não muda; a segunda vez recusa. O mundo do `gera.py` já nasce com ela. No save sem o marco, a encomenda não chega e a loja não tem as novas; o resto vale.

## 44. A porta: o primeiro dia, e quem bate (a etapa do Dia 310)

O dia seguinte ao nascimento era vazio: o fio ficava parado noutra vila, 14 quadros de 16 não tinham missão, seis lugares não tinham mato ao lado, a loja de vila não tinha uma moeda, a cama da casa da mãe se pagava, o jornal gastava o bloco e pagava zero, e só quem forja era procurado por alguém. A porta cura isso. Ela não dá força a ninguém: põe gente, pedido, mato e prata ao alcance de quem nasce, e continua batendo depois.

### 44.1 O fio na primeira cena

Quem nasce num mundo com o fio (34) tem, no próprio dia, **um pedido na caixa**: alguém do lugar onde ele nasceu olha e reconhece alguma coisa (as mãos no martelo, a voz na reza, o jeito de ler um rastro, o nome: conforme o berço). A pergunta já está aberta no turno.

- **a) ouve:** gasta 1 bloco e abre a primeira camada do fio, pela porta de sempre (`fio.py investigar`).
- **b) outro dia:** a pessoa espera, sem mágoa, e o relógio do inimigo anda 1. **Calar o pedido por 4 dias vale isto.**
- **c) manda calar:** o relógio anda 1, a opinião dela cai 1, e abaixo de zero ela não conta. Desfeita a mágoa (um presente, um favor), conta.
- **Se quem lembra mora noutra vila,** a história passa a alguém dali, que a ouviu dele há muitos anos; ao contar, diz de quem veio ("ouviu de Selma, em Ponte da Cruz"), e só diz "antes de você nascer" se quem conta e quem contou são pelo menos 8 anos mais velhos que o personagem. Quem conta nunca é o inimigo do fio, e só é da casa do personagem se não houver mais ninguém no lugar.
- **O que a rua conta.** Todo passo do relógio do inimigo, este e os que vierem, deixa um sinal onde o personagem mora: "um homem de fora perguntou por Fulano na taverna, e pagou a bebida de quem respondeu". Sem número e sem o nome de quem manda. O sinal piora com o passo.

### 44.2 O quadro de perto

- **Onde o personagem está, e em todo lugar de povo a até um dia de estrada aberta (6 blocos), o quadro tem sempre pelo menos uma missão que ele alcança:** no mato a até 2 blocos, ou na estrada da vila vizinha. Se a que havia venceu ou foi feita, outra aparece na virada; e, quando ele chega de viagem a outro lugar, o quadro de lá já tem a dele. Ela tem prazo de 8 a 14 dias, **não ocupa vaga do quadro** (23) e os rivais não a tomam. A que ele tomou vale por ela durante 3 dias; se ainda não a fez (o bicho não aparece, o bando é grande demais), o quadro põe outra, de outra coisa, até duas tomadas no mesmo lugar. Duas seguidas no mesmo lugar não pedem a mesma coisa, nem vêm da mesma pessoa, se há outra com bolsa.
- **A caça** (de 1 a 4 cabeças: corça, ratazana, javali, lobo, surucucu, urso) só é oferecida se ele, **descansado, de dia, com as peças de agora, só atacando e indo atrás do sangue**, derruba o menor bando dela em pelo menos **70 de 100** encontros e morre em no máximo **10**; e o pedido inteiro, contados os encontros em que a fera escapa, não o mata em mais de **12** (o número de cabeças encolhe até caber). Não é conta de cabeça: são 200 encontros corridos no mesmo motor da luta, com um dado à parte. Neles a fera achada pelo rastro perde o primeiro turno, como na caça de verdade; a que foge ferida é seguida na hora, com a chance que ele tem no `caca.py sangue`; e ele luta como quem o jogador comanda (não foge nem se rende sozinho) com a ordem mais simples: `atacar`, ou, em quem sabe um feitiço de ferir, lançá-lo sempre (`lancar seta sempre`; a mesa diz a ordem inteira a quem lança, que sem ela bate com a mão). **O quadro diz os dois números:** "contra uma, de dia, só atacando e indo atrás do sangue, você a derruba em 94 de 100 e morre em 3". **A que foge não conta para o pedido:** a corça foge ferida em perto de metade das brigas, e quem não vai atrás dela tem de rastrear outra. Ao tomar, a mesa diz isso, diz a conta contra o bando maior que pode aparecer (em quantos encontros cai ao menos uma, e em quantos ele morre), e lembra que se pode `caca.py deixar`. No escuro é pior; quem usa as suas habilidades, e não só `atacar`, costuma sair-se melhor.
- **Qual das duas.** Se o mato dá para caçar e para colher, a caça sai sempre a quem tem mão de caça, 85 vezes em 100 a quem só tem a da arma, 25 a quem tem mão de coleta, e 65 aos outros.
- **A colheita** (erva, madeira ou metal Comum): o que se entrega tem de ter saído do mato **pela mão dele, depois de tomada**. Comprar na loja e entregar não vale, e a mesa diz quanto ele já colheu.
- **A estrada.** A primeira missão dele num lugar é sempre do mato, se há mato que lhe sirva. Dali em diante, 35 vezes em 100, e sempre que o mato só daria a mesma coisa outra vez, o quadro quer que se **leve alguma coisa a quem mora na vila vizinha** (uma carta lacrada, a chave de um baú, meia colcha), a até 6 blocos de estrada aberta e que não seja das piores, de preferência entre gente da mesma família. O quadro diz quem confia a coisa e por quê, a quem ela vai, quantos blocos são e o perigo da estrada; a chegada diz que a pessoa já o viu. Entrega-se em mãos, onde a pessoa estiver (se ela veio passar o dia na vila de quem confiou, a tela o diz, e entrega-se ali mesmo), e **quem recebe paga, lá:** por bloco, 3 de prata na estrada tranquila, 4 na de assalto às vezes e 5 na perigosa, no mínimo 6. Ao tomar, a mesa lembra de sair de manhã: no escuro aparece mais coisa, e a luta é pior. A coisa não entra na carga, não se vende e só vale para quem a espera. Quem a confiou também lembra: +1 se chegou, −2 se não chegou. Se quem ia receber morre, a missão acaba, e a falta não é dele.
- **O que se tira do mato paga um pedido só.** A corça que pagou a missão de uma vila não paga a da vila vizinha, nem a de quem bateu à porta; e a erva entregue a um não conta para o outro. A mesa mostra o que ainda serve ("0 de 2"). O bicho morto na noite de guarda também já está pago.
- **A fama** de uma missão de perto é a de sempre (+1), e **para em 10**: lenha, corça e recado fazem o nome de quem começa, não o de quem já tem um. A paga, a experiência e a memória de quem pediu seguem, e a tela diz "sem fama". O nome grande vem das missões grandes: a masmorra (+5), o dono da frente (+8).
- **Paga quem tem a bolsa:** um morador com motivo e com prata (até 60% do que tem); sem ele, a loja; **sem prata no lugar, a paga é cama e comida por 2 a 6 dias, matéria do estoque (a do ofício dele, se o lugar tem de sobra) ou ensino** (blocos de treino numa arte que ele já começou, com quem é Treinado nela). O quadro diz qual.
- **A missão de um mato aparece no quadro das vilas encostadas nele,** e ali se toma: a que a capital pôs sobre o mato ao lado da aldeia, a aldeia mostra (até 2, "posta em Vale do Corvo").

### 44.3 O mato de perto (o arrabalde)

O lugar de povo sem mato nem masmorra ao lado ganha **um arrabalde a 1 bloco** (as Capoeiras, os Baldios, a Devesa, as Hortas Velhas, o Matagal, o Rossio), de perigo 1: de 12 a 14 corças, de 4 a 6 javalis, de 12 a 18 ratazanas, madeira e erva Comuns. É um quarto do que tem um ermo de verdade: sem lobo, sem urso, sem metal e sem matéria acima do Comum. O que se tira volta no passo de qualquer ermo (9). Quem já tinha mato não ganha outro.

### 44.4 A feira da semana

Cada lugar tem o seu dia de feira, **um por semana**. Se o caixa da loja está abaixo de **30% do que devia ter** (a prata por cabeça do 8), quem mora ali gasta nela até chegar lá: cada um dá, no máximo, **metade do que tem acima de 8 de prata** (o pão da semana). Nenhuma prata nasce: sai da bolsa de gente com nome. Se as bolsas não chegam, a loja fica com o que elas deram. Nenhuma loja passa mais de uma semana em zero, e a prata que o personagem tira dela volta em parte do bolso dos vizinhos, que ficam mais pobres por isso.

### 44.5 A casa de quem o criou

**Cama e prato não se pagam na casa do pai, da mãe ou de quem o ensinou,** se essa pessoa mora no lugar onde ele está, vive, e a opinião dela não é negativa. O prato sai do celeiro do lugar (celeiro vazio não dá prato), e a cama é a mesma cama paga de sempre. O mesmo vale para a **hospedagem ganha** (a paga de uma missão, ou do jornal), até o dia dito; em cada lugar, nunca mais de 14 dias à frente, e a que se ganha num lugar não apaga a de outro. A MESA diz isso no lugar do preço. Só vale para o personagem.

### 44.6 O jornal que não tem com que pagar

O `oficio.py jornal` olha o caixa **antes** de gastar o bloco:

- há prata: paga como sempre (7.12);
- não há, e ele não tem casa ali: cada bloco paga **1 a 2 dias de cama e comida** com quem responde pela oficina, e a tela diz com quem e até que dia;
- não há, e ele já come e dorme de graça ali (ou o celeiro está vazio): **recusa, e nada muda**; se a prata chega para um bloco e ele pediu dois, serve um, e o resto do dia fica livre (pediu mais blocos do que há serviço: também fica livre, e a tela diz).

### 44.7 A porta bate para todos

De tempos em tempos alguém com nome procura o personagem, **pelo que ele sabe fazer** (a mão, o berço, os atributos) e **por um motivo que já existe no mundo** (uma mágoa, um morto, um furto que aconteceu, um bicho contado no mato, uma frente que cresce). O pedido entra na caixa com a pergunta aberta.

- **Quando.** A primeira vez, de 2 a 4 dias depois do nascimento; as outras, **de 6 a 12 dias depois da última**. Conta junto com a encomenda com história da bancada: nunca há dois pedidos abertos, nem um a menos de 6 dias do outro. Se no dia marcado ninguém tem motivo, ou ele está fora na estrada, a porta bate no primeiro dia em que houver motivo e ele estiver em casa. Os quatro últimos motivos não se repetem, se houver outro.
- **Quem.** Gente viva do lugar, que não o detesta e que **não sabe fazer aquilo sozinha**: quem dá conta do que ronda a casa não chama guarda, quem mata a fera não paga por ela (o senhor paga), o curandeiro Treinado não chama outro para a febre, e o mago Treinado lê a marca da própria porta.
- **As respostas.** a) aceita, pela paga dita · b) aceita **sem cobrar**: a pessoa lembra 1 a mais · c) diz não: ela lembra (−1), e a coisa se resolve sem ele. Calar por 3 dias vale não. Antes de aceitar dá para pedir mais prazo ou mais paga, com o teste de fala de sempre (`fala.py caixa`); ganha, cada uma das duas muda uma vez só por pedido.
- **A chance está ao lado de aceitar,** e é a do dado. O número do teste é escolhido na hora do pedido para dar a ele **de 58% a 78%** no jeito em que ele é melhor (o número vai de 23 a 60): quem tem mão melhor é procurado para caso mais difícil, e mais bem pago (8% por ponto acima de 27). Com `calma` no fim do comando, um bloco a mais e +3; quem sabe um feitiço que serve soma +2.
- **A paga** sai da bolsa de quem pede (até 60% dela) quando está feito; sem prata, casa, matéria ou ensino. Fazer vale também fama +1, a memória de quem pediu (+3) e a experiência de uma missão Comum.
- **Aceitar e faltar** é pior que dizer não: −2. Quem tentou até o fim e não conseguiu não faltou: +1. `porta.py larga` é faltar; não se larga quem já está na estrada com ele, nem quem já chegou.
- **A pergunta anda com o pedido.** Negociada a paga ou o prazo, a pergunta aberta ao jogador diz os novos; o pedido que venceu, ou que se resolveu por outra porta, sai das perguntas.
- **A Brecha** (a única do mercador; `caixa.py brecha`) serve para dizer não sem a mágoa, e para calar o fio sem mágoa e sem dar tempo ao inimigo. Aceitar e ouvir não têm custo de que fugir: a recusa vem antes do dado.
- **Se quem pediu se muda ou morre** antes do fim, o pedido se solta, sem culpa. O mesmo se quem se muda é a outra pessoa da história: quem tem a febre, quem deve, ou quem ficou com o objeto.
- **Se o personagem morre** com um pedido aberto, a história acaba sem ele, pelo dado do mundo, e ninguém o culpa; as missões de perto postas para a mão dele saem do quadro. Quem joga depois (o herdeiro ou um estranho) começa sem nada disso.
- **Se ele não faz, acontece.** O dado do mundo decide, e a rua conta com nome de gente. Em cinco motivos (o mau-olhado, a casa, a marca, o objeto e a dívida), **falhar no teste não encerra a história**: um ou dois dias depois a coisa acaba como acabaria sem ele.

| Quem procura, e por quê | O que se faz | Se ninguém faz |
| --- | --- | --- |
| **a noite de guarda:** o que ronda a casa (bicho contado no mato, ou salteador da estrada) | `porta.py faz`, de noite: uma luta de verdade no quintal, à luz do fogo, sozinho ou com quem pediu ao lado. A mesa diz antes, só atacando, em quantas ele vence (75 de 100 ou mais) e em quantas morre (até 10). O que morre sai da contagem do mato, e a carcaça é dele | a casa paga: um terço da prata de quem pediu (o salteador), ou de 20 a 60 de comida do celeiro (o bicho) |
| **a companhia na estrada:** quem vai ficar com os seus, quem tem medo de ficar, quem vai à feira da vila vizinha (e volta em 3 a 6 dias) | `viagem.py ir LUGAR com=ID`, e lá `porta.py faz`. O pedido diz quantos blocos são e o perigo da estrada (nunca uma das piores), e a paga sobe com ele | vai sem ele: 12% não chegam, 18% chegam sem metade do que levavam |
| **a fera que não larga a casa** | matá-la no mato (`caca.py sair ... alvo=...`) e `porta.py faz`; paga um quarto a mais que o quadro | o celeiro perde de 20 a 60 de comida; em 35%, quem pediu sai mordido |
| **o mau-olhado:** é a mágoa que alguém dali guarda de verdade | Vontade ou Afinidade, com a mão de magia, 1 bloco. Se passa, só ele fica sabendo de quem veio | a pessoa adoece mais, e culpa quem lhe quer mal (−2 entre os dois) |
| **a casa que não dorme:** a de um morto de verdade | Vontade ou Empatia, 2 blocos. Falhar tira-lhe o sono (+2) | a luz se acende sem ninguém dentro; em 60%, quem pediu se muda de vila, se nenhum posto o prende ali |
| **quem não voltou do mato:** alguém com nome, que está mesmo lá | Percepção, 2 blocos, quantas vezes quiser até o prazo; cada dia e cada busca somam 2 ao número | metade morre; a outra metade volta sem forças |
| **a marca na porta:** é de uma frente que anda | Inteligência ou Percepção, 1 bloco. Se passa, abre um dos campos dela (quem, o quê, há quanto tempo, de onde) | em 35%, a frente anda 1 |
| **a febre** | Sabedoria ou Afinidade, 1 bloco por dia até ceder; ou `cura.py doente` | 40% morrem |
| **o que ficou na casa errada:** um objeto que só vale para quem pede | às escondidas (Agilidade; falhar é ser visto com a mão no baú: −3 e a fama) ou `faz fala` (Carisma ou Empatia) | os dois deixam de se falar |
| **quem abriu a casa:** um furto que aconteceu, dos últimos 21 dias | Percepção ou Astúcia, 2 blocos. Achou: `faz denuncia` (volta a prata que ele ainda tem, e o ladrão não perdoa: a opinião dele cai 4, ou o que for preciso para chegar a −3; se foi quem criou o personagem, acabam a cama e o prato na casa dele) ou `faz cala` (o ladrão lhe dá 30% do que levou, e não esquece: +3) | ninguém soube |
| **a dívida velha:** de 20 a 40% do que o devedor tem mesmo, até 80 de prata | na conversa (Carisma ou Empatia) ou `faz aperta` (Força ou Vontade, 4 a mais no número, e −3 do devedor). A prata fica com ele: `faz entrega`, e leva um quarto. Ficar com ela: −4 de quem pediu, −2 do capitão, a fama | não se paga, e quem pediu não vende mais fiado |
| **a palavra que faltou:** na cova de um morto de verdade | Empatia ou Carisma, 1 bloco. Os parentes do morto lembram (+2) | a cova fica sem palavra |

### 44.8 O bem pelo nome

No `mercado.py`, o bem se diz pelo nome, com espaço e sem crase: `comprar poção de cura Comum` é `comprar cura:0 1`. Serve maiúscula, minúscula, sem acento e no plural; o número vem antes ou depois; sem a categoria, vale a mais baixa. **Comprar sem número é comprar 1; vender sem número pergunta quantos.**

### 44.9 O que a porta não faz

- Não cria prata, não cria peça, e não dá matéria que não estivesse no estoque ou no mato.
- Não mexe na luta: a mesma luta, com a mesma semente, sai igual com a porta e sem ela.
- O mau-olhado, o ladrão e o dia da próxima batida são do Mestre: vão ao SÓ O MESTRE, e à mesa só quando ele descobre.
- Quem já vivia quando a porta entrou não ganha o pedido do fio (já passou da primeira cena); o quadro, a feira, a casa e quem bate valem para ele desde a primeira virada.

### 44.10 O que se mediu

| O quê | Quanto |
| --- | --- |
| o primeiro dia, nos 33 nascimentos (11 berços, 3 builds), no mundo gerado e no save do Dia 310 | pedido do fio 33, missão ao alcance 33, mato ou masmorra a até 2 blocos 33, loja com prata 33, casa e prato 33 |
| a caça do quadro, com outro dado | a vitória e a morte ficam a menos de 11 e 8 pontos do que a linha diz, em todas as medidas |
| 180 encontros de caça abertos pelo próprio `caca.py`, com três builds, seguindo só a ordem da tela e o sangue | a fera cai em 95 de 100 e ele morre em 3; a tela dizia 94 e 2 |
| 36 caçadas inteiras, do quadro à paga | 33 feitas, em 1 a 2 dias e meio cada; 3 mortes, onde a soma das linhas esperava de 1 a 2 |
| só atacar contra usar as habilidades (cinco pessoas, duas corças) | vitória de 52 a 72, morte de 34 a 17 |
| a noite de guarda dita "92 e 4", em 2.000 lutas com outros dados | vitória de 91 a 94, morte de 4 a 6 |
| o número do teste de quem bate | dá a ele de 61% a 78%; em 4.000 dados, a menos de 3 pontos do que a tela diz |
| 120 dias de mundo, com duas builds | a mesma prata do primeiro ao último dia; de 6 a 12 dias entre uma batida e outra; nunca dois pedidos abertos; nenhum dia sem missão ao alcance; nenhuma loja mais de 7 dias em zero |
| o quadro, em 80 pedidos seguidos no mesmo lugar | nenhuma coisa repetida em seguida, e a estrada em 1 de cada 4 (em 1 de cada 2, onde o mato só dá uma coisa) |

### 44.10 A entrada no save

`etapa310.py entrada` já a leva (`FRENTES`): o marco, um arrabalde para cada lugar sem mato (no save do Dia 310, seis: Vale do Corvo, Castro Real, Castro do Sal, Pedra Verde, Ponte da Cruz e Pinhal do Ferro) e a primeira feira. A prata do mundo é a mesma antes e depois, e a segunda vez é recusada. O mundo novo (`gera.mundo`) nasce com ela.

## 45. O nome na lâmina, o boato de glória e o orgulho da obra (a equipe, Dia 310)

### 45.1 A peça que ele fez continua no mundo
**Vale para as peças de todo personagem do jogador, vivo ou morto.** As do ferreiro morto ainda estão nas lojas: elas ganham dono, e quem nasce depois as encontra na estrada.

- **A compra.** Uma vez por semana, cada povoado com **arma** dele na prateleira rola **1 em 3**, e o mundo inteiro não faz mais de **2 compras por semana**. Compra quem luta com arma (o aventureiro, o guarda, o capitão, o caçador, o senhor, o nobre, o mestre de guilda, o ladino; quem usa foco, não), mora ali ou a até **2 estradas**, tem arma de categoria menor, tem na bolsa a **prata do preço cheio**, e só se a peça **sobe a chance dele em 5 pontos ou mais**. Vem primeiro quem já usa a família da peça. A prata sai da bolsa dele e entra no caixa da loja: nenhuma prata nasce. Pelo guarda e pelo capitão sem dinheiro paga **o senhor do lugar**, uma vez por mês, e o senhor não desce de 100 de prata.
- **O afilhado.** `python3 gente.py dar PID ITEM`: ele dá arma, armadura, escudo, foco ou amuleto a quem está junto. Se é melhor para a pessoa do que a que ela tem, **entra em uso na hora**; se não é, ela guarda, e a mesa diz por quê. O fato bom pesa de 1 a 5, pelo valor da peça, e conta um presente por semana. Quem tem na mão uma arma maldita que não larga guarda a nova. O motor recusa: a peça em uso, a quebrada, a maldita, a que está num ajuste aberto, a que essa pessoa encomendou (essa se entrega, e ela paga), a que não cabe no corpo, o escudo para quem luta com as duas mãos, a criança, e quem não está junto. É o caminho da Rara, que novato nenhum paga: um novato com uma Rara da família dele passa, em média, de 4% para 34% contra três lobos, acima dos 25% que ele ousa.
- **O uso.** A peça em uso entra na conta do motor (a chance da missão, da masmorra, da estrada). **A ronda do guarda soma a categoria da arma**, se ela saiu da mão de um personagem do jogador.
- **O feito.** Contam a missão, a masmorra, o chefe, a ronda que limpa a estrada (uma vez por mês em cada peça), feitos por conta de quem usa a peça (na luta ao lado do personagem, o feito é do personagem), e **a fera sozinha**: a cada **28 dias**, o dono que vive da caça vai atrás da maior fera do ermo vizinho que a ousadia dele aceita, com a chance da conta. **Venceu:** uma fera a menos no ermo, a caça vendida em casa, +1 de fama para ele, e a notícia com o nome de quem forjou. **Perdeu:** volta ferido; **1 em 10 morre**, e a peça fica onde ele caiu. Nessa semana não rola a morte da caça comum. Todo feito entra na história da peça (`itens.py janela ITEM` mostra as últimas linhas) e, **uma vez por semana no máximo**, dá ao ferreiro vivo **+1 de fama e 5 de experiência** (longe dali, a mesa diz só a fama: quem foi e onde, a notícia traz). Quem jurou o Nome Calado não ganha nem a fama nem a notícia.

### 45.2 O que volta para ele
- **A carta.** No máximo uma a cada **28 dias**, e só se não há encomenda aberta. Escreve quem mora a até **4 estradas**, tem a prata e soube de um feito dos últimos 28 dias. Quem fez o feito pede o que lhe falta da mesma mão: a armadura do tronco, o escudo, ou a arma de uma categoria acima. Quem só ouviu pede uma da família que ele usa. Paga **0,9 do valor** (a loja paga de 0,4 a 0,6), em **42 dias**, até o Épico; entrega-se lá, com `oficio.py entrega ITEM`. Aceitou e não entregou: −2 na memória de quem pediu. A mesma pessoa só escreve de novo depois de **168 dias**.
- **O núcleo que bate à porta.** O aventureiro que ganhou um núcleo e ia à capital forjar procura antes o personagem, se: a mão dele na forja é Treinado ou mais e não é menor que a do melhor ferreiro da capital; o nome dele já chegou aonde o aventureiro mora; ele está a até **6 estradas**; e não há encomenda aberta. A carta oferece o núcleo e a obra: **63 dias**, a peça da categoria do núcleo, e a paga que o ferreiro da capital teria (8% do valor da peça: perto de 520 de prata na Épica). O que fecha a conta é a **entrega** (`oficio.py entrega ITEM`), com a Épica daquele núcleo ou com outra que ele já tenha; a arma dada de presente não conta. **Não entregou, e o núcleo está inteiro:** o dono o busca, e lembra (−3). **Não entregou, e o núcleo sumiu:** −5, 10 de fama a menos e uma alcunha ruim; e, aonde ela chegou, ninguém deixa outro núcleo com ele. Se quem escreveu morre, ou leva o núcleo a leilão, antes da resposta, a carta já não vale; se morre depois do sim, o núcleo fica com o personagem.

### 45.3 O preço de ter o nome na lâmina
- **A mão ruim.** Uma compra em seis não é compra: a peça **some da prateleira** e vai para o bando de uma estrada dali (onde não há bando, a compra é compra). A mesa diz que sumiu; quem a tem é segredo do Mestre, também na janela da peça, até ele saber: a notícia do crime chega, o guarda pergunta, ou ele a vê na mão de um deles na estrada. Enquanto está com o bando, rola **1 em 4 por semana** um crime falado (no máximo um a cada 28 dias no mundo): a notícia sai com o nome de quem forjou, e até **3 pessoas** do lugar lembram (**−2** cada uma). Se há guarda, ele vem perguntar, por carta: **(a)** conta como é a peça: por 28 dias a ronda dali soma **+3**, e, se a ronda a traz de volta, o lugar esquece o mal; **(b)** nega: acreditam **metade das vezes** (com o sinete dele na peça, nunca), e aí o lugar esquece o mal; o guarda que não acredita lembra (−2).
- **A volta.** A ronda que vence o bando traz a peça com a chance de quantos caíram sobre quantos eram. Se o bando acaba, ela aparece na loja do lugar. E o encontro da estrada avisa: "um deles traz a sua espada". Ele luta com ela: **vencida a luta, com ele no chão, a peça é do personagem**; se ele fugiu, ela foi junto.
- **O ladrão.** Quem anda com **3 peças** dele, todas com feito, corre **1 em 8 por semana** de perder uma à noite, para o bando de uma estrada dali. Se era a da mão, volta à que tinha guardada.

### 45.4 O título que vale
As alcunhas boas já corriam de boca em boca. Agora **uma por vez vale**: `python3 dons.py titulo NOME` (`nenhum` larga). Troca-se **uma vez a cada 7 dias, num povoado**.

| A alcunha | O que dá |
| --- | --- |
| de obra | +1 na Técnica das obras do ofício que a deu (no encanto e na alquimia, +1 no teste) |
| Mata-X, X um bicho, um povo ou um chefe | +7% de dano contra o que X é |
| da masmorra | +2 para achar armadilha |
| do torneio, do sangue, de quem matou gente de nome | +2 de coragem na luta |
| de feito primeiro | uma das de cima, conforme o feito: +1 na Técnica da forja e do couro, +2 para achar armadilha ou +2 de coragem |

**O preço:** quem leva título é reconhecido. **−2 em se esconder e em fugir**, onde a notícia do nome já chegou; e, na luta, **a espécie da Mata-X vai primeiro nele**. Na luta de meio a meio, medida (4.000 lutas de cada lado, com o mesmo dado), a Mata-X vale de +3 a +4 pontos contra um bicho só, perto de +2 contra dois ou três, e quase nada contra um bando: os outros vão nele. A coragem vale de 0 a +1.

### 45.5 O boato de glória
**Uma vez por mês**, num povoado, alguém conta uma história sobre **um** dos feitos primeiros que ainda estão abertos no mundo. O primeiro vem uma semana depois de a regra entrar, ou de o personagem nascer. O boato dá a pista e a fonte; **nunca o nome do dom, nem a alcunha, nem a lista**. Fica 7 dias na mesa e depois no `dons.py ver`; o mesmo só se conta de novo depois de 112 dias. **Uma vez em três**, um aventureiro das redondezas também ouviu e corre: tem de 21 a 35 dias, e consegue **uma vez em quatro**. Se consegue, o feito é dele, a porta fecha, e a mesa diz quem fez primeiro, quando a notícia chega. (Os feitos de obra ninguém corre: aventureiro não forja.)

### 45.6 O orgulho da obra
A **primeira** peça da vida em cada categoria muda quem a fez: **Rara +1, Épica +2, Única +4, Lendária +8, Mítica +12**, no atributo da parte da obra que **saiu melhor no dado** (dos dois da parte, o menor; no amuleto e no foco, que têm um dado só, o atributo do dado). A mesa diz qual foi: "O melhor dado foi o da TÉCNICA: Agilidade +1". Cada **obra-prima** (dois dados abrindo em 20) dá **+1, até 5 na vida**. O teto é de **20 na vida**. A mesa mostra "ORGULHO: +3 de 20" em "Você" e, no povoado, a peça que o leva embora se a loja a comprar. A runa que racha na brasa baixa a peça antes desta conta.
**A fraqueza:** é a peça que o fez. **Vendida na loja ou arrematada em leilão, o ponto vai com ela**, e não volta se ele a comprar de novo. Em uso, guardada, dada, ou entregue a quem a encomendou ou a provou no corpo (a Medida do Freguês, Assinado em Sangue), o ponto fica; no reforço, passa à peça nova. O personagem que já tinha uma peça daquela categoria antes da regra não ganha a primeira dela outra vez.

### 45.7 A mesa
O bloco **SUAS PEÇAS NO MUNDO** tem até 3 linhas: o que houve de novo (a compra por 14 dias, o feito por 28) e a linha de quem as leva, com quem está no lugar primeiro. Só entra o que a **notícia** já trouxe até onde ele está (uma estrada por dia, pelas abertas). `python3 nome_lamina.py` é o livro inteiro; `python3 nome_lamina.py mestre`, SÓ O MESTRE, diz o que ainda não se sabe.

### 45.8 As provas (`provas_nome.py`, NO1 a NO16)
Vinte e seis semanas numa cópia do save, com 24 peças nas lojas, em quatro sementes: de 13 a 15 compras, de 2 a 3,5 notícias por mês com o nome dele, a prata do mundo igual nas quatro, e a morte dos aventureiros na mesma faixa (3, 5, 3 e 5 com a regra; 3, 6, 3 e 5 sem ela). O ferreiro que atende toda carta ganha de 2 a 3 de prata por dia a mais (o jornal do oficial é 12). A luta de quem não tem título é a mesma de antes, golpe por golpe (600 lutas comparadas com o motor anterior), e o mundo sem personagem anda 120 dias igual, evento por evento.

## 46. O duelo, o inimigo que volta e a missão da classe (a equipe do Dia 310)

Três coisas que põem gente com nome do outro lado: quem quer medir-se com ele, quem ele deixou escapar, e quem vive da mesma arte. A luta de quem não duela sai igual, golpe por golpe; e o que chega sozinho (o desafio, o inimigo, a missão) só vale no save que tem o marco `entrada/duelo`.

46.1 **O duelo a primeiro sangue** (`ato.py duelo`). Um contra um, na praça, à luz, a três casas de distância. Os dois precisam de 75% do PV para começar.

- **Acaba** quando um chega à metade do PV, cai, baixa a arma (`Nome: render`, ou a coragem que quebra: num duelo não se foge pelas costas) ou deixa a praça (quem sai perde). **Ninguém morre:** quem cai fica caído e firme, e ninguém bate em quem caiu. Os dois à metade no mesmo instante: perde quem ficou com menos PV (a fração), e iguais, ninguém vence.
- **O preço é de verdade:** a ferida, o fôlego, a Mana e a peça que se gasta são os da luta de sempre. Perto de 1 em cada 4 duelos deixa uma ferida grave em alguém.
- **Quem não segura a mão.** É 1 em cada 10, é da pessoa (a mesma, sempre) e vai dito antes: "dizem que não segura a mão quando o sangue esquenta". Com ele, na metade do PV a luta **para e pergunta**:
  - `Nome: parar`: ele baixa a arma, leva um último golpe, que fere mas não mata, seguram o outro, e vale a regra. Quem não parou perde até 2 de fama.
  - `Nome: seguir`: daí em diante é luta de verdade. Pode morrer gente, e a aposta é de quem ficar de pé.
- **O desafio que chega.** O primeiro, de 8 a 16 dias depois do nascimento (ou da entrada). Depois de cada um, 14 dias de sossego (e pelo menos 7 depois de um duelo lutado); daí em diante, a cada 7 dias, 1 em 2 de chegar outro: dá no máximo um a cada 2 ou 3 semanas, e menos quando ninguém tem motivo, contra quem vive de arma ou de feitiço de luta (nível 3 ou mais, 16 anos ou mais). Vem alguém do lugar, ou um aventureiro, um caçador ou um ladino de até duas estradas. Nunca a família, nem quem já desafiou há pouco (os 6 últimos).
  - **Só vem quem tem motivo, e a carta diz qual** (o jogador, Dia 360: "porque esse povo fica propondo duelo do nada?"): **a rixa** (a opinião dele é −2 ou pior; um "não" só, −1, não basta), **a rivalidade** (a mesma classe) ou **a inveja** (é aventureiro, está a até uma estrada, e o personagem tem 10 de fama ou mais, e mais do que ele). Quem já gosta dele (opinião +2 ou mais) só viria por rixa, e portanto não vem. Três vitórias seguidas também são motivo. Sem ninguém com motivo, a semana passa sem desafio.
  - **De força parecida:** a chance dele é MEDIDA com dado à parte: 40 duelos de ensaio apontam quem serve, 120 confirmam, e é a dos 120 que se diz e que tem de ficar entre 30% e 70%. Conta os dois inteiros, **com o melhor que o personagem guarda** (esconder a arma boa no dia do pedido não rende adversário mais fraco nem partido); a quem está ferido, a mesa diz também a de hoje. Depois de três vitórias seguidas, quem vem é mais forte (de 12% a 35%).
  - Chega pela caixa, com 10 dias para responder: aceito · aceito, e aposto a arma contra a técnica dele · recuso. Calar é recusar. **Recusar custa 1 de fama** (a quem tem), e a pessoa lembra (−1). Aceito, o duelo o espera na praça até 17 dias depois do desafio; **não aparecer custa 2 de fama** e −2 na memória dela. Aparecer e largar antes de um golpe tirar sangue vale como recusa.
  - A classe que carrega o fardo do nome que anda (33) tem 7 dias de sossego em vez de 14.
- **Ele também desafia:** `ato.py duelo` diz quem aceita ali, a arma, o que dizem da mão dele, quanto põe na mesa e a chance; `ato.py duelo NOME` abre. Uma vez a cada 28 dias em cada lugar. Quem já mandou a carta não se desafia à parte: responde-se a ela. A pessoa aceita se a chance dele está entre 20% e 80%. A aposta se escreve como sair: `aposta=40`, `aposta 40` ou `40 de prata`. Com `chance` no fim, só a conta: a de agora, com as feridas, o fôlego e o céu de agora (41).
- **A aposta** sai dos dois e vai a quem vence:
  - `aposta=40`: prata. No desafio que chega, 15% da bolsa mais curta (de 5 a 300; menos que isso, só pela fama). Na que ele propõe, o outro põe até metade da bolsa, e **menos quanto mais certo está de perder** (com 80% de chance para o personagem, um oitavo).
  - `aposta=ITEM`: peça contra peça que valha perto dela (de 0,6 a 1,5 vez o preço, e até uma categoria acima ou abaixo); quem não tem, põe em prata o que ela vale. **Quanto mais certo de perder, menos ele põe;** se a chance do personagem passa de 62%, ninguém põe peça na mesa: só prata. A arma que o outro tem na mão nunca entra.
  - `aposta=tecnica`: a arma da mão (ou o foco, de quem só tem o foco nela) contra o jeito da técnica dele. Vencida, `habilidade.py copia` abre sem ter de vê-la três vezes (29.6). A assinatura de classe e o poder que não se copia ficam de fora.
  - Quem vence quem morreu leva a aposta do que caiu com ele.
- **O que o duelo dá.** +2 de fama a quem vence (a quem jurou o Nome Calado, nada: aqui, na missão da classe e na guarda); a experiência de quem venceu aquele nível; marca às técnicas usadas como uma luta pequena (a dureza para em 2); +1 na memória do outro, vença ou perca. **Não dá:** despojo, feito grande, cópia de graça por ter visto (só a apostada). E 1 em cada 4 vezes alguém da praça que assistiu **aprende uma técnica que ele mostrou**.
- **Matar num duelo** (só depois de `seguir`) não dá fama, a casa do morto não esquece (−5 em cada um) e a notícia diz que passou da regra.

46.2 **O inimigo que volta** (`desafeto.py ver`). Quem escapa de uma luta com ele pode ganhar nome.

- **Quem ganha nome:** no fim de uma luta contra gente (o salteador, o bandido da cena) ou goblin, o mais forte dos que fugiram, saíram ou foram soltos. Se ninguém escapou, um dos caídos que não morreu: o campo ficou com eles, e os dele o levantam; ou é luta da cena e o campo é dele, e o homem está na mão dele (abaixo). **Um a cada 75 dias, e no máximo 3 vivos.** O bicho, o chefe com nome e o morto-vivo não.
- **Sai da conta de onde veio** (o bando da estrada, o ermo, a sala) e leva só a parte dele da prata que já era do bando. O que ele veste existe só na luta: não é peça do Livro de Itens, e ninguém a leva.
- **O que a luta deixou nele:**

| A pior ferida | Leve | Grave | O que fica (metade da pena da ferida, para sempre) |
| --- | --- | --- | --- |
| braços | o braço torto | a mão aleijada | −1 · −2 no acerto |
| pernas | manca de uma perna | a perna dura | −1 · −2 na Defesa |
| tronco | a costela mal colada | o peito afundado | −2 · −3 no fôlego |
| cabeça | um olho vazado | a cara cortada ao meio | −2 na iniciativa (a grave também perde a primeira ação) |

  - **O medo:** do que mais lhe tirou PV (a família da arma, o fogo, o feitiço). −4 na coragem dele quando alguém do outro lado traz aquilo.
  - **A lição:** +2 na Defesa dele contra a arma (ou o feitiço) com que o personagem o feriu. Mudar de arma vale. A cada volta de que escapa, ele aprende outra vez.
- **Como volta:** de 7 a 28 dias depois, 2 níveis acima (e nunca abaixo de três quartos do nível do personagem). Espera na estrada, e toma o lugar do encontro na primeira viagem dele. **Não quer prata: quer ele.** `viagem.py atacar`, ou `viagem.py fugir` (e ele continua lá).
  - **Vem do jeito que acha que basta** para vencer 4 em cada 10: sozinho; com até 3 homens (do bando daquela estrada, que ele completa com gente do lugar maior da ponta; ou goblins do ermo dele); ou mais bem armado (até o Raro, e nunca melhor do que a arma e a armadura que o personagem usa). Quem anda sozinho encontra, quase sempre, um homem sozinho. Se sozinho já é demais (mais de 55%), **veio antes de sarar:** com 85%, 70%, 55% ou 40% do PV, e a tela diz quanto. Ele conta com o melhor que o personagem guarda, e a chance dita é a do que está em uso.
  - A chance vai dita antes de escolher, medida em 60 lutas de ensaio, com o que ele traz à vista e com o escuro e o céu daquele bloco.
  - Contra quem veste Épico ou melhor ele já não chega: quem ficou forte de verdade deixa os velhos inimigos para trás.
  - Volta até 3 vezes; na terceira de que escapa, ou se vence a terceira, desiste. Enquanto não volta, o rancor dele age como o de qualquer inimigo (34). Se fica com o campo, a prata que os salteadores levariam vai para a bolsa dele.
- **Na mão dele** (caído ou rendido, com o campo): a caixa pergunta, e o turno não fecha sem a pergunta à mesa. Sem resposta até o dia seguinte, a guarda.

| A letra | O que faz |
| --- | --- |
| solto | ele volta. **Solto pela segunda vez, 1 em 4 jura a vida:** o laço de jurado, e anda com ele como todo companheiro, com o querer e a ganância dele |
| entrego à guarda | +1 de fama, e a forca. **1 em 5 foge da cadeia antes**, e volta. A mesa fica sabendo no dia seguinte |
| acabo com ele ali | morto fica morto. Custa 1 de fama a quem tem: matou quem já não lutava |

  - A guarda não quer goblin, nem quem não é procurado (na luta da cena, só o que tem nome de bandido: salteador, bandido, ladrão, pirata, capanga e outros assim). Aí são duas letras: solto, ou morto ali. Sem resposta, o homem vai embora (e volta), e o goblin morre.

46.3 **A missão da classe em três elos** (`caminho.py`). A classe chama o passo seguinte sozinha, com gente que já vive no mundo. **O segundo e o terceiro elos SÃO os feitos que os degraus já pediam** (33): não há um segundo caminho, e nenhum degrau vem sem as habilidades no grau dele. Vale para toda classe, também as variantes e as altas; quem tem duas tem uma missão por vez, a da primeira que ainda não é Plena.

| O elo | Quando | O que é | O que dá |
| --- | --- | --- | --- |
| 1. O mestre | 7 a 14 dias depois da classe | alguém que sabe mais do caminho quer ver trabalho: 2 ou 3 obras do ofício dela (ou 2 lutas), ou 12 blocos de prática; 35 dias para fazer e mostrar na terra dele (`caminho.py mostra`) | +6 marcas na habilidade da classe que está mais atrás, e +2 na memória dele |
| 2. O rival | 3 a 6 semanas depois | alguém da mesma classe (sem ninguém, do mesmo caminho) vem medir-se: 10 dias para responder, e mais 10 para a prova | o feito de dureza 3 que a Firmada pede, e fama (+2 no duelo, +1 no ofício) |
| 3. A escolha | 3 a 6 semanas depois da Firmada | o mestre e o rival brigam pelo nome da classe, e ele fica com um: **o outro vira inimigo, para sempre**; 10 dias para escolher, e mais 28 para a prova, que é contra ele, na terra do mestre. Não escolher fecha o elo, e os dois lembram (−1) | o feito de dureza 5, com notícia, que a Plena pede, e +3 de fama |

- **A prova.** Da classe que vive de luta, o duelo (46.1). Das outras, um bloco e um dado, contra o que o outro faria: a obra contra a obra, a leva contra a leva, a cura contra a cura, o rito contra o rito, o rastro, a venda, o passo, o feitiço (`caminho.py prova`). A mesa diz a chance de agora antes do dado, que é um só. O dado: 2d20 + o bônus do atributo do ofício + 2 por grau da mão + 2 por categoria da melhor peça que ele fez e leva (nos ofícios que fazem peça).
- **A chance vai dita antes, e fica na faixa do elo:** de 35% a 65% no segundo, de 25% a 45% no terceiro (se ninguém da arte cabe nela, vem o mais perto, e a carta diz quanto). De força muito diferente, um dá **partido** ao outro: no duelo, a luta acaba antes para quem o dá (de 40% a 10% do PV perdido, em vez de metade); no ofício, um número. O partido se combina no dia do pedido, pelo melhor que o personagem guarda: daí em diante, a mão que cresce e a peça melhor contam inteiras.
- **O preço é o prazo.** Perdeu, recusou, calou ou deixou passar: o elo fecha por uma estação (91 dias), e o outro leva 1 de fama. Duas vezes com a mesma pessoa, ela não o prova mais, e o mundo procura outra. No terceiro elo, perdida a prova, ela volta do mesmo lado: o inimigo já está feito.
- Se o mestre ou o rival morre antes, o mundo procura outro, sem custo. Se a classe muda, a missão da nova começa do primeiro elo; a de quem já é Firmada, do terceiro.

46.4 **As medidas** (`provas_duelo.py`):

- **Parando no primeiro sangue, ninguém morreu em 600 duelos,** nem contra quem não segura a mão; com `seguir`, 48% dessas lutas matam alguém. O duelo dura 2,3 rodadas, a técnica aparece em 84% dos lados, e em 26% deles alguém sai com uma ferida grave.
- **A chance que a tela diz é a do dado** (300 provas de cada): na forja, dita 39% e saiu 39%; na cura, 34% e 36%; no comércio, 29% e 30%; no duelo do segundo elo, 42% e 42%; no do terceiro, 25% e 23%.
- **A missão serve às 975 classes do catálogo:** toda classe tem um mestre e um rival, que são duas pessoas; 499 se provam no duelo, 476 no ofício. Em 42 o rival é da mesma classe; nas outras, do mesmo caminho.
- **O inimigo que volta** vence a volta em 45%, 41% e 37% das vezes, contra um personagem de nível 5, 12 e 25.
- **Num ano inteiro do robô** (uma viagem a cada duas semanas, uma briga a cada sete): 4 inimigos ganham nome, nunca mais de um vivo de cada vez; chegam 17 desafios, um a cada 22 dias; a Firmada da Comum vem no Dia 103; a prata do mundo não muda, e o estado chega inteiro ao fim.

## 47. A sombra: a masmorra do ladino, a mão na bolsa e o dia sem prata (a equipe do Dia 310)

O ladino tinha ofício e não tinha trabalho: na masmorra, chegar sem ser visto só servia para atacar primeiro; na vila, o furto estava escrito e desligado. Aqui estão as duas coisas, e o que faz quem acorda sem prata nenhuma.

### 47.1 A boca da escada espera

`masmorra.py atacar passagem` leva o grupo à boca do corredor, e **o grupo fica lá**: quem vai junto começa segurando o lugar, quem comanda também, e ninguém sai da boca antes da ordem do jogador. Quem segura bate em quem chega.

- **Quem fica na frente apanha.** É o primeiro da ordem de marcha (quem atira vai atrás). Se outro do grupo aguenta bem mais (15% a mais de PV), a tela do encontro diz quem é, com a ordem exata (`masmorra.py ordem ID,ID,...`, sem gastar lance).
- `NOME: atacar` (o nome de quem comanda) sai da boca. `grupo: atacar` solta os outros. `grupo: segurar` prende os outros de novo e **não mexe em quem comanda**.
- Quem recua passa por trás, e quem segura atrás toma o lugar dele. Quem atira abre passagem a quem recebeu a ordem de recuar, e fica na frente no lugar dele: é o preço da saída. Se quem está atrás caiu ou está sem fôlego, a escada está tapada, e a tela diz por quem.
- Quem atira ou lança ainda dá um passo atrás de quem cola nele, por conta própria.
- Quem segura não usa, por conta própria, a habilidade que o tira do lugar: nem o Salto da Vara, nem Romper o Cerco, nem o Passo do Raio, nem o Passo Fantasma, nem outra que o mude de casa. Solto, usa. O jogador, com a ordem dele, usa a dele quando quiser.
- Quem segura e apanha de longe sem alcançar ninguém fica assim mesmo: a luta para uma vez e diz, e a escolha é do jogador.
- Na boca a luta começa sempre perto. Com `inicio=colado` escrito junto, a mesa avisa que a passagem manda.
- Só vale na luta aberta pela passagem: em toda outra luta nada mudou, golpe por golpe.

### 47.2 A recusa não conta o segredo

O grupo que ouviu gente no escuro sabe que há gente, e não quantos, nem o que são, nem o que a sala guarda. Nenhuma recusa e nenhuma linha da tela conta mais do que isso. Quem está visto lê só as saídas que tem (atacar ou recuar).

### 47.3 O gesto escondido

Com o grupo numa sala com gente, sem ser visto, dá para mexer na sala: `abrir guardado` (de gazua, grampo ou chave), `abrir SALA`, `procurar`, `desarmar`, `pegar`, e `contornar SALA`, que passa o grupo todo ao largo deles e entra na sala seguinte. Cada um é **um gesto**, e cada gesto é um teste de andar escondido de quem mexe (de contornar, o mais barulhento do grupo), em rolagem oculta, contra 20 + a Percepção do melhor vigia (+4 alerta, −6 dormindo), com o peso:

| O que pesa | Quanto |
| --- | --- |
| o gesto | −4 |
| cada gesto que a sala já sentiu | mais −4 (a sala esquece um por dia) |
| a categoria da sala acima do Comum | −4 por degrau |
| o chefe de pé ali | −10 |
| a peça que vale mais do que a sala (só ao pegá-la) | −4 por degrau acima dela |

**A chance vai à mesa antes**, na linha SEM SER VISTO, com a mesma conta do dado; a peça que vale mais do que a sala leva a chance dela à parte ("debaixo do olho deles"). Passou: ninguém se mexe, e o ato acontece (a fechadura e a armadilha têm depois o teste delas). **Falhou: eles acordam**, a sala fica alerta, o alarme da masmorra sobe 1, nada saiu do lugar, e o grupo escolhe entre a luta e o recuo.

- **Escondido, `pegar` leva o que a mão leva calada:** até 40 de prata e 2 de cada bem, ou uma peça. Quem quer tudo mexe mais vezes, e cada vez pesa.
- **A peça debaixo do olho deles é uma tentativa só.** Quem é visto com a mão na peça que vale mais do que a sala não a tira mais dali calado: eles não tiram o olho dela, e só com eles caídos. (A falha por pouco do Passo Manso não conta: ninguém viu.) Medido no mundo de verdade: sem isto, 40 mãos na peça Única de uma cripta Comum davam 40 saídas sem perder um ponto de PV, porque o morto lento não vai atrás, e quem voltasse todo dia a levava.
- **A força não se esconde:** arrombar é recusado. A armadilha que ninguém achou, se estala, acorda a sala.
- **No escuro, às cegas,** só se contorna, espera, recua ou ataca.
- **A sala contornada continua com gente.** Na volta (`voltar`, `sair`, `recuar`), entra-se nela outra vez, escondido: vê-se primeiro, ou não. Quem recua para ela com alguém no encalço enfrenta primeiro quem veio atrás (o dragão acordado vem sempre); os que moram ali aparecem depois.
- **A escada com gente:** `descer escondido` chega a ela sem se anunciar. Quem volta de dentro (`voltar`, `sair`), acha gente ali e não foi visto tem no `sair` um gesto do grupo todo, como o contornar: passa ao largo deles e vai embora. Quem foi visto luta, ou recua para dentro e tenta outra vez (`ir SALA escondido`). A tela diz para onde o `recuar` leva.
- **O dragão que dorme** segue com a regra dele, o punhado (capítulo 20).
- **O tempo passa também para quem vagueia:** a cada bloco que fecha, um bando pode chegar à sala onde o grupo mexe escondido. O ninho não recebe da própria espécie mais do que comporta: quem não cabe segue vagueando.

Medido, na cripta da vila de teste (SO4): o ladino só, de Agilidade 80 e mão de Iniciante, leva em três rondas menos prata do que o grupo em dez dias, e é visto várias vezes. No mundo de verdade, uma ronda dele rende de 0 a 60 de prata conforme a masmorra, e nas mais fundas ele costuma morrer: é um caminho de quem sabe parar.

### 47.4 A mão na bolsa

`manha.py furtar` lista as bolsas de hoje, com a chance de levar e a de ser pego. Se a bolsa é de alguém da gente dele, a lista diz o laço. `manha.py furtar NOME` tenta: 1 bloco, de dia (das 8h às 20h), uma vez por pessoa por dia, só o personagem do jogador, só onde há povo, e só no mundo de verdade.

O teste: 2d20 + os dados e o bônus da Agilidade + a manha (a Astúcia soma por cima) contra **23 + a Percepção da vítima, que não rola**, com o que pesa:

| O que pesa contra a mão | Quanto |
| --- | --- |
| guarda, capitão ou mercador | +4 |
| bolsa gorda (200 de prata ou mais) | +4, e a mão sai com 1,5 vez a prata |
| quem já desconfia de você (opinião −2 ou pior) | +4 |
| **o alerta da vila** | +3 por furto, por 7 dias; +3 a mais no próprio dia; +2 a mais se levou 15 de prata ou mais |

**Passou:** 1d6 × (1 + metade do grau de manha) de prata, da bolsa da vítima, até o que ela tem. Ninguém viu, mas a vila dá pela falta, e o alerta sobe. **Falhou por pouco:** a mão volta vazia. **Falhou por 5 ou mais: é pego.** Tentar treina a manha (1 bloco).

### 47.5 Pego: a multa ou o cepo

A guarda segura o personagem, e **nada mais anda antes da escolha**:

- **a multa** (`manha.py multa`): três vezes o que a mão levaria, para o caixa da vila, sem gastar tempo. Cada vila a aceita duas vezes; daí em diante, ali, só o cepo;
- **o cepo** (`manha.py cepo`): 3 dias na praça, a pão e água, com o mundo andando. A guarda dá uma refeição por dia, e na hora a quem chega com fome 6 ou mais (do celeiro da vila; se ele está vazio, da carga de quem está preso): ninguém morre de fome na praça. Se não há pão nenhum, a escolha avisa antes. É no cepo (ou no segundo flagrante) que nasce a alcunha **Mão-Leve**, e ela corre a estrada: onde chega, desconfiam de você antes de conhecê-lo.

A vítima lembra −2 (−3 se a classe do ladino tem essa fraqueza), a guarda −2, cada um da vila −1; a notícia corre; o flagrante também sobe o alerta. O Casaco Vazio responde antes da guarda. Na mesa, quem lembra da mesma coisa sai numa linha só. Correr, lutar com a guarda ou alguém falar por ele é cena do Mestre: `manha.py solta "por quê"` tira a tranca, com o porquê escrito. A prisão é daquela vila: fora dela a guarda só espera.

No SÓ O MESTRE vai a lista dos furtos sem dono daquela vila (quem deu pela falta, de quanto, em que dia): é cena pronta.

### 47.6 Sem prata

Um bloco cada, um de cada por dia. Nenhuma prata nasce: a paga sai de uma bolsa que existe.

| Ato | O que é | Paga |
| --- | --- | --- |
| `manha.py recado` | o caminho honesto: leva, traz e avisa (não de madrugada). Quem mandou lembra (+1, uma vez) | 2 de prata, certos; conta na jornada do dia |
| `manha.py olheiro` | o caminho torto: vigia a rua para quem não quer ser visto. Percepção e manha contra 32. Falhar por 5 ou mais: a guarda lembra −1, e o alerta sobe 3 | 3 de prata; conta na jornada do dia |
| `manha.py achado` | a moeda caída da bolsa de alguém com nome. Percepção e manha contra 29 | 1 a 3 de prata; não conta na jornada |
| `manha.py devolve` | no mesmo dia, a moeda achada volta ao dono, que lembra (+1, uma vez) | |

Com menos de 5 de prata, a mesa mostra os que ainda valem hoje, com a chance de cada um.

### 47.7 A palavra que o comando não conhece

Nos comandos da masmorra e da mão na bolsa, a palavra desconhecida **recusa com a frase**, em vez de sumir calada: `ir SALA escondda` andava às claras, e `sair blocos=9` saía. (`escondida` vale por `escondido`.) `masmorra.py luz` sem dizer qual só mostra a luz: antes, apagava. Diante de uma armadilha, o nome da sala no lugar do número dela recusa e explica.

### 47.8 As metas (o banco: `provas_sombra.py`)

| Meta | O que pede |
| --- | --- |
| SO1 | a boca: ninguém sai antes da ordem, e `grupo: segurar` não mexe em quem comanda |
| SO2 | no escuro, nenhuma recusa nem tela conta quantos são ou o que a sala guarda |
| SO3 | a chance da mesa é a do dado, em cada gesto; o que falha acorda a sala e não tira nada do lugar |
| SO4 | o ladino só não rende mais do que o grupo, corre risco, e sempre há saída de lá |
| SO5 e SO6 | a prata sai da bolsa da vítima, o alerta sobe e some, e nada anda antes da multa ou do cepo |
| SO7 | com 0 de prata há sempre um caminho; de dia, o honesto e o torto |
| SO8 | a renda do furto, em 28 dias: ficando numa vila só, até a diária do ofício do mesmo grau (com 10% de folga); andando por quatro vilas, até 1,6 diária, com a estrada no meio |
| SO9 | quem não usa nada disto não sente nada |
| SO10 | todo comando que o texto diz existe |
| SO11 | o macaco: atos ao acaso, e nada quebra |

Medido (SO8, `provas_sombra.py 300`), em prata por dia, em 28 dias. Quem fica gasta a vila (o alerta não baixa); quem anda acha a vila seguinte calma, e por isso rende mais, com a estrada, a cama e a fama de Mão-Leve por conta dele:

| A mão | Agilidade | Uma vila só | Quatro vilas | A diária do ofício do mesmo grau |
| --- | --- | --- | --- | --- |
| Iniciante | 60 | 0,8 | 1,1 | 6 |
| Iniciante | 80 | 3,9 | 6,5 | 6 |
| Treinado | 70 | 4,0 | 6,9 | 12 |
| Treinado | 85 | 7,0 | 12,4 | 12 |
| Mestre | 75 | 7,2 | 11,6 | 20 |
| Mestre | 90 | 10,5 | 19,0 | 20 |
| Lendário | 95 | 16,2 | 27,7 | 20 |

## 48. Os acertos: o que o livro dizia e a mesa não fazia (a equipe do Dia 310)

48.1 **A build faz o que o nó diz.** Os 316 nós foram comprados um a um, por evento, numa pessoa do mundo, e a ficha lida antes e depois: nenhum fica sem fazer nada.
   - **O que é do corpo vale com qualquer arma na mão:** o PV máximo, a Mana máxima e a Conjuração. A Mana do nó entra na máxima de verdade (a de fora da luta também), e não só na abertura da luta.
   - **O que é da mão vale só com a arma da família da árvore em uso:** o acerto e o dano, em cada arma pela família dela; a Defesa, o fôlego, a iniciativa, a coragem e a Firmeza, pela arma que está na mão agora: quem troca de arma no meio da luta, a perde ou saca a segunda de perto passa a contar os da outra (o fôlego que passa do máximo novo se perde, e não volta com a troca de volta). A Firmeza do nó vale também fora da luta (a maldição, o lugar maldito).
   - **O talento que tranca** (o Negado, naquele caminho) recebe a habilidade do nó **até o Adepto**, em vez de ouvir uma recusa: os nós de número do ramo seguem abertos para ele. O `arvore.py ver CAMINHO` diz, no fim, quais o talento segura ("nasce Adepto, e não Perito"), e o `arvore.py poe` diz de novo antes do ponto. O talento que ainda não apareceu é só do Mestre (10.6): a linha dele começa por "SÓ O MESTRE", e não se lê à mesa.
   - **O teto da build** (`tabelas_arvore.TETO`) engole o que passa dele, e o nó é para a vida: o `arvore.py ver` diz quais nós já não somam nada, ou só parte, a quem está no teto; e o `arvore.py poe` do que não soma nada recusa e pede a palavra `mesmo` (ele ainda abre o caminho de cima).
   - **O nó de ofício muda a conta da obra dele:** a Medida Funda (a alquimia) dá +1 na soma e +1 na coleta, e o Traço Largo (o encanto), +1 na soma e 2% no preço de venda. Davam prumo, que a leva e a gravação não leem.
   - **O nó do tratar** diz o que dá: meio dia, ou 1 dia inteiro, de repouso às feridas de quem ele trata (dizia "+50% de dias de repouso a menos").
   - **Um ramo do arco baixou um pouco:** a Ponta Funda dá 7% de dano (dava 8%), e o Primeiro Tiro, 3 de iniciativa (dava 4). A iniciativa do nó não valia; quando passou a valer, a Mira encostou no teto da prova (+30).
48.2 **Nenhuma ordem some calada.** O que o jogador escreveu acontece, ou o registro diz que não aconteceu e por quê.
   - **Escritas no mesmo comando, valem as duas, em qualquer ordem de escrita:** a única que não gasta ação com o golpe, com a Arte, com o feitiço ou com o `atar`; a única com o `fazer remate`. As duas gastando a ação, a segunda espera a ação seguinte (o remate, sempre depois da única: é o fecho).
   - **Em paradas diferentes,** a que não gasta ação fica na fila, e a ordem nova vale depois dela; a que gasta, ou que ainda tem de andar até o alvo, cede o lugar, e o registro diz "ficou sem efeito" e por quê. O `fazer remate` segue a mesma lei.
   - **O remate confere o alvo na hora.** Se o alvo caiu, saiu do alcance ou falta o 1 de fôlego, o remate não sai **e não se gasta**: a luta para e diz.
   - **A técnica declarada** (o Tranco, o Corte Fundo, a Rasteira) espera o próximo golpe dele, e a linha do golpe diz o nome dela, acerte ou erre (a que errava gastava-se sem uma palavra). É uma de cada vez: outra declarada antes do golpe toma o lugar dela, e o registro avisa.
   - **A ordem que espera não sai da fila sem se fazer:** a técnica que espera o alcance fica por cima do `folego` (quem acaba quando o fôlego enche é o `folego`, e não ela); o `atar`, o Brado, a Mira e o remate não se gastam na ação a mais do esforço, que só golpeia: esperam o turno que vem. O `atar ALIADO` confere o aliado na hora: se ele andou ou caiu, a mesa diz, a luta para e a ação não se gasta (ele se atava no lugar do outro).
   - **As ordens das únicas, como o livro as escreve:** `fazer frasco POÇÃO casa N` quebra o frasco bom em um dos seus que esteja ali, e o veneno em um inimigo; `fazer estacas`, sem casa, finca na casa da frente; `fazer licao em ALVO` espera pela técnica desse um só, e `fazer conta em ALIADO` toma o golpe só por ele (sem o nome, valem para qualquer um); `fazer hoje` diz por quem ele vela. A única que vale por si (a passiva) não tem ordem na luta, e mandada, a mesa diz isso; e `casa N` numa única que não vai em casa se recusa, com a forma certa.
   - **`fazer` sem a técnica** (`fazer em goblin 1`, `fazer sempre`) ouve a lista das que ele sabe.
48.3 **O nome como se fala.** `atacar no goblin-1`, `lancar seta na raposa`, `fazer tranco numa corça`, `guardar o Rui`, `lancar cura em mim`, `atacar goblin 1, firme`, `fazer limo na casa 3`: a ordem aceita `em`, `no`, `na`, `nos`, `nas`, `num`, `numa`, `ao`, com ou sem artigo, com ou sem hífen, com ou sem acento. O que se faz, se lança ou se bebe também leva o artigo que quiser (`lançar a seta na raposa`, `fazer um tranco no guarda`, `beber uma cura`), e a técnica entra com ou sem o `fazer` (`corte fundo no javali`, `remate na raposa`). Um pedaço do nome basta quando só um de pé o tem (`goblin`, com um goblin só); com dois, a ordem se recusa e diz quais são, antes de qualquer dado.
48.4 **Cresce pelo que faz.** Quem lançou feitiço em metade das rodadas da luta, ou em mais, lutou de magia: o ponto do nível que essa luta fechou pode ir a um dos três atributos da tradição dele (o arcano, o pacto, a fé, o verde: 32.4). Quem lançou em menos da metade segue nos três da arma, **e pode pôr o ponto também no atributo da tradição** (a Afinidade do arcano e do pacto, a Vontade da fé, a Percepção do verde). O treino da luta (32.5) vai pelo mesmo caminho, rodada a rodada: a rodada em que ele lançou treina os três da tradição, a outra, os três da arma; a soma é a de antes (1 por rodada, até 6 por luta). A runa e a pedra que soltam feitiço não contam. E a arma que conta é a que estava na mão: toda luta treinava Força, Vigor e Vontade, fosse qual fosse a arma.
48.5 **Largar uma saída** (`caca.py larga`, `masmorra.py larga`, `viagem.py larga`, sempre com o porquê) faz como o `ato.py luta larga`: se a luta do meio está aberta, a frase diz o que ela já tinha feito a cada um (o PV, a Mana, a ferida, a peça, quem caiu) e que nada disso volta ao estado; se ela **já tinha acabado**, não se larga: as contas dela entram, e só então a saída fecha. A razão entra inteira, com aspas ou sem. E o `ato.py luta larga` da luta de uma saída diz com que comando a saída, que segue aberta, se fecha.
48.6 **O preço, dito de uma vez.** O `mercado.py ver` conta uma vez só a única que mexe no preço, com o nome dela; diz também o que mexe no preço da **compra**; quando a folga da loja morde (a parte de quem vende encostou no teto), diz isso; e o "hoje ela compra até N" é a conta da venda de verdade, com a única, a primeira venda e o regateio dentro. O que é do seu Carisma e o que é dos seus nós saem cada um com o seu número (o Carisma levava a conta dos dois). A **Volta ao Fogo** diz o que faz: a peça guarda, ao nascer, a conta do metal que a obra levou, e derretida devolve dela; a que não tem essa conta (a da loja, a achada, a forjada antes da regra) devolve o metal da receita, uma categoria abaixo da dela (a Comum, Comum; da Épica para cima, Incomum).
48.7 **A Palavra na Boca** do Conjurador (Recebida) espera **até o fim do dia**; durava 1 bloco, e o mato fica a 2. A Firmada e a Plena seguem com 1 dia inteiro, e a de nenhuma dura mais que isso (a que se guarda de madrugada também não). O feitiço guardado entra pelo nome da mesa (`guarda Seta`, `truque Fio Aceso`). A medida dela na luta não muda (+2,2 e +3,3).
48.8 **O comando torto recebe uma frase, nunca um erro de programa.** A pessoa que não existe ("não há a pessoa "x". Nada mudou."), a palavra que falta, o número que não é número, o alvo que ninguém tem: o comando recusa, diz o que falta e escreve o comando certo, e o save não muda. O registro cru (o plano do rival, o covil, a caça pedida de dentro da masmorra) sai em palavras. A gazua forjada não nasce mais com "efeitos por escolher", que ela não pode levar. A poção de Mana em quem já a tem cheia recusa-se antes de gastar, como a de cura. O ponto de nível que o Mestre deu, sem trio, diz onde cabe (em qualquer atributo). O `mercado.py preco` faz a conta de até 10.000 por vez. Entre um personagem e outro, com a criação aberta, o comando diz que não há personagem em jogo (dizia `não há a pessoa "None"`). E a mesa só oferece o que aceita: a refeição a quem tem fome, a da carga a quem leva comida (na estrada também), o pedágio só diante do bando que o cobra, o comando que segue ou volta só com nada à frente da saída, o vício por pôr com o comando inteiro. O `viagem.py ver` diz o que cabe agora (dizia "(anda)" e "(luta)"), o destino da viagem entra pelo nome, com acento ou sem, e quem escreve o nome da pessoa em vez do id ouve qual é o id.

**O banco** (`python3 provas_acertos.py [N] [ac1 ... ac13]`): AC1 cada nó da árvore, comprado e lido na ficha · AC2 a ordem que sumia calada · AC3 o nome como se fala · AC4 cresce pelo que faz · AC5 largar a saída · AC6 o que a mesa diz do preço · AC7 cada comando escrito no GUIA, no LEIA, neste livro e nas falas do motor, dado sozinho, com a pessoa que não existe e com o argumento torto · AC8 a Palavra na Boca · AC9 a arena: cada única de luta com as ordens que a mesa oferece, até a luta voltar ao estado · AC10 o que se gastava à toa: a gazua, a poção de Mana, o ponto sem trio · AC11 a mesa só oferece o que aceita: em vidas de berços diferentes, cada comando que as telas escrevem inteiro · AC12 de fora de casa: na caçada, na descida e na estrada, os comandos da vila dizem uma frase, e o que a frase oferece ali se aceita · AC13 a conferência: o que a segunda leitura achou, uma linha por defeito.

### As pequenas coisas

O que o livro de obra guardava como sabido e não mexido. A prova de cada um está entre parênteses.

1. **A MESA é curta** (`explica.py`; ET23). Numa cidade ela tinha de 17 a 25 KB, e o Mestre a lê inteira a cada turno.
   - **O que é explicação sai por extenso uma vez só:** como o balcão paga, o que a coleta pede, os traços do povo, o preço de cada serviço de magia, a Lei do Valor de quem forja. Quem marca é o `turno.py fecha`, por evento, na pessoa (`marca.explicado`), conforme o que a MESA daquele turno dizia. Sem a marca (o save de antes), a explicação sai.
   - **O que é lista sai sempre curto no mundo novo:** os bens em duas linhas (o que se paga/o que a loja paga; o estoque só quando é pouco); a prateleira com um id de cada feitio, e o que a bolsa não paga só pelo nome; das poções da Incomum para cima, a cura e o que ele leva; e, no SÓ O MESTRE, só o que toca a cena.
   - **Quem não é do ofício lê a oficina em duas linhas.** Quem forja lê os quatro dados de hoje e as ordens.
   - **O pedido da caixa que já é pergunta aberta não se repete:** a caixa diz o número da pergunta, o prazo e o que calar faz. Das velhas histórias que se contam, uma por vez; e a notícia de mais de 7 dias só entra se não há nova.
   - **Nada se perde:** `turno.py abre tudo` mostra a MESA inteira a qualquer hora, sem mudar nada, e cada `ver` continua por extenso.
2. **O que sobra no comando é recusado antes de gastar** (`tabelas_palavras.py`, lida pelo `sombra.palavras`; ET22). `viagem.py volta volta`, `jeitto=manso`, `turno.py fecha "..." gti`: uma frase diz o que não se entendeu e como se escreve, e nada muda: nem bloco, nem prata, nem dado. Comando que aceita texto livre continua aceitando (`oficio.py batiza`, `ato.py luta roda`, a pergunta e o nome das únicas). O comando novo ganha a linha dele na tabela.
3. **O regateio ganho com um preço cobra um preço** (30.4 e 30.5; ET21): o mercador segura 2 dos 5 pontos do desconto, e a tela o diz antes do dado e depois dele. Nenhuma pergunta se abre por isso.
4. **O ganho da mão segue a arma na mão** (o item 1 deste capítulo; AR9): a Defesa, o fôlego, a iniciativa, a coragem e a Firmeza que um nó dá "com a arma da família" mudam na hora em que a pessoa troca de arma no meio da luta. A luta em que ninguém troca sai igual, dado por dado.
5. **O grupo anda junto** (`rivais.segue_lider`; RG16): na virada da semana, o companheiro que vinha antes do líder na lista largava o plano dos outros. Agora ele espera o plano do líder.

## 49. O que jogar mostrou: a guerra, a estrada e a magia (a equipe do Dia 310)

Seis agentes jogaram o motor junto, em cópias, como o jogador jogaria. O que virou regra, com a prova de cada uma:

### 49.1 A guerra

- **A dureza da presa que foge** (6.2 e 29.x, a chance de dar errado que o script sabe antes do dado): contra o bicho que foge ao primeiro sangue (a corça), a conta rápida leva em conta a fuga, medida em lutas de verdade. Duas corças soltas são dureza 1 ou 2 para quem já sabe lutar (valiam 3: marca, estalo, feito da classe e peça que cresce, sem risco). Com a fuga cortada (o cerco) elas lutam até o fim, e valem mais.

- **`seguir`, no duelo que ele já ganhou, não traz o feito grande** (o capítulo do duelo; `duelo.responde`). Quando alguém diz `seguir`, a dureza passa a ser a da luta que sobra, medida ali (e nunca menos que a do duelo, 2), e não a do começo. Antes, quem desafiasse alguém que "não segura a mão" com 20% de chance parava se estivesse perdendo e seguia só se já tivesse vencido: levava o feito de dureza 5 sem nunca correr o risco dele. Quem segue perdendo leva a dureza inteira, que é maior que a do começo. (DU14)
- **O que o RETOMAR conta ao jogador** (`turno.fatos`): a conta que a classe faz depois de cada luta e o efeito que um ferreiro do mundo escolhe para uma peça da loja não são fatos dele; e o que o Mestre marca para depois (a primeira encomenda, o primeiro desafio, o caminho da classe) vai ao SÓ O MESTRE, porque avisava o que ainda ia acontecer. (provas_mundo, a etapa 2)
- **O pedido respondido se cumpre** (a caixa; `caixa.recusa_fecha`). A letra que o jogador manda (`turno.py responde "11a"`) só marca o caderno: a tela agora dá o comando que cumpre (`caixa.py responde cx0001 a`), e o turno não fecha com pedido respondido e por cumprir. Antes ele fechava, a pergunta sumia, e o pedido vencia com a opção de quem calou, o contrário do que o jogador disse. Se a opção já não cabe (faltou a prata), abre-se a pergunta de novo: `caixa.py pergunta cx0001`. (RG7)
- **Quem perde a luta e sobra vivo come antes de voltar** (a caça; `caca.merenda`). A volta de quem caiu, ou largou o campo, é na hora, e o jogador não tem onde mandar: se a fome já cobra (4 ou mais) e há comida na bolsa, o personagem come dela antes de se arrastar. Antes ele chegava à porta de casa e morria de fome com seis refeições nas costas. Sem comida, a fome que mata continua matando, e a tela agora diz que foi ela. (provas_caca, QUEM CAI COME)
- **A missão diz o que dá e o que custa** (`missoes.py`). A entrega que rende experiência a diz na tela, com a subida de nível (antes a subida só ia às notas do Mestre: a Grunha chegou ao nível 8 sem que nada o dissesse). A missão que passa do prazo, ou que se larga, diz qual era e o que custou (−1 de fama, e quem pediu vai lembrar). (RG8)
- **A luta ganha sem experiência diz por quê** (`nivel.sem_xp`): o inimigo era pouco para o nível (conta o que tem dois terços dele para cima), o dia já deu os 100 que cabem, ou quem o feriu foi outro. (DN7)
- **O porquê da caça de perto** (`porta._pq`, `tabelas_porta.CACA`). O porquê que já veio num pedido da porta conta como dito: não volta no quadro no outro dia. Quem acabou de bater à porta não é quem pede no quadro, se há outro. E cada fera ganhou mais porquês (a corça, oito). (PT3)
- **A caça não tranca a estrada** (a viagem; `viagem._presa`). Diante da presa que foge ao primeiro sangue (a corça), `viagem.py segue` passa por ela, e ela some no mato; `viagem.py atacar` continua a ser de quem quer a carne. As outras feras e os homens continuam a barrar o caminho, e a tela diz a conta da fuga antes do dado, com o preço: passando, é a volta de onde se saiu; falhando, a luta começa, e pega desprevenido. Quem anda só não é mais tratado por "vocês". (AC12)
- **A peça que está no fim avisa** (`tabelas.POR_POUCO`, 2 pontos). Toda luta tira 1 de durabilidade do que se usou nela, e no zero a peça quebra: com 2 ou menos, a abertura da luta diz, e a MESA escreve "por pouco: conserte" ao lado da peça em uso. Antes a arma quebrava no fim do duelo sem que nada tivesse avisado. (LE14)
- **A Guarda de Ponta que não sai diz por quê** (`habilidade._decide_arte`). Com todos os inimigos já no alcance não há quem chegar: a ordem fica guardada, ele bate, e o registro diz isso, uma vez. (LE14)
- **A ferida diz o que faz** (`corpo.ferida_faz`; a MESA). Ao lado da parte vai o que ela tira na luta, com o número da tabela: a grave nas pernas não deixa sair do lugar; a dos braços tira acerto; a do tronco tira fôlego. E a linha dos curandeiros não chama mais quem só tem ferida grave para uma mão que não a trata: diz o que ela pede (mão de Treinado, ou os dias de repouso). (AC10)
- **`eu`, nas ordens da magia, é o personagem de agora** (`magia_mundo.de_agora`): a tela manda `magia_mundo.py tratar eu`, e num mundo em que o primeiro personagem já morreu esse id era o do morto. (AC10)
- **O caminho até o lugar de longe se diz** (`viagem.rota`). A pista do fio pode apontar para uma vila a cinco estradas: `fio.py ver` diz por onde se vai, quantos blocos são e o primeiro passo; e `viagem.py ir` a um lugar que não tem estrada direta responde o mesmo, em vez de só listar as vizinhas. No quadro, "contra uma frente" virou "cumprida, segura uma ameaça do mundo"; na lista do duelo, quem não tem prata não "põe até 0". (AC12)
- **Quem a lista do duelo diz que aceita, aceita** (`duelo.desafia`). A lista mede a chance em 40 duelos de ensaio, e o desafio em 120: na beirada das faixas o nome da lista recusava ("ele sabe que perde"), ou punha menos prata do que a lista dizia. Agora vale a melhor das duas contas para quem desafia (aceitar, e o teto da aposta), e a lista diz "perto de". (DU14)
- **A árvore marca o que se compra agora** (`arvore.ver_arvore`): ■ é seu, ▸ compra-se agora, ✗ a forquilha fechou, □ ainda não (e `arvore.py poe CHAVE` diz o que falta, sem gastar nada). A linha da BUILD, com ponto por gastar, dá os dois comandos. (AR4)
- **Quem prometeu levar alguém não sai sem ele por esquecimento** (`viagem.espera_quem`). Aceito o pedido de companhia da porta, `viagem.py ir` por aquela estrada sem o `com=` para e pergunta, antes do primeiro passo: com ele, ou `sozinho`. (PT8)
- **O bando que fecha o caminho diz com que armas vem.** A tela do encontro dizia sempre "espada ou lança", e um em cada três vinha de arco. Agora conta as armas uma a uma (o mesmo sorteio da luta), e diz antes o que custa perder o campo, ou fugir no meio da luta: metade da prata.
- **A habilidade da classe continua da classe quando o nó da árvore a toma** (`classe._h_suas`). O primeiro ponto na árvore da própria arma passa a origem da habilidade para a árvore (vale o teto dela), e a classe deixava de a ver: a linha da CLASSE não a dizia, a Firmada e a Plena já não a pediam (o capítulo das classes pede), e o mestre do caminho prometia +6 marcas e não dava nenhuma. O que não muda: quem sai da classe, e a classe que some do mundo, continuam a mexer só no que ainda é dela. (DU12)
- **A trança não se colhe da praça** (`duelo._quem_olhou`; 29.12, item 9, e o duelo). Quem assiste a um duelo aprende, uma vez em quatro, uma técnica que o personagem mostrou; a trança ficou de fora dessa conta. A regra dela é outra e continua sozinha: só a pega quem a levar três vezes na mesma luta e sair vivo. Antes, a técnica "que ninguém mais tem" saía da calçada no primeiro duelo. (EV12)
- **A pergunta da trança diz o preço inteiro** (`evolui.preco_diz`): o fôlego ou a Mana, e as ações, quando não é uma só (a da Guarda de Ponta leva o resto do turno; muitas das que pagam Mana, duas). É escolha para a vida, e 80 das 316 calavam isso. `habilidade.py ver NOME` mostra a trança, grau a grau, como as outras. (EV16, EV17)
- **O elo que vem sozinho diz quando** (`caminho.SOZINHO`): de 3 a 6 semanas depois do primeiro, ou da Firmada. O dia certo continua só com o Mestre. (DU14)
- **A conta do encontro vem antes da escolha** (`porta.conta_do_encontro`; `MEDE_ENCONTRO`, `ENCONTRO_MORTE`). Diante do bicho na caça, do bicho ou do bando na estrada e de quem mora na sala, a tela diz: "de cada 100 lutas como esta, com o corpo de agora e só atacando, você vence 76 e morre em 13", com quem vai junto, a surpresa, o escuro e o céu daquele encontro; na masmorra, também a conta de esperar na `passagem`. De 25 mortes em 100 para cima, escreve É BRIGA DE MORTE. São 120 lutas do próprio motor, com um dado à parte: os da luta de verdade não andam. O que o chefe esconde a conta não sabe, e diz. Na caça, quem atira (ou lança feitiço de ferir) e viu primeiro lê a conta de abrir longe, e do alto quando o rastro o dá, com a ordem que a faz: do meio, o javali matava a arqueira em 30 de 100; de longe e do alto, em 2. Antes a tela só dizia "perigo de morte para quem está sozinho", e três ratazanas mataram dois personagens. (ET16)
- **A fuga diz a chance em cem** ao lado do número do teste ("contra 24, 87%"), na estrada e na caça (`viagem._escapa`, `caca._escapa`). (ET16, ET18)
- **Quem viu primeiro na estrada volta sem teste** (`viagem.fugir`), como na caça: ninguém o viu, e a volta custa só os blocos da ida. Antes, diante de quatro lobos que não o tinham visto, só havia atacar ou um teste de fuga que, falhando, dava a eles o primeiro turno; um personagem descansado morreu assim. De quem o viu, o teste é o de sempre. (ET16)
- **Quem larga a luta da estrada não fica preso nela** (`viagem.segue`). A luta rodada pelo `ato.py luta roda` e perdida, ou largada, deixava as contas por fazer; o `viagem.py segue` as fazia na memória, recusava logo depois ("não está viajando") e nada se gravava, para sempre. Agora faz as contas e leva de volta; e o `ato.py luta roda` diz, no fim, que faltam as contas do campo e com que comando se fazem. (ET15)
- **O soldo pago não fica para trás por esquecimento** (`viagem.espera_quem`). Quem contratou alguém e viaja sem o levar para e lê as duas ordens, com ele ou `sozinho`; depois, a linha do soldo diz onde ele ficou. (ET17)
- **À masmorra do mato se desce da vila encostada no mato** (`masmorra.masmorras`, `masmorra._longe`). Seis das oito do mundo só dão para um ermo e não havia como ir a elas, nem para cumprir a missão mais cara do quadro. A ida soma os blocos do ermo e os dela. E o `masmorra.py ver` diz o que costuma morar em lugar daquele tipo, com a conta, sem contar o que há nas salas. (ET19)
- **A pergunta do pedido diz a chance de agora** (`caixa.de_agora`), a mesma da linha da caixa: uma dizia 72% e a outra 64%, no mesmo dia. (ET18)
- **O inimigo e o ferido não se oferecem a soldo** (`contrato._porque_nao`). O rancor conta como o ódio: quem é inimigo do personagem (o rival da escolha da classe, por exemplo, que respeita a mão que o venceu e ainda assim guarda rancor) não vai por prata nenhuma. E quem está ferido fica no fim da lista, com o porquê, até sarar em casa. Antes o recém-inimigo, com 38 de PV, era o primeiro nome da linha "Quem se contrata aqui". (provas_caca, O CONTRATO)
- **O prazo que passa na estrada se diz na saída** (`viagem._prazos`): a missão tomada, pronta ou não, que vence antes de a viagem acabar, com a ordem de entregar. Antes ela vencia no caminho, custava fama, e nada avisava. (ET24)
- **A estrada é uma linha no RETOMAR** (`turno.fatos`): cada bloco andado saía duas vezes, e uma ida de três blocos enchia seis linhas do que o jogador lê. Agora quem chegou tem duas linhas, a saída e a chegada; quem parou no meio tem uma, com a conta: "Maro anda na estrada (2 de 3 blocos)". Cada bloco continua no registro. (provas_mundo, A ESTRADA É UMA LINHA)
- **O pedido da caixa se negocia uma vez** (`fala._caixa_pedido`): a paga muda uma vez, e o prazo, uma vez. Antes, cada conversa ganha subia a paga outra vez. (AC14)

### 49.2 A estrada

- **A missão se entrega na vila** (`missoes.entrega`): de dentro do mato, ou no meio da estrada, não. E o bicho e a matéria, no lugar de quem pediu (ou, o bicho, na vila encostada no mesmo mato): de longe, a recusa diz onde e por onde se vai, e a mesa o escreve ao lado do **pronta**. A que leva alguma coisa a alguém entrega-se em mãos, onde a pessoa está; a de limpar, a de investigar e a frente barrada valem em qualquer povoado. (ET8, ET13)
- **Sair da estrada custa a volta** (`viagem._volta`): quem foge, e quem larga ou perde a luta e sobra vivo, volta a pé os blocos que já tinha andado, com a fome e o sono deles. Antes, aparecia na vila na mesma hora. (ET11, ET12)
- **Quem andou tudo chega** (`viagem.anda`): a fome e o sono do último bloco não o deixam às portas da vila; quem para no meio lê quantos blocos andou de quantos. (ET4)
- **O pedido feito a quem morreu sai da caixa sem efeito**, e não passa a quem nasce depois. (ET8)
- **A estrada fechada, ou a vila a mais de uma estrada, diz a volta**: por onde, quantos blocos e o comando. (ET9)
- **A mágoa de quem foi mandado calar se vê antes da viagem**: a pista do fio avisa que a pessoa não vai falar, e a recusa diz o presente que desfaz. (ET10)
- **A vila que a horda tomou o diz** na mesa de quem chega. (ET7)
- **A casa não viaja** (`porta.lar`): quem criou o personagem, levado na viagem, não lhe dá cama e prato na vila dos outros; de volta à dele, dá. (ET14)

### 49.3 A magia

- **A ordem que acabou não volta** (a luta; `luta._sem_alvo`). O feitiço ou a Arte que seguia com `sempre` num inimigo que já caiu não volta debaixo da ordem de uma vez dada depois: a luta pergunta de novo. Antes o mago lançava o clarão no segundo goblin e, na mesma vez, batia de cajado, porque a ordem velha era no primeiro, já morto. (FE9)
- **A dureza conta a Afinidade de quem luta de feitiço** (6.2; `habilidade._perfil_da_dureza`). Para quem luta de longe com feitiço, a conta rápida usa a maior entre a Força e a Afinidade. Antes dois goblins valiam dureza 5 para o mago, e o feito grande da classe saía quase sem risco. (FE9)
- **O pé da tela manda o que ele faz** (`magia.exemplo`; na caça, na estrada, na masmorra e no duelo): o exemplo de ordem do mago é o feitiço dele, e não `atacar`. (FE9)
- **A porta da fé se vê.** Quem não tem tradição e está onde há santuário lê na ficha que a fé se abre pelo voto; `magia_mundo.py voto`, sem dizer qual, lista os três e o que cada um proíbe. A quem já fez o voto, a mesa diz que o altar ensina os feitiços da fé sem cobrar; ao druida, que o ermo do laço ensina os do verde. (FE11)
- **O ermo do laço ensina de perto** (14.1): só num lugar ao pé dele, como o santuário só ensina onde está. Antes o druida o estudava numa taverna a dias de estrada. (FE11)
- **O rito de quebrar a maldição tem quem o faça** (14.5; `magia_mundo.pode_quebrar`): quem sabe o feitiço, ou o clérigo de mão de Mestre com o voto inteiro, num santuário (lê o rito no livro do altar). A maldição já lida diz quem o faz aqui, com a ordem, ou o mais perto; e lembra a poção. No save ninguém sabia o feitiço, e a mesa prometia o rito. (FE11)
- **Nenhum feitiço dos graus 1 a 4 fica sem quem o ensine** (40.9; `leva_magia._orfaos`). Na entrada, o que ninguém ensina passa a quem tem mais mão na tradição. No save que já entrou, `python3 leva_magia.py orfaos` (SÓ O MESTRE) faz o mesmo num evento, e recusa se não há órfão: a bola de fogo, o ler e o nó estavam assim. (FE11)
- **O antepassado do fio é do povo de quem nasce** (`fio.do_sangue`), se a crônica tem um; o mestiço também descende de gente humana. (FE11)
- **A fuga diz a chance em cem** (`viagem._fuga_diz`, `caca._fuga_chance`): na estrada e no mato, junto dos dados, antes do dado. (ET11)
- **Miúdos da tela:** `unica.py usa` aceita o nome que a tela mostra, e em quem, pelo nome (`usa emplastro em Brug`); a única que só vale na luta diz a ordem dela; `magia_mundo.py laco`, sozinho, lista os ermos daqui, e fazer outro laço avisa que o de antes acaba; o duelo aceito na caixa diz o comando e o prazo. (FE11)

## Os comandos

```
python3 provas.py 600                                as provas da luta, dos itens e dos bichos (e as da fase 1b, com 2.000 lutas por linha; só elas: provas.py 2000 efeitos)
python3 provas_mundo.py                              as provas do mundo: a etapa 1, o alicerce da etapa 2, o mercado, o ofício, a caça
python3 provas_caca.py coleta                        só as metas da coleta (K1 a K4) e a vila de teste contra a tabela
python3 estresse.py 1500                             lutas ao acaso, com bichos misturados
python3 provas_habilidades.py [N] [so=HB1,HB7] [hb1=CHAVE] [arte=CHAVE]   as provas da fase 2 (as habilidades e a fala): B0, HB1 a HB16, B3 (N lutas por linha da HB1; padrão 8.000)
python3 provas_unicas.py 300 [so=CU1,LU2] | falta [DOMÍNIO]      as provas das habilidades únicas (33.12): CU1 a CU5, CU7 a CU15, LU1 a LU4 e a CL-TEXTO · falta: a única que ainda não tem código
python3 provas_unicas_luta.py uma CHAVE GRAU [SEMENTE] | mede N [CHAVE,...] | guarda N [CHAVE,...]   a cena, a medida e a medida guardada das únicas de luta (33.13)
python3 provas_luta_cli.py [N] [so=LC1,LC4]          a luta tocada pelos comandos, um processo a cada ordem: LC1 a LC3 a retomada, a técnica que sobe, o largar · LC4 a LC6 o que a linha da ordem promete · LC7 as ordens de um comando, duas a duas, em cada build (33.13)
python3 provas_dons.py [N] [so=DN1,NV3]               as provas da fase 3 (os dons e o nível): B0, B2, B3, DN1 a DN10, NV1 a NV6 (N lutas por linha; padrão 4.000)
python3 nivel.py ver | poe ATRIBUTO | par CAMINHO=ATRIBUTO ... | par limpa      o nível, a experiência, os pontos por pôr; o ponto à mão; a ordem que vale sempre (31.2)
python3 nivel.py canone PID pequeno|lugar|regiao|reino|lenda "o que fez"      SÓ O MESTRE: o feito do cânone (31.1)
python3 dons.py ver | juras | jura CHAVE [testemunha=PID] | desfaz ano|nucleo=ID | vicio CHAVE,... | alcunha tira NOME | desejo CAMINHO "frase"      os dons, as juras, os vícios, as alcunhas (31.3 a 31.8)
python3 dons.py mestre [todos] | talento             SÓ O MESTRE: os feitos que valem no mundo (o que cada um pede), os dons escondidos (todos: de toda a gente viva), as medidas, as pistas do dom desperto · o evento talento (31.3)
python3 estado.py entrada 3                          a entrada da fase 3 no save (uma vez; 31.11)
python3 habilidade.py ver [CHAVE]                    o catálogo das 52 habilidades, das 24 Artes, das 19 técnicas e dos gestos, ou uma grau a grau · habilidade.py mao: a linha do turno (29)
python3 habilidade.py esquece CHAVE | sobe | paciencia | tempera | estuda ITEM | ferro PACIENTE      (29.6, 29.7)
python3 habilidade.py copia CHAVE de=PID chance  ·  copia CHAVE de=PID      a chance de colher o jeito, sem rolar · a tentativa (29.6)
python3 habilidade.py ensina PID CHAVE [blocos=N]  ·  licao CHAVE "como"      o mestre ensina (juntos, no mesmo lugar, de graça a quem estima ou pelo salário dele) · SÓ O MESTRE: a lição (29.6)
python3 habilidade.py faixa [ID,ID] | caldo [ID,ID] | cadeira ID [ID]      (as únicas da cura que se preparam: 33.16)
python3 habilidade.py benze [PESSOA ...] | talho PEÇA [efeito=CHAVE] [chance] | talhos | cumpre PID "o feito"      (o Benzimento, o Risco do Talho, o Penhor pago: 29.12)
python3 evolui.py ver | cumpre [nome="..."|nome=nao] | pendor CHAVE a|b | volta CHAVE com=PID [blocos=N] | tranca A B | treina [blocos=N] | nome "..."      (a técnica que é só dele: 29.13)
python3 veio.py ver | troca                          os quatro jeitos da única · a troca, uma vez, na Firmada (33.17)
python3 unica.py ver [CHAVE] | lista [DOMÍNIO] | usa CHAVE [alvo=...] | falta      as habilidades únicas (33.12): as suas, ou a de uma classe · o catálogo · a que se usa fora da luta · as que ainda não têm código
python3 masmorra.py abrir SALA marreta|dente | escutar SALA pedra | descansar N vela  ·  viagem.py acampa N vela|musgo=QUEM|pedra|cova  ·  ato.py dormir N pedra  ·  caca.py banha  ·  alquimia.py beber POÇÃO com=ALVO meia | centelha | beber centelha      (as únicas de entre a gente nos outros scripts: 33.16)
python3 oficio.py bolso ARMADURA guarda=COISA | sela ITEM | entrega ITEM  ·  itens.py escuta ITEM|bancada  ·  classe.py desafio NOME  ·  caixa.py brecha XID LETRA  ·  missoes.py brecha MID      (o mesmo: 33.16)
python3 fala.py conta PID DEGRAU [jeito=] [caminho=] [ameaca]  ·  fala.py pede PID DEGRAU "o quê" [jeito=] [caminho=] [ameaca]      a chance (o 1º passo) · o pedido (o 2º; 30)
python3 fala.py conta QUEM ensina=FEITIÇO [jeito=]  ·  pede QUEM ensina=FEITIÇO ["o quê"]      a lição de magia ganha na fala (40.7)
python3 fala.py pede PID DEGRAU "o quê" ouvem=PID,PID | penhor="o que prometo" ate=DIA      (a Voz da Praça e o Penhor: 29.12)
python3 fala.py regateia BEM|ITEM [passos=N] [jeito=] [conta] · caixa XID prazo|paga [DEGRAU] [conta] · missao MID [conta] · gente PID DEGRAU "o quê" (SÓ O MESTRE)      (30.5, 30.6)
python3 fala.py caderno QUEM "a promessa" [dias=N] | caderno QUEM cumpriu|quebrou | feira | adro | le QUEM | confissao QUEM [espalha] | jura QUEM "pergunta" | verdade NOME "pergunta" | compra QUEM | pede ... cara=NOME|miuda|favor      (as únicas da fala: 33.16)
python3 magia_mundo.py tratar PACIENTE [e=OUTRO]     o Trato de Campo do Perito trata dois no bloco (29.7)
python3 magia_mundo.py tratar PACIENTE MODO | mal PACIENTE | guarda FEITIÇO | truque FEITIÇO | vela QUEM | reparte ALVO com=QUEM | ouvir [MORTO]      (as únicas da cura e da magia; MODO: tala|pele|ponto|pedra|reino|peste|sangue|sem_cobrar: 33.16)
python3 cura.py emplastro PACIENTE | costura PACIENTE | doente PACIENTE      (a porta curta da cura, das únicas: 33.16)
python3 vila_teste.py PASTA [comeco=ferreiro|cacador|guerreiro] [nome=NOME] [semente=N]      a vila de teste (GUIA_VILA.md)
python3 leitura.py LUTA.json [Nome]                  a tabela inteira das ordens da luta parada, com a conta (só lê: 3.18)
export MOTOR10_MUNDO=PASTA                           o save em que os comandos abaixo mexem (sem isso: a pasta mundo/)

python3 turno.py abre                                gera e mostra a MESA.md
python3 turno.py pergunta "texto" "a=..." "b=..."  ·  turno.py responde "1a.2b"  ·  turno.py livre N "a resposta por extenso"  ·  turno.py nota "só o Mestre"  ·  turno.py fecha "o que houve" [parado] [git]
python3 ato.py comer [carga|PRATO] | dormir N [chao] | trabalhar N | treinar N ARMA | descansar N | esperar N
python3 ato.py pecas | vestir ITEM [arma|arma2|escudo] | tirar ITEM
python3 ato.py duelo [NOME] [aposta=PRATA|ITEM|tecnica] [chance]      o duelo a primeiro sangue: quem aceita aqui · desafia, ou abre o marcado · só a conta (46.1)
python3 ato.py luta nova CENARIO.json LUTA.json  ·  ato.py luta roda LUTA.json "Nome: atacar"  ·  ato.py luta larga LUTA.json "por quê"      (LUTA.json sem pasta fica no save, em lutas/)
python3 teste.py "o que se tenta" Força contra=26 [mais=N] [quem=ID] [oculto]
python3 estado.py valida | eventos [N] | pessoa ID | lugar ID  ·  corpo.py ver [ID]
python3 estado.py mestre '[["pessoa","eu","moedas","soma",5]]' "achou cinco moedas"      o que o Mestre decide em cena, por evento
python3 estado.py entrada 1a | 1b | 2      o evento de entrada de uma fase da parte 2 (o marco no save; DESENHO 9.5), uma vez, no mesmo commit da fase (a 1b converte o devolve fixo e o sangra: 28.9; a 2 dá à gente viva as habilidades da vida: 29.8)

python3 mercado.py ver | preco BEM [N] | preco ITEM | comprar BEM N | vender BEM N|tudo | vender tudo | comprar ITEM | vender ITEM
python3 mercado.py funda POVO "como foi"             o Mestre abre um mercado onde a pessoa está
python3 mercado.py rara ["como foi"]                 o Mestre abre a feira rara onde a pessoa está (só capital e cidade: 38.1)
python3 mercado.py comprar COISA N fiado | pagar ID | recebe | vender COISA N papel=LUGAR|prova|orvalho|sangue com=QUEM|peso=dois | leilao PEÇA | porta COISA N | quente ITEM | medida ITEM para=QUEM | palavra BICHO com=QUEM | palavra entrega | esmola      (as únicas de preço: 33.16)

python3 oficio.py ver | pede arma espada Raro
python3 oficio.py forjar arma espada Raro "Nome" [blocos=N] [nucleo=ID]  ·  forjar armadura malha Raro "Nome" [cobre=cabeça]  ·  forjar escudo Raro "Nome"      (as palavras das únicas: 33.14)
python3 oficio.py continua [OBRA] [blocos=N]  ·  larga OBRA  ·  consertar ITEM [pontos=N] [pago]  ·  ajustar ITEM [para=ID]  ·  jornal N
python3 oficio.py fecha [OBRA]      (a peça rubra fecha como está, lá onde ela está: 33.14)
python3 oficio.py pede ferramenta martelo|tenaz|forja|couro CATEGORIA  ·  forjar ferramenta martelo|tenaz|forja|couro CATEGORIA ["Nome"] [molde=CHAVE]      (a ferramenta do ofício: 7.14)
python3 oficio.py efeito ITEM [CHAVE|auto] [cheio] [emprestado] [perde] [contra=TIPO]  ·  receita [TIPO chave,chave|nada]      (a faixa e a escolha dos efeitos: 7.3, 7.15, 7.16; da fase 1b, as peças de luta escolhem do catálogo do capítulo 28)
python3 efeitos.py ver ITEM [nivel=N] | lista [TIPO] [CATEGORIA]      os efeitos de luta da peça, com o número da categoria dela (28.10)
python3 oficio.py batiza ITEM|BEM "Nome" | batiza esquece "Nome"  ·  entrega [ITEM|BEM]  ·  forjar PEÇA CATEGORIA reforca=ITEM      (a receita própria, a encomenda, a peça que cresce: 43)
python3 bancada.py agora | larga ITEM                o que a bolsa já paga na bancada daqui · desfaz um laço com a peça (43)
python3 oficio.py preparo receita|ajudante|fogo|bigorna CATEGORIA "como foi"  ·  oficio.py oficina NIVEL "como foi"      (o Mestre registra)

python3 caca.py ver | sair [ERMO] [alvo=ESPECIE] [blocos=N] [com=ID,ID] [devagar] | coletar BEM [ERMO] [blocos=N] [tira=ID] [com=ID,ID] [devagar]      (procura: N de 1 a 6; coleta: N de 1 a 4; tira=: quem tira por você, 38.5; as palavras e as ordens das únicas: 33.14)
python3 caca.py contrata ID [dias=N] [jeito=manso|firme|duro [conta]]  ·  contrato.py ver      (o coletor e a escolta a soldo: 38.3)  ·  contrato.py favor ID [dias=N] "por quê"      (só o Mestre)
python3 caca.py atacar [inicio=longe|perto|colado] [vantagem=alto,cerco] | deixar | fugir
python3 caca.py luta "Nome: ordem" ["grupo: ordem"] | sangue | segue | volta
python3 caca.py conta [ERMO]  ·  caca.py povoa ERMO HABITAT [perigo=1] [vizinho=LUGAR]  ·  caca.py larga "por quê"      (só o Mestre)

python3 bichos.py lista | ver ESPECIE | ameaca ESPECIE [N] [arma=CATEGORIA] [armadura=CATEGORIA] | tracos
python3 bichos.py mede ESPECIE NIVEL CATEGORIA [N] [lutas=200] [arma=arco] [armadura=couro] [inicio=longe] [surpresa=bicho]      a régua (lutas de ensaio)

python3 itens.py ver [dono=ID] | janela ID           (com um mundo, lê o Livro dele)
python3 itens.py nova arma lança Raro "Nome" dono=ID | nova nucleo Épico "Nome" de=serpe dono=ID | dono ID PESSOA | conserta ID [N]      (com um mundo, por evento "mestre")
python3 pessoas.py padrao 50 arma=espada:Raro armadura=malha:Raro escudo=Raro
python3 luta.py nova dados/cenario_exemplo.json lutas/corredor.json  ·  luta.py roda lutas/corredor.json "Aldric: atacar o chefe agressiva" "grupo: segurar"  ·  luta.py demo      (a luta fora do mundo)
```

Cada comando da luta é um processo novo: ela volta do arquivo no ponto da rodada em que parou, seja de quem for a vez. O `ato.py luta larga` (e, na saída, o `caca.py larga`, o `masmorra.py larga` e o `viagem.py larga`: 48.5) diz o que ela já tinha feito e ficou fora do save (o PV, as feridas, quem caiu ou fugiu, o que se gastou da carga e da bolsa), para o Mestre pôr o que valer por `estado.py mestre`; a luta que já acabou não se larga: fecha, e o resultado volta ao save.

No cenário, cada pessoa veste `arma`, `arma2`, `armadura`, `elmo`, `escudo` e `pecas` (mais peças de armadura). Cada uma é o id de um item do Livro, ou um atalho para gente miúda: `["espada", "Raro"]`. O atalho de armadura veste o corpo e um elmo igual; `"elmo": false` tira o elmo. Quem é do mundo entra como `{"id": "tome"}`; um bicho, como `{"nome": "lobo 1", "bicho": "lobo"}`.

A etapa da magia (capítulos 10 a 16):

```
python3 provas.py 600 magia                          só as metas da magia na luta (capítulo 11)
python3 provas_talento.py 300 · provas_magia.py 300 · provas_criaturas.py 300      os bancos da etapa, sozinhos (o provas_mundo.py roda os três)
python3 vila_teste.py magia PASTA [inclinacao=CAMINHO]      acrescenta a etapa da magia a uma vila de teste que já existe (só por eventos; recusa rodar duas vezes)

python3 talento.py ver [ID] | mestre [ID|aqui]      o que a pessoa sabe de si · tudo (SÓ O MESTRE; `aqui`, o de quem está com ele: na praça cheia a MESA diz só o Prodígio, o Dom e o talento que já aparece)
python3 magia_mundo.py ver [ID] | estudar FEITICO com=PESSOA|escrito=ITEM|santuario|ermo [blocos=N] | voto lâmina|pobreza|socorro | laco ERMO | pacto | prece
python3 magia_mundo.py paga N pv|divida | divida N pv|osso|erva | lancar cura|bênção|seiva [alvo=ID] [paga=N] | ler maldicao|dom|peca [ALVO|ITEM] [paga=N]
python3 magia_mundo.py lancar acender|benzedura|conservar|aquietar|limpar|achar|vigiar [alvo=ID] [quem=ID] [paga=N] | lancar remendar alvo=ITEM      os truques da casa (39.2, 40.2)
python3 magia_mundo.py lancar FEITICO [alvo=...] [com=ID,ID] [pergunta="..."] [coisa="..."] [conta]      os feitiços de cena: a porta, a estrada, o ermo, a bancada, a conversa, a casa (40.2)
python3 magia_mundo.py licao                         a última lição de quem nasceu (40.6)  ·  magia_mundo.py improviso [COISA TAMANHO PARA "o que ele faz"] [em=ID] [contra=ID] [rola]      (41.6)
python3 tempero.py ver | faz BASE GANHO PERDA "o nome" [blocos=N]      o feitiço do seu jeito (40.5)  ·  python3 ensino.py combina FEITIÇO com=QUEM ...      o combinado da lição (40.7)
python3 leva_magia.py ver                            quem ensina cada feitiço novo, por lugar (SÓ O MESTRE)  ·  python3 ceu.py [LUGAR]      o céu de agora e, para o Mestre, os próximos seis blocos (41)
python3 magia_mundo.py praga ALVO [tipo=míngua] ["Nome"] [conta] | agua N | benzer ARMA [paga=N] | tratar PACIENTE [paga=N] | jornal N | compra BEM N de=QUEM [preco=P]
python3 magia_mundo.py santuario NIVEL|nada "como foi"          (o Mestre registra)
python3 alquimia.py ver | pede POCAO CATEGORIA | fazer POCAO CATEGORIA [blocos=N] [nucleo=ID] | continua [OBRA] [blocos=N] | larga OBRA
python3 alquimia.py beber POCAO:CAT|ELIXIR [alvo=ID] [maldicao=MID] | lamina [ARMA] [cat=K] | jornal N | botica NIVEL|nada "como foi"
python3 alquimia.py oleo brasa|fera [na ARMA] [CATEGORIA]  ·  fazer RECEITA CATEGORIA fogo=brando|alto  ·  beber ID atributo=Força      (43)
python3 encanto.py pedra FEITIÇO CATEGORIA [conta] [com=QUEM_SABE] [blocos=N] [fogo=brando|alto]      a pedra de feitiço (43)
python3 encanto.py ver | pede foco FORMA CATEGORIA | pede amuleto CATEGORIA | fazer foco FORMA CATEGORIA ["Nome"] | fazer amuleto CATEGORIA ["Nome"]
python3 encanto.py gravar ITEM FEITICO [para=DONO] [com=QUEM_SABE] [blocos=N] [nucleo=ID] | continua | larga OBRA | jornal N | runas NIVEL|nada "como foi"      (as palavras das únicas: 33.14)
python3 encanto.py giz PEÇA brasa|pedra|luz | gemea para=ID | santo [para=ID] | decalque ITEM | tropeco FEITIÇO | pele PESSOA FEITIÇO | mae ITEM "NOME" | nomeia ITEM [solta]      (as únicas da runa entre a gente: 33.16)
python3 maldicao.py ver [ALVO] | mestre [ALVO] | rito ALVO [MID] [paga=N] quem=CLERIGO | devolver ITEM | perdoa ALVO MID quem=QUEM_ROGOU | cumpre ALVO MID "como foi"
python3 maldicao.py poe ALVO "Nome" CATEGORIA TIPO CONDICAO [de=...] [fonte=X] [rogou=ID] "como foi" | peca ITEM "Nome" CATEGORIA TIPO [onde=LUGAR] "como foi" | lugar "Nome" CATEGORIA TIPO "como foi"
python3 mercado.py magia ["como foi"]                o Mestre abre a parte da magia do mercado (as poções, a água benta, os amuletos, os focos e o escrito)
python3 criaturas.py lista | ver ESPECIE|CHEFE | ameaca ESPECIE [N] | tracos | mede ESPECIE|CHEFE NIVEL CATEGORIA [N] | covil [ERMO] | covil poe ERMO ESPECIE [cabecas=N] [tesouro=N] [chefe=sim]
python3 caca.py sair ERMO alvo=toca                  procura a toca do covil (a rolagem é oculta)
python3 itens.py nova foco FORMA CATEGORIA "Nome" | nova amuleto CATEGORIA "Nome" | nova elixir POCAO CATEGORIA "Nome" | nova escrito CATEGORIA "Nome" feiticos=seta,luz      (com um mundo, por evento "mestre")
```

Na luta (`ato.py luta roda`, `caca.py luta`, `luta.py roda`), as ordens novas: `lancar FEITICO [cheio] [em ALVO | casa N] [sempre] [osso] [neblina|lama]` · `beber POCAO [em ALIADO]` · `usar [PECA] [em ALVO | casa N]`.
No cenário, quem não vem do mundo veste também `"foco": ["cajado", "Raro"]` e `"amuleto": "Raro"`, e pode trazer `"feiticos"`, `"tradicao"`, `"tracos"`, `"fases"` e `"carga"`; a criatura entra como o bicho: `{"bicho": "goblin"}`.


A etapa 4b (capítulos 17 a 20: as masmorras, o ladino, os povos do personagem e os dragões):

```
python3 provas_4b.py 300 · provas_masmorra.py 300 · provas_manha.py 300 · provas_povos.py 300 · provas_dragoes.py 300 · provas_fantasia.py 300
                                                     os bancos da etapa, sozinhos (o provas_mundo.py roda os seis)
python3 vila_teste.py PASTA [povo=POVO] [inclinacao=CAMINHO] [inclinacao2=CAMINHO] ...     a vila nova com o povo do personagem e a segunda inclinação (só do humano)
python3 vila_teste.py fantasia PASTA [inclinacao2=CAMINHO]      acrescenta a etapa 4b a uma vila de teste que já tem a magia (só por eventos; recusa rodar duas vezes)

python3 masmorra.py ver | descer [MASMORRA] [com=ID,ID] [ordem=ID,ID,...] [luz=tocha|feitiço|nada] [quem_luz=ID]
python3 masmorra.py ir SALA [escondido] | escutar SALA | procurar | abrir SALA|guardado [chave|gazua|grampo|força] | desarmar [N] | contornar [N|SALA] | disparar [N]      (quem=ID: quem faz; com gente na sala, sem ser visto: 47.3)
python3 masmorra.py atacar [inicio=longe|perto|colado] [passagem [quebra]] | esperar | recuar [quebra] | luta ["Nome: ordem"] ["grupo: ordem"] | pegar [tudo|prata|ITEM] | punhado
python3 masmorra.py descansar N [vigia=ID] | ordem ID,ID,... | luz [tocha|feitiço|nada] [quem=ID] | voltar | sair
python3 masmorra.py mapa [MASMORRA] | gera MOLDE "Nome" [vizinho=LUGAR] [niveis=N] [cat=K] [longe=N] | larga "por quê"      (SÓ O MESTRE)
python3 manha.py ver [ID] | chance TESTE CATEGORIA | treinar N | furtar [NOME] [ver] | multa | cepo | recado | olheiro | achado | devolve | solta "por quê"      (a sombra: 47)
python3 manha.py casaco larga=PEÇA|prata | telhado LUGAR | troca COISA em PESSOA | atras | luva | chave | esquece | cega | sombra | copo ALVO | sola | moita [bate] | pano ALVO      (as únicas da manha: 33.16)
python3 oficio.py forjar gazua CATEGORIA ["Nome"] [blocos=N] · forjar armadura MATERIAL CATEGORIA "Nome" talhe=miúdo|para=ID · ajustar ITEM para=ID (recorta o talhe)
python3 mercado.py masmorra ["como foi"]             o Mestre abre a parte da masmorra da loja (a tocha e a gazua)
python3 povos.py lista | ver POVO
python3 dragoes.py lista | ver TIPO IDADE | ameaca TIPO IDADE [arma=CAT] [armadura=CAT] | mede TIPO IDADE NÍVEL CATEGORIA [homens=4] [lutas=200] [covil=sim|nao] [dorme=sim]
python3 dragoes.py covil [LUGAR] | covil poe LUGAR TIPO IDADE "Nome" [vila=LUGAR] [tesouro=N] [dorme=DIAS]      (SÓ O MESTRE)
```

Na luta, ninguém dá ordem nova: o golpe pelas costas (18.9) sai sozinho para quem tem a manha de Treinado contra o lado surpreendido; a fase "foge" (20.3) é do dragão que voa.
No cenário, quem não vem do mundo pode trazer `"tracos": ["vê no escuro"]` (e `"resiste a veneno"`) e `"coragem"`; o dragão entra como o bicho: `{"bicho": "dragão-da-serra-jovem", "nome": "o Tição", "pv": 350}`.

**A etapa final (o mundo novo; capítulos 21 a 27):**
```
python3 gera.py PASTA [semente=N]                    o mundo novo inteiro numa pasta nova (o de verdade: motor10/mundo/, semente 5)
python3 provas_build.py [N] [medir | bn1 ... bn13]      as provas da build do nascimento e da criação (BN1 a BN13: 27.1 e 27.2)
python3 cria.py ofertas [berco=LETRA | curto] | perguntas | nasce "1a.2c.3e.4b.5h.6a" nome=NOME | reabre | herdeiro PID | herda      (curto: a mesma oferta enxuta, uma linha por povo, por berço e por build)
python3 viagem.py ver | ir DESTINO [com=ID,ID] | pagar | atacar [inicio=] | fugir | luta "Nome: ordem" | segue | volta | acampa N | larga "por quê"
python3 regiao.py ver | estradas [LUGAR] | anda N (só sem personagem)
python3 gente.py ver PID | quem [LUGAR] | lembra PID "fato" PESO [de=QUEM]
python3 porta.py ver | faz [JEITO] [calma] | larga   quem bateu à porta: o pedido, a chance, o que falta (44)
python3 gente.py dar PID ITEM  ·  python3 dons.py titulo NOME|nenhum  ·  python3 nome_lamina.py [mestre]      a peça dada · a alcunha que vale · o livro das peças dele no mundo (mestre: SÓ O MESTRE; 45)
python3 desafeto.py ver | mestre                     quem lhe quer mal · SÓ O MESTRE: quando cada um volta (46.2)
python3 caminho.py [ver] | mostra | prova            a missão da classe: os três elos · o trabalho diante do mestre · a prova de ofício (46.3)
python3 noticias.py ver [LUGAR] | todas (SÓ O MESTRE)
python3 caixa.py ver | responde XID LETRA | pergunta XID
python3 missoes.py ver | toma MID [mesmo] | entrega MID | larga MID
python3 frentes.py ver | investigar FID | mestre (SÓ O MESTRE)
python3 rivais.py ranking | ver PID | leilao | lance ITEM PRATA | mestre (SÓ O MESTRE)
python3 diretor.py pauta (SÓ O MESTRE) · python3 historia.py SEMENTE (só olha) · python3 nomes.py gente POVO N · python3 conta.py afina | confere
python3 etapa310.py entrada | ver                    a entrada da etapa do Dia 310 no save, uma vez só (SÓ O MESTRE: 38.7, 39.9), e só depois dela python3 cria.py reabre · ver: se já rodou (não grava)
python3 mare.py ver                                  quanta gente sabe magia, por lugar (não grava: o capítulo 39) · python3 provas_mare.py [N]
python3 provas_regiao.py · python3 provas_ano.py [SEMENTES] [robos=N]
```

**Os bancos da equipe do Dia 310** (cada um sozinho; `[N]` são as lutas ou as vidas por linha):
```
python3 provas_leitura.py [N] [le1 ...]              a leitura da luta: LE1 a LE15 (3.18 a 3.20)
python3 provas_catalogo.py [N] [so=CT1,HB17]         nenhuma habilidade muda: CT1 a CT19, HB17, HB18 (29.12)
python3 provas_evolui.py [N] [ev1 ...]               o jeito e a trança: EV1 a EV19 (29.13)
python3 provas_veio.py [N] [ve1 ...] | guarda N fora      o veio da única: VE1 a VE12 · mede de novo o que ficou velho (33.17)
python3 provas_feiticos.py [N] [fe1 ...]             a segunda leva da magia: FE1 a FE16 (40)
python3 provas_ceu.py [N] [ce1 im1 ...]              o céu e o improviso: CE1 a CE9, IM1 a IM7 (41)
python3 provas_novas.py [N] [nv1 ...]                as 19 técnicas, os gestos e a Hora Certa (42)
python3 provas_bancada.py [N]                        a bancada inteira: BA1 a BA14 (43)
python3 provas_porta.py [N]                          a porta e quem bate (44)
python3 provas_nome.py [N]                           o nome na lâmina: NO1 a NO15 (45)
python3 provas_duelo.py [N] [so=DU1,DU8]             o duelo, quem volta e a missão da classe: DU1 a DU18 (46)
python3 provas_sombra.py [N]                         a boca da escada, o gesto escondido e a mão na bolsa (47)
python3 provas_acertos.py [N] [ac1 ...]              os acertos: AC1 a AC12; a AC7 dá cada comando escrito neste livro (48)
```
Com `MOTOR10_SEM_LEITURA=1` na frente, os bancos que jogam a luta parada a parada (`provas_luta_cli.py`, `provas_masmorra.py`, `provas_build.py`) andam mais depressa: a luta é a mesma.

## 50. A VARIEDADE (a etapa das 16 áreas)

Este capítulo é o índice da etapa. A regra inteira de cada área está em `projeto/etapa_variedade/regras/`. Para consultar, faça grep no arquivo da área e leia só o trecho. Nunca abra todos.

Tudo aqui só vale no mundo que recebeu a etapa (`python3 etapa_variedade.py entrada`, uma vez só). Sem ela, valem os capítulos 1 a 49 como estão. Onde um capítulo antigo diz "(com a variedade: ..., cap. 50)", é este que manda no mundo que a recebeu.

O que o personagem não sabe sai como "?" na tela e fica "?" na boca do Mestre. O que ele já descobriu está no caderno (`caderno.py ver`).

Os arquivos com SO_O_MESTRE no nome guardam o segredo da história. Nada deles vai ao jogador.

### 1. Materiais
Há 54 matérias de nome, além das ligas. Cada uma tem uma essência, um defeito, um jeito de trabalhar com dois lados e gente que a quer. Só entra na obra quando se diz (`materia=NOME`).
Comandos: `python3 materiais.py olha NOME`, `python3 materiais.py prova NOME`, `python3 materiais.py aqui`.
Regra: `projeto/etapa_variedade/regras/01_materiais.md` e `01_materiais_mundo.md` (achar, tirar, ligas, comprar).

### 2. Efeitos das peças
Há 24 efeitos novos que mudam a regra da luta, cada um com defeito e resposta. Duas peças certas no mesmo corpo conversam. Há doze estados (molhado, gelado, preso e outros) que reagem entre si. A Rara lembra, a Única tem nome, a Lendária dita um decreto.
Na luta: `chamar`, `apagar`, `juntar` e `soltar`. Fora dela: `python3 reacoes.py ver IID`.
Regra: `02_efeitos.md`, `02_estados.md` e `02_marcas.md`, na mesma pasta.

### 3. Monstros, chefes e núcleos
Cada espécie se quebra por uma essência, e há espécies novas. Quatorze chefes têm nome, partes que mudam com o jeito de matar, e quatro fins (matar é só um). O núcleo de um corpo Épico ou maior tem um poder que se chama, um que fica ligado e uma vontade que cobra.
Comandos: `python3 feras.py`, `python3 chefes.py chefe K`, `python3 nucleos.py ver`.
Regra: `03_feras.md`, `03_chefes.md` e `03_nucleos.md`.

### 4. Ofícios
A obra Épica, Única ou Lendária pede matéria de nome da categoria ou um núcleo. Só a Mítica exige núcleo, e ela se faz numa saga de sete portas. O núcleo se assenta de três jeitos. A obra para em alguns marcos e pergunta. Há gole, flechas, bainha e outras obras pequenas.
Comandos: `python3 forja_alta.py ver`, `python3 forja_alta.py saga`, `python3 forja_alta.py faz COISA`.
Regra: `04_obra.md`, `04_outros_oficios.md` e `04_saga.md`.

### 5. Armas
Cada família de arma tem um jeito que muda a luta, e há 8 tipos finos. Quem tem mão 2 ou mais usa o jeito. O inimigo que conhece a arma responde. A arma fala uma essência por vez.
Na luta, a ordem vem escrita nas ordens de agora. Fora dela: `python3 armas_var.py le CORPO`.
Regra: `05_armas.md`, `05_armas_essencias.md` e `05_armas_olho.md`.

### 6. Equipamentos
Roupa e foco com essência falam em três níveis: sussurro, voz e lei. Três peças da mesma essência fazem coro. Há cortes de roupa, farda, brasão e ferramenta com voz na bancada. O preço se diz antes.
Comandos: `python3 vestes.py veste`, `python3 vestes.py fala IID baixo`.
Regra: `06_equipamentos.md`, `06_equipamentos_coro.md` e `06_foco_ferramenta_passos.md`.

### 7. Magia
O chão, o céu, o lugar e a roupa puxam ou engolem o elemento do feitiço. Dá para cortar a palavra de quem lança, há 27 feitiços novos, e a magia forte deixa resto.
Comandos: `python3 elementos.py`, `python3 elementos.py prova LUGAR`; na luta, `cortar NOME` e `espreitar NOME`.
Regra: `07_elementos.md` e `07_magia_var.md`.

### 8. Habilidades ativas
Gestos novos para lutar, forjar, coletar, viajar e falar, cada um com custo e hora ruim. Fora da luta, ele só usa os que leva, e a troca vale depois de dormir. Dá para criar o próprio.
Comandos: `python3 ativas.py`, `python3 ativas.py usa NOME` (com `vai` no fim, paga e rola). Na luta, `chamar PALAVRA`.
Regra: `08_ativas.md` e `08_ativas_mundo.md`.

### 9. Habilidades passivas
Há passivas que mudam uma regra, passivas do corpo e combinados que rendem por semana, com sinal de perigo antes da perda. As de regra e os combinados têm vaga própria.
Comandos: `python3 passivas.py ver`, `python3 passivas.py aprende K`, `python3 passivas.py aceita K`.
Regra: `09_passivas.md` e `09_passivas_renda.md`.

### 10. Classes
Quando a classe firma, o jogo faz uma pergunta sobre como a pessoa vive, com dois lados. A escolha é para sempre. Cada lado tem dom, dever e inimigo.
Os comandos são os de `ramos.py`.
Regra: `10_ramos.md`, `10_lados_mundo.md`, `10_ramos_chao.md`, `10_ramos_oficio.md` e `10_ramos_rua.md`.

### 11. Luta
No meio da luta se fala, e a hora decide. Dá para pegar vivo e escolher o destino do preso. O chão se usa, há objetivo que não é matar (passar ou segurar), o inimigo tem jeito, motivo e plano, e quem escapa pode voltar.
Na luta: `Nome: falar JEITO com ALVO`, `de chapa`, `amarrar NOME`. Fora dela: `python3 indole.py presos`, `python3 cena.py lugar`.
Regra: `11_luta.md` e `11_indole.md`.

### 12. Reinos
Quatro reinos em volta de Belogar, cada um com lei, moeda e cidades próprias. O nome chega antes da terra, por sinais. Há mesa dos reinos, guerra, pontes, cidadania e terra.
Comandos: `python3 reinos.py ver`, `python3 reinos.py servico`.
Regra: `12_reinos.md`, `12_reinos_leis.md`, `12_reinos_mesa.md` e `12_reinos_vida.md`.

### 13. Lugares e exploração
Dezoito lugares com regra própria, sempre com sinal e aviso antes do golpe, e com preparo que diminui o risco. Há veios disputados, quem vai no seu lugar, e masmorras com passado e mais de um fim.
Comandos: `python3 terras.py`, `python3 terras.py olha K`.
Regra: `13_terras.md`, `13_terras_passado.md` e `13_veios.md`.

### 14. Gente
Cada pessoa quer, teme, esconde, deve e tem um limite. Mágoa e favor duram e voltam. A mesma notícia muda conforme quem conta e quantas estradas andou.
Comandos: `python3 alma.py cena`, `python3 alma.py entre PID`, `python3 alma.py repara PID`.
Regra: `14_alma.md`, `14_lacos.md` e `14_boca.md`.

### 15. Cenas, missões e arcos
Há missão com motivo escondido, complicação e vários fins, e casos que se investigam por pistas. Perder não acaba o jogo: cativeiro, cela, dívida, osso torto, sem oficina e degredo, sempre com saída.
Comandos: `python3 tramas.py ver`, `python3 tramas.py quedas`.
Regra: `15_tramas.md`, `15_casos.md` e `15_quedas.md`.

### 16. Oficina, marca e legado
A casa do ferro cresce em cinco degraus, com cantos, gente, balcão e visitas. A marca ganha fama e imitador, a peça vendida volta em história, e o aprendiz e a escola ficam quando ele morre.
Comandos: `python3 oficina_viva.py ver`, `python3 oficina_viva.py casa sobe` (com `sim`, paga).
Regra: `16_oficina_viva.md`, `16_marca.md` e `16_legado.md`.

## 51. A parceria de ferreiro com uma guilda (o jogador, Dia 443)

- **Com quem:** uma das 6 guildas do mundo que tenha líder vivo. Uma parceria por vez.
- **Como entra:** um pedido GRANDE ao líder, pela fala (30), falando do ofício. O "não" vale no dia. O sim com um preço só começa depois do preço acertado.
- **As Incomuns:** até 3 a cada 28 dias; o primeiro pedido vem ao fechar. São do que os membros vivos têm em uso e a forja faz, até o Incomum; primeiro o pior, e só o que a mão dele acerta (a régua da 43). Pagam 60% do valor da peça pedida, sem passar pelo balcão. Peça melhor serve, pela mesma paga.
- **A Rara:** no máximo 1 a cada 56 dias, a primeira 56 dias depois de fechar. O grupo compra a matéria na loja da sede e o líder a guarda até ele buscar; a mão de obra é 25% do valor. Sem a matéria na loja, não há pedido.
- **A prata** sai da bolsa dos membros (primeiro de quem recebe), e cada um promete no máximo 60% do que tem. Sem bolsa, não há pedido. Nenhuma prata e nenhuma matéria nascem.
- **O prazo** vai até a véspera do pedido seguinte. Peça não entregue: −2 com o líder, cada uma, e a matéria da Rara que não foi ao fogo volta. Dois prazos perdidos, seguidos ou não, acabam a parceria.
- **A morte:** morto quem ia receber, o pedido dele cai sem falha; morto o líder, a parceria acaba.
- **A matéria que se perde no fogo** (o jogador, Dia 443: "2a"): o grupo arca com ela, é o risco da encomenda.

O motor: `parceria.py`. As provas: `provas_parceria.py` (PC1 a PC21), numa cópia do save.

## 52. O ritmo do mundo (o jogador, Dia 444: "pelo menos a cada 7 dias acontecer 3 eventos grandes")

- **O piso:** pelo menos 3 eventos grandes a cada 7 dias, contados do dia em que a regra entrou. Conta o passo ou o fim de uma frente, a janela do mundo e a caravana. O fio do personagem não conta: é só dele.
- **Quando falta:** no 3º, no 5º e no 7º dia da semana o motor confere se já houve 1, 2 e 3. Se falta, o acaso do mundo escolhe: uma frente anda um passo (peso 3), nasce uma frente nova com o primeiro sinal (3), um lugar reage e uma frente recua (2), uma caravana grande leva matéria de uma praça a outra (2). O jeito que já saiu na semana só volta se não houver outro.
- **Perto dele:** o primeiro da semana é a até 2 estradas do personagem, se houver o que acontecer ali.
- **Os freios:** o ritmo nunca causa o 6º passo (o desfecho só vem pelo dado da frente: 25.1); não mexe em frente que andou há menos de 7 dias; não faz nascer outra com 12 vivas. Nenhuma prata e nenhuma matéria nascem.
- O motor: `ritmo.py`. As provas: `provas_ritmo.py` (RT1 a RT6), numa cópia do save.

## 53. Os consertos da revisão de fora (02/01/2027; um revisor jogou 3 partidas e deu nota 5,5)

### 53.1 Os combinados, os prazos e o fechar do turno (o conserto 1)

- **Os COMBINADOS VIVOS.** Favor devido, promessa, recusa ou nota do Mestre que ainda vale. O Mestre guarda com `combinados.py novo TIPO "texto" [ate DIA]`. Todo RETOMAR traz a lista inteira, sem corte. **Só sai quando o jogador mandar:** `combinados.py sai N "o que o jogador disse"`; sem a palavra dele, o comando recusa. O que saiu fica guardado no `combinados.json`, com o motivo.
- **Os PRAZOS DOS PRÓXIMOS 7 DIAS.** O motor junta sozinho, em todo RETOMAR: o pedido da caixa, a encomenda aceita, a missão tomada, a promessa, o fiado, o duelo marcado e o combinado com dia. A missão do quadro daqui que ninguém tomou aparece só como aviso.
- **O `fecha` recusa o prazo calado.** Prazo do personagem que vence em até 3 dias tem de ter virado pergunta ao jogador: a pergunta leva a chave entre colchetes ("[cx0031] ...", "[h468] ...", "[c3] ..."). Respondida, o prazo está visto e não trava de novo. O aviso do quadro não trava.
- **O segundo `fecha` não apaga o primeiro.** O turno sem fato próprio (só conversa) repete, inteiros, o resumo e os fatos do turno de antes. E cada turno fechado fica guardado em `turnos/turno_NNNN.md`; nenhum `fecha` escreve por cima.
- **A peça em uso nunca se corta na MESA.** Saem todas; o corte (10), se houver, é só do que está na guarda, e a linha diz quantas ficaram de fora.
- **Um número só por pergunta.** A pergunta nasce com o primeiro número livre e fica com ele na MESA, no RETOMAR e no save até ser respondida. O `fecha` não renumera. (Só na criação, antes de alguém nascer, as perguntas voltam a 1, 2, 3.)
- O motor: `combinados.py` e `turno.py`. As provas: `provas_consertos.py c1` (19 conferências), num mundo de rascunho.

### 53.2 O dado e a justiça (o conserto 2)

- **O livro dos dados.** `dados.jsonl`, no save, só cresce. Cada dado rolado (teste solto, fala, prova, obra) e cada resposta do jogador entram nele na hora, com o turno, o dia e a conta inteira. O `fecha` limpa o caderno do turno; o livro fica. O dado oculto entra com a marca `oculto`.
- **A mesma tentativa não se rola duas vezes.** No `teste.py`, a mesma pessoa, o mesmo atributo e o mesmo feito não se repetem com o relógio parado: o comando recusa. Para tentar de novo, o tempo anda ou a situação muda de verdade. Fechar o turno com `parado` não libera.
- **O teste solto treina o atributo uma vez por bloco.** O segundo teste do mesmo atributo no mesmo bloco rola e vale, mas não treina; a tela diz.
- **A mão do Mestre aparece.** Todo `estado.py mestre` que mexe em prata, nível, vida, experiência ou item sai no RETOMAR, à vista do jogador, com a marca **DO MESTRE** e a quantia ("prata de Ferroem: +50 (de 388 para 438)"). A luta largada (`ato.py luta larga`) também, com o que ficou de fora.
- **Save não se volta para rolar de novo.** O dado rolado vale, bom ou ruim. Voltar o save (uma cópia, um commit antigo) para repetir um dado é trapaça do Mestre e não se faz. Se o save aparece mais velho do que o livro dos dados, o motor escreve uma linha VOLTOU no livro e avisa na tela. Conserto de save quebrado é outra coisa: faz-se com `confere.py` (53.3), e o Mestre diz ao jogador.
- O motor: `estado.py` (guarda_dados, mao_diz), `teste.py`, `turno.py`. As provas: `provas_consertos.py c2` (14 conferências).

### 53.3 Proteger o save (o conserto 3)

- **Dois comandos não gravam ao mesmo tempo.** Todo comando pega a trava do save ao abrir e fica com ela até acabar. O segundo espera até 20 segundos; se o primeiro não acaba, sai com uma frase ("OUTRO COMANDO ESTÁ MEXENDO NESTE SAVE") e nada muda. A trava é a própria pasta do save (nenhum arquivo nasce) e some sozinha se o comando morrer.
- **O erro de arquivo sai em português.** Arquivo do save que falta, que não abre ou que veio quebrado dá uma frase que diz qual é e manda ao `confere.py`; disco cheio e falta de permissão também. Só o defeito de programa mostra a pilha do Python, com uma frase antes.
- **`python3 confere.py`** só lê: diz se cada arquivo abre, se o registro de eventos está inteiro e se o save bate com o registro (ele refaz o mundo inteiro dos eventos, em 2 segundos, e compara).
- **`python3 confere.py conserta`** conserta: refaz do registro o arquivo que quebrou ou sumiu (relógio, lugares, gente, itens, mundo); corta a última linha cortada do registro e do livro dos dados; refaz o caderno do turno com as perguntas do RETOMAR; tira os restos de gravação interrompida. Antes de mexer, guarda uma cópia do que havia em `quebrados/N/`.
- **Se a última linha do registro veio cortada**, o evento dela se perdeu: o save volta ao fim do último evento inteiro, e o Mestre refaz o último comando (o dado já rolado está no `dados.jsonl` e vale).
- **O que não volta do registro:** os dados e as notas do turno que estava em curso, e o `combinados.json` (esse se recupera do git). O registro quebrado no meio também não se conserta sozinho: recupera-se o `eventos.jsonl` do git.
- **O Mestre conta ao jogador** todo conserto de save, no mesmo turno.
- O motor: `confere.py`, `estado.py` (trava, le_eventos). As provas: `provas_consertos.py c3` (15 conferências).

### 53.4 O gasto e a tela (o conserto 4)

- **A MESA curta, até 8 KB.** O `turno.py abre` mostra (e grava na `MESA.md`): a ficha curta (quem é, o corpo, as feridas, a ficha de luta, TODAS as peças em uso, a carga), a prata do turno, as perguntas abertas, os prazos, e de cada parte da MESA **só o que mudou desde o turno anterior**. O que não mudou fica numa linha com o nome das partes. Nunca se cortam: a ficha, as peças em uso, as perguntas, os prazos, as rolagens ocultas e as notas do Mestre.
- **O resto, por busca.** `turno.py abre parte NOME` traz uma parte inteira (mercado, oficina, caça, magia, quadro, notícias, estradas, mestre). `turno.py abre inteira` traz tudo (fica também em `MESA_INTEIRA.md`).
- **A prata fecha.** O RETOMAR e a MESA trazem a linha "A prata do turno": começou com quanto, a cama, a comida e cada outro gasto ou ganho somado por tipo de ato, e acabou com quanto.
- **O GUIA em duas partes.** O `GUIA_MUNDO.md` é a cola curta (até 8 KB), lida inteira ao abrir. Os capítulos moram no `GUIA_CAPITULOS.md` e saem por busca: `python3 guia.py PALAVRA` (sem palavra, a lista).
- **A mensagem do turno.** As perguntas vêm NO TOPO; depois a VOZ, a CENA, o MUNDO, os dados e a prata. A cena não se encurta (as regras de tamanho seguem as do capítulo "A CENA E O MUNDO").
- **No máximo 3 dias de jogo por mensagem.** No terceiro dia o Mestre fecha o turno e pergunta. A MESA conta os dias do turno e manda parar; o turno que passa de 3 dias fica marcado no RETOMAR, à vista do jogador. Ordem longa do jogador vira vários turnos de até 3 dias.
- **`COMO_JOGAR.md`:** uma tela, para o jogador.
- O motor: `turno.py` (mesa_curta, prata_do_turno, parte), `guia.py`. As provas: `provas_consertos.py c4` (18 conferências).
