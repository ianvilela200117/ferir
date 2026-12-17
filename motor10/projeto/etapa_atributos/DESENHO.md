# A etapa dos atributos: o desenho (o contrato)

**O pedido do jogador** (turno 35, Dia 157): o caminho mais largo (cada caminho com três atributos), mas os seis atributos são poucos e simples demais; quer um sistema mais complexo, como o do save do Ferir (SATISFY v5.2, Parte IV), com vários atributos mudando com o que se faz.
**As respostas:** A1a (os doze do Ferir, nos quatro grupos), A2a (sobem pelo nível, no caminho largo, e pelo uso, cada ponto custando mais), A3a (o peso como hoje: o bônus é o atributo ÷ 10), A4b (o turno 35 espera a etapa).
Este arquivo é a regra que vale; o número exato de cada tabela mora numa página (`tabelas_atributos.py`) e o banco o julga. Onde este desenho diz um NOME, um CAMPO ou um PRINCÍPIO, vale letra por letra.

## 0. Os princípios (o que a etapa não pode quebrar)

1. **A luta não muda.** Os seis de hoje fazem na luta exatamente o que fazem (PV, fôlego, acerto, Defesa, força do golpe, iniciativa, resistência, firmeza, o que a arma pede). Nenhum atributo novo entra na conta do golpe. O `provas.py 600` sai **114 de 114** e o `estresse.py 1500` sai igual, linha por linha, com gente que tem os doze (os seis novos não mexem em nada da luta).
2. **A Lei do Valor não anda.** A Afinidade que entra na forja, no couro e no ajuste segue sendo a da lei (a do nascimento e a do Mestre: `nivel.afinidade_lei`): nem o ponto do nível nem o ponto do uso entram nela. A escada de 10.8 e a Lendária de 1 em 4 não mudam (NV5 e NV6 passam).
3. **Ninguém perde o que tem.** Os seis de hoje de cada pessoa ficam com o valor que têm. Nenhum teste que hoje usa um atributo passa a usar outro: os novos ganham **portas novas** (o que hoje não tem atributo, ou tem um número fixo) e **somam por cima** onde o desenho diz, nunca trocam.
4. **O item decide.** O bônus é o atributo ÷ 10, como hoje (A3a). Os novos dão pouco por ponto; o que cresce é a variedade, não o poder.
5. **Cada fato num lugar só; só o `estado.py` grava; todo número numa página; a prata não nasce.** O preço que o Carisma e a Astúcia mexem é prata que muda de mão, nunca prata nova.
6. **O save abre.** A pessoa sem os seis novos ganha-os numa entrada única (o evento `entrada` da etapa: seção 6), pelo dado do mundo; o save que não passou pela entrada recusa a regra nova com a frase que diz rodar a entrada.

## 1. Os doze, em quatro grupos

`tabelas.ATRIBUTOS` passa a ter doze, nesta ordem (os seis de hoje primeiro, na ordem de hoje, para nada que conta por índice mudar): **Força, Agilidade, Vigor, Vontade, Percepção, Afinidade, Inteligência, Sabedoria, Carisma, Astúcia, Empatia, Sorte**. Os grupos (para a ficha e a MESA): CORPO (Força, Agilidade, Vigor) · MENTE (Inteligência, Sabedoria, Percepção) · PRESENÇA (Carisma, Astúcia, Empatia) · ESPÍRITO (Vontade, Sorte, Afinidade).
A soma de nascimento dos seis novos não mexe na soma dos seis de hoje (os 340 do personagem seguem 340 nos seis de hoje). O teto é 100, como hoje.

## 2. As portas novas (onde cada atributo novo entra)

Todas pela conta de sempre (o bônus é o atributo ÷ 10), com o número na página. **"Soma por cima"** quer dizer: entra como um termo a mais no que já existe, com o valor de hoje para quem tem o atributo em 50 (o termo é (atributo − 50) ÷ 10, arredondado para baixo, de −2 a +5): quem é mediano fica igual a hoje.

