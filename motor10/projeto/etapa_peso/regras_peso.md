# 34. O PESO: O FIO, OS LAÇOS E O PERIGO QUE CHEGA (a etapa do peso) — rascunho do capítulo

> O contrato: `projeto/etapa_peso/DESENHO.md`. Os números: `tabelas_fio.py` (o fio) e `tabelas_lacos.py` (os laços e o perigo). O motor: `fio.py`, `peso.py`,
> `gente.py` (ampliado), `frentes.py` e `diretor.py`. O banco: `provas_peso.py` (PS1 a PS9; o PS7 também no `provas_ano.py`).
> Onde este rascunho e o DESENHO divergem, vale o DESENHO; as leituras da construção vão marcadas (LEITURA).

## 34.1 O que é
O mundo já tinha a memória, a opinião, os laços de família, o querer da semana e as frentes. Faltava PESO: uma história que é do personagem, gente que ama e odeia
por razão, e um perigo que chega até ele. A etapa soma três coisas, e nenhuma mexe na luta nem na Lei do Valor:
- **O FIO** (H1a): o gancho pessoal, tirado da crônica do mundo, com cinco camadas e um inimigo com relógio.
- **OS LAÇOS COM PESO** (H2a): o afeto e o rancor de cada nomeado pelo personagem; o amor, o casamento, o companheiro que quer e pode trair, o inimigo que age, a morte com nome.
- **O PERIGO QUE CHEGA** (H3a): a frente que se espalha, o mundo que não fica quieto perto do personagem, a guerra e a peste; o diretor escolhe pelo peso.

A regra vale num save a partir do **evento de entrada**: `python3 peso.py entrada` (uma vez; a segunda recusa). Antes dele, nada muda (os bancos velhos rodam iguais).

## 34.2 A entrada
`python3 peso.py entrada` grava, num evento só (`entrada`):
1. o marco `mundo.oculto['entrada/peso']` (o dia);
2. o fio do personagem vivo (34.3), tirado pela semente e pelo estado daquele dia (a mesma cópia do save dá o mesmo fio);
3. o afeto e o rancor de cada nomeado vivo pelo personagem, pelo que a memória dele já guarda (34.5) e pelo laço:
   afeto = 6 × (peso bom) − 4 × (peso ruim) + o laço (pai, mãe, filho 50; irmão 40; jurado, amigo 40; mestre, aprendiz 30; parente 20; cônjuge 60);
   rancor = 8 × (peso ruim) − 2 × (peso bom) + o laço (inimigo 60, rival 20). O afeto começa alimentado no dia do último fato bom (só do laço: no dia da entrada).

A saída inteira vai a `mundo/saidas/entrada_peso.txt` (SÓ O MESTRE): o fio inteiro, quantos têm afeto e rancor, os maiores, os companheiros com o querer e o preço.
O personagem que nasce num mundo que já passou pela entrada (`cria.py nasce`) nasce com o fio e com o afeto que o laço de sangue dá (um evento `gera`).
(LEITURA) O mundo gerado (`gera.py`) não põe o marco: a regra entra pela entrada, como a dos atributos e a das classes; assim o ano dos bancos velhos não muda.

## 34.3 O fio
**O antepassado, pelo berço.** Forja: um dos mestres da crônica (os que forjaram as peças altas: "O mestre Constança forja o Martelo da Aurora (Lendária)"). Caça, guarda, templo:
uma lenda morta. Nobre, mercador: uma casa caída. (Sem mestre, lenda ou casa na crônica, o tipo seguinte.) O berço se lê no `sobre` do personagem, ou pelo pai ferreiro.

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
| 1 | QUEM LEMBRA conta (um ancião, escriba, bardo, sacerdote, curandeiro ou ferreiro que viu o sangue; ele conta se a opinião dele sobre o personagem for 0 ou mais). Morto ele, o que deixou: Percepção contra 24 no lugar dele | o antepassado e o erro; ao ferreiro, a receita do mestre (o preparo da receita até o Raro); a quem não forja, +3 de fama |
| 2 | INVESTIGAR no lugar do antepassado: Percepção contra 24 (+ o por cima da Inteligência), 1 bloco | o caminho até a herança (onde está, com quem) |
| 3 | O FEITO: o ferreiro forja uma peça Rara ou melhor depois da segunda camada; os outros limpam uma masmorra (com ele nela) | o nome do inimigo (e o título da camada dele) |
| 4 | O LUGAR DA HERANÇA: Percepção contra 22 lá (ou na porta da masmorra), 1 bloco | uma alcunha: "o Sangue de Guiomar" (dons.alcunha, boa) |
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

## 34.4 O que vai à mesa
- No "Você": `**O fio** (fio.py ver): k de 5 camadas · a pista da próxima` (a pista em palavras do mundo: "Ofélia em Castro do Sal conheceu gente do seu sangue, e lembra").
- `fio.py ver`: as camadas abertas e o que cada uma deu (o nome do inimigo só depois da terceira).
- Na gente do lugar: o degrau pelo GESTO ("sorri ao ver você", "abraça você", "vira a cara", "guarda mágoa"); o número do afeto e do rancor, nunca.
- No SÓ O MESTRE: uma linha do fio (o antepassado, o erro, o inimigo e a camada dele, o relógio, a próxima chave), uma dos laços que pesam (os amigos do peito, os inimigos,
  a lealdade baixa) e o mundo quieto em volta dele. `fio.py mestre` e `peso.py ver` mostram tudo. `gente.py ver PID` ganha o afeto, o rancor e a lealdade (SÓ O MESTRE).
- A MESA cresce no máximo 0,6 KB com a entrada (o save de hoje: 309 bytes).

## 34.5 Os laços com peso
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
Carisma contra 26 (−1 a cada 5 de afeto acima de 70). Aceita, vale 91 dias. O pedido (`gente.py pede PID`): quem decide é a outra pessoa (o dado do mundo: 35% + 1% por ponto de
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

## 34.6 O perigo que chega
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

## 34.7 As medidas (o banco)
PS1 a luta igual com e sem o afeto e o fio nas fichas · PS2 a entrada determinística, um evento, a segunda recusa · PS3 o fio de 12 ferreiros (e dos outros berços) com as cinco chaves
cumpridas pelo estado · PS4 o relógio (anda, recua, o passo 6 sem volta, o inimigo morto passa a camada) · PS5 a prata fecha · PS6 os robôs (o namorador casa, o sovina é traído,
o generoso não; a mágoa dura) · PS7 o morador vê frente perto em cada estação, nenhum mês com dois ramos perto · PS8 o oculto não vaza · PS9 a MESA, até 0,6 KB.

## 34.8 Fora desta etapa
Os filhos; o reino que o personagem governa; o fio dos rivais (só o personagem tem fio); a reescrita dos dias já jogados (o fio nasce na entrada, como o segredo que já estava lá).
