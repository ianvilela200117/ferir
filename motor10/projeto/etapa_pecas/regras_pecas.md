# 35. AS PEÇAS DO MUNDO: A HISTÓRIA, O TESOURO, A OBRA DO MUNDO E OS PREÇOS (a parte 2, fase 5a) — rascunho do capítulo

> O contrato: `projeto/etapa_efeitos/DESENHO.md`, 4.6 (os efeitos com preço), 4.7 (as peças do mundo), a fase 5a da seção 11 e as metas MU1 a MU5.
> Os números: `tabelas_pecas.py` (nenhum número da fase mora fora dela). O motor: `pecas.py` (novo), e os ganchos em `luta.py`, `magia.py`, `pessoas.py`, `estado.py`,
> `itens.py`, `oficio.py`, `maldicao.py`, `ato.py`, `masmorra.py`, `mercado.py`, `rivais.py`, `gente.py`, `efeitos.py`. O banco: `provas_pecas.py` (MU1 a MU5; roda também
> dentro do `provas_mundo.py`). Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).
> A fase 5b (o grau 5 da magia, MU6) fica para depois.

## 35.1 O que é
Até aqui só a peça que alguém forjou tinha efeito escolhido. O mundo tinha as peças altas da crônica (o Martelo da Aurora, o Arco da Última Noite) com nome e história e
nenhum efeito, o tesouro das masmorras nu, e o rival e o ferreiro do mundo forjando por uma chance fixa. A fase 5a dá efeito ao mundo:
- **As peças da história** ganham efeitos pela SEMENTE (35.3) e, da Lendária para cima, um **poder de lenda** (35.4).
- **O tesouro** da masmorra e do dragão sai com efeito pela chance da categoria (35.5).
- **O rival que forja e o ferreiro do mundo** rolam a mesma Lei do Valor da forja, com a faixa, e escolhem sozinhos; a loja escolhe ao comprar (35.6).
- **Os efeitos com preço** (35.7): a **Sede** do Ferro Rancoroso e a **peça de vidro**. Cada um compra uma porta adiantada; uma porta adiantada por peça (o vidro, a Sede ou o degrau emprestado).

A luta e a Lei do Valor só mudam onde o DESENHO diz: a Sede, o vidro e o poder de lenda. Sem nenhum deles numa luta, a luta é a mesma, dado por dado
(o `provas.py 600` e o `estresse.py 1500` saem iguais).

## 35.2 A entrada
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

## 35.3 As peças da história, pela semente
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

## 35.4 Os temas e o poder de lenda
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

## 35.5 O tesouro
A peça de luta Rara ou melhor que nasce no tesouro (a masmorra, `masmorra.gera`; o covil do dragão) sai com efeito pela chance da categoria, em rolagem oculta:
Rara 1 em 4, Épica 1 em 2, Única 3 em 4, Lendária ou acima sempre; um efeito, dois da Única para cima (até o teto da categoria); entre os que cabem na porta, nunca um apelão
de regra, nunca cheio, nunca preço. O dado é à parte do dado da masmorra (`estado.sorte_fixa`, pela semente e pela chave do tesouro): a masmorra gerada depois da entrada tem
a mesma forma e as mesmas peças que teria antes; só os efeitos são novos. Medido (MU2, 2.000 por categoria): Rara 25,4%, Épica 48,7%, Única 76,5%, Lendária e acima 100%.

## 35.6 A obra do mundo: o rival, o ferreiro, a loja
- **O rival que forja** (`rivais._r_forja`, o núcleo levado à capital): a obra rola a **Lei do Valor** de quem forja, como a do jogador: a conta do ferreiro mais hábil da
  capital (`oficio.valor`: a mão, a bancada do lugar, a matéria Rara e o núcleo, as ferramentas; o teto pela mão), 2d20 explosivos do dado do mundo, os dados especiais
  (os dois 1 perdem; um 1, uma abaixo; os dois 20, a obra-prima), e a faixa: os efeitos, os cheios e o teto pela conta da forja. Sai a chance fixa de antes
  (`forja_chance`). Perdida, o núcleo se vai. (Sem ferreiro na capital: a mão de quem não é do ofício, `SEM_FERREIRO` = 4, com a matéria e o núcleo.)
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

Medido (MU3): o mestre da capital leva o núcleo Épico ao Épico em **36,5% de 2.000 obras** (a meta do Mestre: 30 a 50%; antes da lei, 60%; pela lei sem a oficina, 2 a 3%);
60 obras do rival em 6 mundos e 120 do ferreiro, todas pela lei e pela faixa, as escolhas todas pelo papel do dono.

## 35.7 Os efeitos com preço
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

## 35.8 O que vai à mesa e o que não vai
Vai: a peça que o jogador vê (`itens.py ver`, `efeitos.py ver`) com os efeitos e o poder de lenda em palavras; o vidro dito ("de VIDRO: some se o dono cai numa luta");
a Sede e o frio da maldição ao pôr em uso; o vidro que se parte e a Sede que acorda, na narração da luta.
Não vai: a saída da entrada, o tesouro que ainda ninguém achou, a semente (`pecas.py ver|semente`), o passo da maldição (o jogador sente, não conta).
Medido na cópia do save (Dia 157): a MESA não cresce (0 bytes).

## 35.9 As notas do Mestre (para confirmar)
- **O rival que forja pela lei (a D1, decidida):** pela lei sem ferramenta, o mestre da capital levava o núcleo Épico ao Épico em 3% das obras (pela chance de antes, 60%).
  O Mestre aceitou a Lei do Valor para o rival e para o ferreiro (o mundo é igual para todos) e deu ao ferreiro do mundo a oficina dele pela mão (35.6): agora, 36,5%.
  Efeito ao lado: o ferreiro da loja, com as ferramentas, perde menos metal e põe mais efeitos na peça Comum (120 obras: 4 perdidas e 69 com efeito; sem a oficina, 7 e 39).
- **O poder de lenda fora do `TE.EFEITOS`:** as chaves novas (`lenda_*`, `sede`) moram em `tabelas_pecas` e no catálogo da peça (`itens`), não no catálogo de luta
  (`tabelas_efeitos.EFEITOS`), para o EF1/EF2 do `provas.py` e o dado do `estresse.py` não mudarem.
- **A Sede e as condições:** a condição nova da maldição (`contrapeca`) entra em `CONDICOES_VALEM`, ao lado de `MALDICAO_CONDICOES` (que o estresse sorteia e não muda).