| Atributo | Onde entra (a porta) |
| --- | --- |
| **Inteligência** | **a receita:** quantos efeitos a receita da forja e do couro guarda (hoje um número fixo): o de hoje mais (Inteligência − 50) ÷ 20, para cima ou para baixo, nunca abaixo de 2 · **o estudo:** os blocos para aprender um feitiço, uma receita da alquimia ou do encanto e o ensino de um mestre caem 2% por ponto acima de 50 (até −40%) · **investigar** uma frente: soma por cima · **a alquimia e o arcano** (fora da Lei do Valor): soma por cima no teste da leva e na conjuração do arcano |
| **Sabedoria** | **a fé e o verde:** soma por cima na conjuração · **tratar a ferida** (o tratamento e a cura de quem trata): soma por cima · **a estrada:** acampar e dormir no chão tiram 1 de cansaço a mais por bloco a cada 20 acima de 50 · **a comida que estraga** na carga: 1% a menos por dia a cada 20 acima de 50 |
| **Carisma** | **vender:** a loja paga 1% a mais a cada 5 acima de 50 (até +10%; abaixo de 50, a menos, até −5%); a prata sai da loja: nunca nasce · **quem vai junto:** a paga que o companheiro pede cai 5% a cada 10 acima de 50 · **a opinião:** o fato bom que a cena grava pesa +1 com Carisma 70 ou mais · **a conversa** (`fala.py`): o jeito manso usa o Carisma (hoje a Vontade: soma por cima) |
| **Astúcia** | **comprar:** os 10% a mais da loja caem 1% a cada 5 acima de 50 (até 0%) · **o furto e o engano** da manha: soma por cima · **a conversa:** o jeito esperto (a barganha, a mentira) usa a Astúcia · **fugir** na estrada: soma por cima |
| **Empatia** | **aprender com um mestre:** soma por cima no teste e nos blocos do ensino (com a Inteligência) · **o pedido ganho bem** (a gente que pede e lembra): o peso do fato bom de quem foi ajudado +1 com Empatia 70 ou mais · **ler o querer:** quem tem Empatia 70 ou mais vê, na MESA, o querer da semana de quem está à frente dele, em palavras |
| **Sorte** | **o achado:** a coleta que passa rende 1 a mais com chance (Sorte − 40) ÷ 400 por bloco; o tesouro e o despojo, a mesma chance de 1 de matéria a mais da categoria · **o raro do mundo:** a chance do dom que desperta e do dom raro, o peso de quem tem Sorte 70 ou mais, vezes 1,5 · nunca na luta |

**Fora das portas** (ditos aqui para ninguém pôr): a luta, a Lei do Valor, o PV e o fôlego, a iniciativa, a firmeza contra a magia, o preço de tabela das peças.

## 3. O caminho largo (o ponto do nível)

O ponto do nível vai a um dos **três** atributos do caminho do feito que fechou o nível (`tabelas_dons.PARES` vira `TRIOS`), dentro da **metade** e do **teto de 100**, como hoje; a ordem do jogador (`nivel.py par forja=Vigor`) segue valendo, agora entre três.

| Caminho | Os três | Caminho | Os três |
| --- | --- | --- | --- |
| fio | Agilidade · Força · Astúcia | cura | Sabedoria · Empatia · Vontade |
| haste | Força · Vigor · Percepção | encanto | Afinidade · Inteligência · Vontade |
| peso | Força · Vigor · Vontade | arcano | Inteligência · Afinidade · Vontade |
| tiro | Agilidade · Percepção · Vontade | alquimia | Inteligência · Sabedoria · Afinidade |
| **forja** | **Força · Vigor · Percepção** (a resposta c: a Percepção é o olho do metal) | manha | Agilidade · Astúcia · Percepção |
| couro | Agilidade · Vigor · Percepção | fé | Vontade · Sabedoria · Carisma |
| caça | Percepção · Agilidade · Sabedoria | verde | Sabedoria · Vigor · Percepção |
| coleta | Percepção · Vigor · Sabedoria | pacto | Vontade · Afinidade · Astúcia |
| comércio | Carisma · Astúcia · Percepção | a estrada | Vigor · Percepção · Sabedoria |
| a luta | o par da arma e a Vontade (sem arma: Força · Vigor · Vontade) | a missão e o feito do cânone | **qualquer um dos doze** |

**A metade** continua: nenhum atributo recebe mais da metade dos pontos de subida postos, arredondada para cima. Com três por caminho ela quase não trava mais. O Couro de Bigorna e o Sangue Largo seguem como são.

## 4. O uso (o que se faz molda quem faz)

Cada atributo tem um **treino** (`treino_at.X`, de 0 para cima), como a maestria tem o dela. **Ganha treino quem faz**, num evento do gravador, no mesmo evento do ato:

| O que se faz | Treina (1 por bloco, salvo dito) |
| --- | --- |
| o bloco de bancada (forjar, o couro, o conserto, o jornal, o ajuste) | os três do caminho do ofício (a forja: Força, Vigor, Percepção) |
| escolher os efeitos da peça, pôr a receita | Inteligência, 2 por escolha |
| o bloco de estrada, acampar | Vigor, Percepção, Sabedoria |
| o bloco de coleta e de caça | os três do caminho (coleta, caça) |
| treinar uma arma; a rodada de luta | os três da luta (no máximo 6 por luta) |
| o estudo, o ensino com um mestre | Inteligência, Empatia |
| a prece, o rito, a cura | Sabedoria, Vontade |
| vender e comprar (por dia de negócio, não por peça) | Carisma, Astúcia |
| a conversa da `fala.py` | o atributo do jeito usado |
| **todo teste rolado com um atributo** (`teste.rola`) | aquele atributo, 1 |
| o achado da Sorte que acontece | Sorte, 1 (a Sorte só sobe assim, pela missão e pelo cânone) |

**O preço de cada ponto sobe** (A2a): passa-se de V para V + 1 quando o treino acumulado desde o último ponto chega a `CUSTO(V)`, que dobra a cada 10 pontos: perto de 10 em 40, 20 em 50, 40 em 60, 80 em 70, 160 em 80, 320 em 90 (a página diz os números; o banco os afina). O teto do uso é 100.
**O uso não entra na Lei do Valor** (princípio 2) e **mora à parte** (`marca.uso`: quanto cada atributo já ganhou pelo uso), como os pontos de subida moram em `marca.postos`: a ficha mostra o atributo inteiro; a lei lê o atributo menos o que veio da subida e do uso.
**Quem ganha uso:** quem age bloco a bloco pelo gravador (o personagem, quem vai junto, quem o Mestre faz agir). O querer da semana dos nomeados e a conta rápida dos rivais não passam blocos: não ganham uso (crescem pelo nível, como hoje). A MESA diz a linha "Percepção 46 → 47 (pelo uso: a bancada)" no turno em que o ponto vem.

## 5. A ficha e a MESA

A ficha mostra os doze nos quatro grupos, numa linha por grupo, com o bônus; o treino de cada um só no `nivel.py ver` (não na MESA). A MESA ganha no máximo **0,4 KB**. O SÓ O MESTRE não ganha nada.

## 6. A entrada (o save de hoje ganha os seis novos)

Um comando que só acrescenta, uma vez, num evento `entrada` (recusa rodar duas vezes): `python3 atributos.py entrada`.
- **A gente do mundo** (os nomeados, os rivais, quem nasceu do gerador): os seis novos pelo dado do mundo (`estado.sorte`, chave por pessoa), em volta de **45**, com o **papel** puxando (a página diz, papel a papel, os dois que sobem: a taverneira Carisma e Empatia, o velho Sabedoria e Inteligência, o mercador Astúcia e Carisma, o clérigo Sabedoria e Empatia, o ferreiro Inteligência e Sabedoria, o guarda Astúcia e Sabedoria, o ladino Astúcia e Sorte...), mais os pontos do nível pelo molde. Os seis de hoje não mudam.
- **O personagem:** os seis novos pelo dado do mundo, pelo berço (o ferreiro: Inteligência e Sabedoria), **e o que os dias vividos lhe deram:** o uso retroativo lido do registro de eventos (os blocos de bancada, de estrada, de coleta, os testes rolados, as escolhas de efeito, os dias de venda), pela mesma régua de custo, nos doze. A saída vai inteira para `mundo/saidas/entrada_atributos.txt`, com a conta de cada atributo (de onde veio cada ponto).
- **O ponto do nível 11 que espera** é posto depois da entrada, pela regra nova (o jogador escolhe entre os três da forja, ou a ordem dele vale).

## 7. As metas do banco (`provas_atributos.py`, no `provas_mundo.py`)

| Meta | O que mede | Faixa |
| --- | --- | --- |
| AT1 a luta não muda | `provas.py 600` e `estresse.py 1500` com gente de doze atributos | 114 de 114; a saída do estresse igual linha por linha |
| AT2 a lei não anda | NV5, NV6 e a escada de 10.8 com uso e subida ligados | passam como hoje; a Afinidade da lei de quem forja 1 ano é a do nascimento |
| AT3 ninguém perde | todo teste de hoje, com gente mediana (os novos em 50): o número é o mesmo de antes | igual, teste por teste |
| AT4 o uso anda, devagar | o ferreiro que forja 4 blocos por dia por um ano: quanto sobem Força, Vigor, Percepção; o que vende 1 dia por semana: Carisma e Astúcia | a Percepção de 45 chega a 60 a 75; a Força de 68 sobe 2 a 6; nenhum passa de 100; quem não faz, não sobe |
| AT5 a prata não nasce | vender e comprar com Carisma e Astúcia 90, um ano | a prata do mundo fecha; a loja sem prata não paga mais |
| AT6 o Carisma não é mina | o robô vendedor de Carisma 90 contra o de 50, 120 dias | rende até 10% a mais na venda, nunca acima da meta de hoje de forjar para a loja |
| AT7 o caminho largo | o ponto vai a um dos três; a metade e o teto; a missão a qualquer um dos doze; a ordem do jogador | a conta exata |
| AT8 a entrada | numa cópia do `mundo/`: os seis de hoje iguais em todos; os seis novos nascem em todos; a segunda vez recusa; o personagem com o uso retroativo explicado ponto a ponto; o estado inteiro | sempre |
| AT9 a Sorte | o achado na coleta: a chance pela página; nunca na luta | a conta exata |
| AT10 o tempo | o ano do mundo com os doze e o uso | até 10% mais lento que hoje |

Os bancos de hoje passam inteiros (`provas.py 600`, `provas_mundo.py`, `provas_regiao.py`, `provas_ano.py 20 robos=5`, `estresse.py 1500`).

## 8. O que fica de fora

O Foco, a Fortuna e a carga pela Força do Ferir (não entram agora: mexem no corpo e na luta); os três tempos da forja como teste (a forja segue um teste só, pela Lei do Valor); a raça mexendo nos seis novos (o povo segue mexendo só nos seis de hoje; os novos nascem iguais para todos os povos); o uso dos nomeados fora de cena.

## 9. A construção

Um construtor, em duas ondas, sem tocar no `mundo/` (só numa cópia) até o banco passar: **(1) o núcleo:** `tabelas.py` (os doze), `tabelas_atributos.py` (nova: os grupos, as portas, os trios, o custo do uso, os papéis da entrada), `estado.py` (os campos, o treino e o uso no gravador, a validação), `pessoas.py`, `nivel.py` (os trios), `teste.py` (o uso pelo teste), `atributos.py` (novo: `entrada`, `ver`), a ficha e a MESA; **(2) as portas:** `oficio.py` (a receita), `magia_mundo.py` e `alquimia.py` (o estudo, a soma por cima), `frentes.py`, `fala.py`, `mercado.py` (vender e comprar), `gente.py` (a opinião, ler o querer), `caca.py` e `masmorra.py` (o achado), `viagem.py` (acampar, fugir), `corpo.py` (a comida que estraga). Depois: o capítulo do `REGRAS.md` (o 1.1 e um capítulo novo), o `GUIA_MUNDO.md`, o `MUDANCAS.md`, e a entrada no save de verdade, pelo orquestrador, com a saída lida inteira.
