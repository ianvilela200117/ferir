# GUIA DO MUNDO NOVO (o Motor 10 inteiro)

O mundo de verdade mora em `motor10/mundo/` (gerado por `gera.py mundo semente=5`). A regra: `REGRAS.md`, pelo capítulo. Este guia é a cola do Mestre.

## Abrir a sessão
De dentro de `motor10/` (o mundo novo é o padrão; não precisa de `MOTOR10_MUNDO`):
1. `cat mundo/RETOMAR.md` (o que houve, as PERGUNTAS ABERTAS, o SÓ O MESTRE) — no começo, ainda não há: a MESA é a da criação.
2. `python3 turno.py responde "1a.2b"` (os códigos do jogador) e `python3 turno.py abre` (a `mundo/MESA.md`: tudo o que é preciso para narrar; a saída do `abre` já é a MESA inteira, não reler o arquivo).
3. Jogar pelos comandos abaixo; todo dado sai de script e rola uma vez.
4. Fechar: duas perguntas (`turno.py pergunta "..." "a=..." "b=..."`), `python3 turno.py fecha "o que houve" git` (guarda e envia).

## A criação (o começo)
- As perguntas de hoje (REGRAS 27.1 e 27.2): 1 o povo · 2 o berço · 3 a inclinação · 4 a build (três por berço: a arma, duas técnicas e uma classe Comum com a única dela) · 5 a segunda inclinação (só o humano); e o nome.
- `python3 cria.py ofertas` (com `curto`, a enxuta para o celular) · `python3 cria.py ofertas berco=LETRA` (mostrar ao jogador o berço dele e as três builds, não a oferta inteira) · `python3 cria.py perguntas`.
- OS POVOS (REGRAS 19; `python3 povos.py lista`): cada um é o melhor numa coisa e o pior noutra; na escolha, o Mestre lê ao jogador os dois lados. Na cena o povo aparece (a loja desconfia do meio-orc, o anão fica para trás na fuga, o pequenino passa sem ser visto); o motor soma sozinho, nada à mão.
- `python3 turno.py responde "1d.2c.3a.4b"` e `python3 cria.py nasce nome=NOME` (lê as respostas guardadas; sem a 4, a primeira build do berço); depois `turno.py abre`. O texto do nascimento diz a build inteira: contar ao jogador.
- Em vida: `python3 cria.py herdeiro PID`. Morto o personagem: `python3 cria.py herda`; sem herdeiro, `python3 cria.py reabre` (abre as perguntas de hoje; nada rola).

## A cada turno
- A MESA mostra: você (corpo, ficha, peças), aqui (quem está, o mercado, a oficina, a magia), as ESTRADAS daqui, o que a gente lembra de você, as NOTÍCIAS chegadas,
  a CAIXA (pedidos com prazo), o QUADRO de missões e as suas, as FRENTES que você conhece, o RANKING; e no SÓ O MESTRE, a pauta do diretor e dois fatos de fora.
- O SÓ O MESTRE vem enxuto (o talento em letras, a frente que acabou só pelo número): a própria linha diz o comando que mostra o resto.
- Viajar: `viagem.py ir DESTINO [com=ID,ID]`; no encontro, `pagar`, `atacar` (e `luta "Nome: ordem"`), `fugir`; `segue`, `volta`, `acampa N`.
- **A matéria Rara** (REGRAS 38): compra-se na feira rara da capital e das cidades (`mercado.py comprar metal:2 N`; pouca e cara) ou busca-se com gente a soldo. A MESA diz **quem se contrata aqui**: `caca.py contrata ID dias=N` (por menos, com a fala: `jeito=firme conta`, depois sem o `conta`), e `caca.py coletar metal:2 ERMO blocos=4 tira=COLETOR com=ESCOLTA` (quem tira é ele; a carga é do personagem). Estranho não vai de graça ao ermo nem à masmorra: a soldo, ou dos seus (família, companheiro, guilda, opinião 7); SÓ O MESTRE, por outra razão da cena: `contrato.py favor ID dias=N "por quê"`. Quem leva o contratado e não o traz de volta fica na memória da família dele.
- A caixa: pedido vencendo amanhã vira pergunta (`caixa.py pergunta XID`); a resposta do jogador, `caixa.py responde XID LETRA`. O `fecha` recusa sem isso.
- Missões: `missoes.py ver`, `toma MID`, `entrega MID`, `larga MID`.
- Frentes: `frentes.py ver`, `investigar FID`; SÓ O MESTRE: `frentes.py mestre`.
- Gente: `gente.py ver PID`, `quem`, `lembra PID "fato" PESO` (o Mestre põe na memória o que a cena fez).
- Rivais: `rivais.py ranking`, `ver PID`, `leilao`, `lance ITEM PRATA`; SÓ O MESTRE: `rivais.py mestre`.
- O resto é o de sempre: `ato.py` (comer, dormir, trabalhar, treinar, vestir, luta), `mercado.py`, `oficio.py`, `caca.py`, `masmorra.py`, `magia_mundo.py`, `alquimia.py`...
- Habilidades (REGRAS 29): `habilidade.py mao` (a linha do turno), `ver CHAVE`, `copia CHAVE de=PID chance` (a chance, sem rolar) e `copia CHAVE de=PID` (a tentativa), `ensina PID CHAVE` (quem tem o Aprendiz ensina: de graça com a opinião 0, 1 ou 3, pela força da técnica, ou a quem lhe pediu pela fala e ganhou (`marca.ensino_aceito`, por evento do Mestre); senão, pelo salário dele por bloco, dentro da jornada dele; 6, 10 ou 20 blocos; a MESA diz quem ensina o quê no lugar), `estuda ITEM`, `ferro PACIENTE`,
  `paciencia`, `tempera`; na luta, `luta "Nome: fazer roda em ALVO"` e as outras palavras de 29.4; SÓ O MESTRE: `licao CHAVE "como"`, e o estalo e a subida da gente nas notas do turno.
- **As ORDENS DE AGORA** (REGRAS 3.17; no quadro, depois do PAROU PORQUE): a cada parada a mesa escreve a ordem exata de cada técnica, Arte, feitiço, poção, encanto e única, com o preço, o que resta e o motivo da que não pode. O Mestre conta ao jogador as que podem, em vez de perguntar só "ataca?", e a ordem vai como está escrita ali. A que não gasta ação vai junto do golpe (as duas ordens); a que se arma sozinha não se pergunta (só o `sem PALAVRA`).
- A fala (REGRAS 30; a resposta 5a): o teste só no pedido que o jogador declara, em dois passos. `fala.py conta PID DEGRAU [jeito=] [caminho=]` mostra o degrau e a chance, sem rolar
  (vai à mesa, e o jogador decide: a pergunta do turno); `fala.py pede PID DEGRAU "o quê"` só rola o pedido que acabou de ser mostrado (no turno seguinte, depois do código dele,
  roda o `conta` de novo, que não rola nada, e o `pede`). O regateio, a caixa e a missão: `regateia|caixa|missao ... conta`, depois sem o `conta`. SÓ O MESTRE: `fala.py gente PID DEGRAU "o quê"`.
  O Mestre nunca rola fala pelo personagem sem a ordem dele; a conversa comum segue pela opinião e pela memória.
- O nível e os dons (REGRAS 31; a resposta 3a): `nivel.py ver` (a linha do nível). Com PONTOS POR PÔR e sem a ordem do par que os cubra, o Mestre faz a pergunta no 🎯 do turno (`nivel.py poe ATRIBUTO`),
  ou o jogador deixa a ordem que vale sempre (`nivel.py par CAMINHO=ATRIBUTO ...`; desde a etapa dos atributos, o ponto vai a um dos TRÊS do caminho: a forja é Força, Vigor, Percepção, REGRAS 32.4); o `turno.py fecha` não cobra isso: é o Mestre que pergunta. O ponto que o Couro de Bigorna
  prende (a linha diz "espera o próximo nível": Força e Agilidade custam dois) NÃO vira pergunta: ele entra com o ponto do nível seguinte. O Couro ESCONDIDO não se nomeia
  (nem o custo dobrado): ele se mostra, no mesmo evento ("há alguma coisa em NOME: o Couro de Bigorna ..."), na primeira vez que o fardo muda o que acontece com um ponto (a subida
  que o prende, a ordem que pedia Força ou Agilidade e não foi, o ponto que gasta os dois, ou o `poe` em Força ou Agilidade sem os dois pontos: esse grava só a marca e diz o dom;
  depois, recusa como sempre). `dons.py ver` · `dons.py juras` · `dons.py jura CHAVE testemunha=PID` ·
  `dons.py desfaz ano|nucleo=ID` (o preço, no mesmo evento; o núcleo que está numa obra aberta não paga: `oficio.py larga OBRA` antes) · `dons.py vicio CHAVE,...` · `dons.py desejo CAMINHO "a frase"` · `dons.py alcunha tira NOME` (a boa). Na luta, a ordem que quebraria uma jura
  para e pergunta (`Nome: recuar quebra`, `Nome: render quebra`, `grupo: recuar quebra|fica`); na estrada, na caça e na masmorra (a jura de quem vai junto também), `viagem.py fugir quebra`,
  `caca.py fugir quebra`, `masmorra.py recuar quebra` e `masmorra.py atacar passagem quebra`. A ordem de render-se: `luta "Nome: render"` (quem o jogador comanda se rende já, antes de
  qualquer um agir, e sai da luta vivo, prisioneiro: o que os vencedores fazem com ele é do Mestre; a um bicho, ninguém se rende).
  SÓ O MESTRE: `nivel.py canone PID pequeno|lugar|regiao|reino|lenda "o que fez"` (o feito do cânone) e `dons.py mestre [todos]` (os feitos primeiros deste mundo, com o "o primeiro a ..." de cada aberto
  e, numa linha à parte, o dos já fechados; os dons raros: `todos`, de toda a gente viva; e a pista de cada dom raro, para o boato: uma de cada vez, nunca a lista). A MESA mostra no SÓ O MESTRE
  só os nomes dos feitos ("(aberto)" nos abertos, o dono nos fechados) e a dica "(o que cada aberto pede: `dons.py mestre`)": o "o primeiro a ...", a linha dos fechados e as pistas
  saem só no comando (a MESA tem de caber).
  A lista do evento talento (quem ganhou dom raro escondido) vai às notas do turno uma vez só: depois, ela mora no `dons.py mestre todos`.
  O dom raro escondido fica fora dos números da MESA (a ficha, o painel da luta, a linha do nível, o texto da obra, a prateleira do `mercado.py ver` e a recusa da loja, os dias de repouso da ferida): entra no dado; mostrado, a mesa o conta.

## A VOZ (a resposta 3a do jogador, Dia 59)
Todo fato que o jogador tem direito de saber chega também como mensagem da VOZ, entre colchetes, no bloco 📢 A VOZ do turno, na ordem em que aconteceu.
- **O que entra:** o que o personagem vê, ouve ou sente, e o que a parte do jogador da MESA mostra: a experiência ganha e a subida ("[+20 de experiência: 80 de 100.]", "[Nível 7.]", "[+1 em Força, pela sua ordem: 66.]"), o grau novo de maestria, a habilidade que nasce ou sobe, o dom que se mostra (a frase do motor), a alcunha, a jura e o preço dela, a peça que nasce ou muda de mão, a missão tomada, cumprida ou perdida, o pedido ganho ou perdido, a notícia que chegou, o feito primeiro que ele fechou.
- **As janelas:** a peça que nasce ou entra na mão dele sai na JANELA DA PEÇA (um bloco de código com o nome, a categoria, a durabilidade, os efeitos e o que pede: do `oficio.py efeito ITEM` e da linha da MESA); a missão tomada ou oferecida, na JANELA DA MISSÃO (o quê, onde, o prazo, a paga, quem posta e o custo da falha: do `missoes.py ver`); a subida de nível, e quando o jogador pedir, na JANELA DA FICHA (o bloco "Você" da MESA).
- **Os números saem do script:** a VOZ copia o número do comando ou da MESA; nunca faz conta de cabeça.
- **O oculto segue oculto:** a rolagem que o personagem não pode saber sai como "[rolagem oculta]"; o dom escondido, o segredo da frente e tudo o que só o SÓ O MESTRE diz nunca entram; a VOZ não anuncia o que não aconteceu à vista (a falta de um dom também é segredo).
- **O tom:** curto, no presente, uma mensagem por fato, em português; sem nome de jogo ou de sistema de fora.
- A outra metade da resposta 3a, a MISSÃO OCULTA (o pedido de confiança de cada pessoa com nome e o segredo de alguns lugares, selados pela semente; abrem quando a confiança e o feito batem), é desenhada, construída e medida com a fase 4, as classes (DESENHO 12.7). **Para voltar:** tirar esta seção e o bloco 📢 do turno.

## A CENA E O MUNDO (o jogador, Dia 74: "por que as cenas estão pequenas? e o mundo dá resumido")
O turno não se resume: a regra do tamanho e do que entra (a VOZ continua com os fatos; a cena e o mundo contam).
- **A CENA:** cada dia que importa ganha a sua vinheta (o lugar, a luz, o barulho; quem estava; uma fala de cada pessoa com nome que aparece; o que o personagem sente ou pensa). Os dias de rotina não somem num "seis dias de bancada": cada um ganha ao menos duas ou três frases que mostrem alguma coisa (uma conversa, um rosto, um cheiro, um pequeno acaso). O dado entra na cena (o ferro que canta ou trinca, a peça que sai torta ou limpa), e não só no 🎲. Num turno de vários dias, a CENA tem de 6 a 12 parágrafos.
- **🌍 O MUNDO:** um bloco próprio do turno. Cada notícia que chegou vira um parágrafo, e não uma linha de lista: de onde veio, quem a trouxe, o que se diz na estalagem e no mercado, o que muda para quem vive ali. A gente com nome do lugar aparece viva (o que Simão, Tomé, Nuno, Gilela e os outros fazem nesses dias), e os rivais que passam ganham rosto. De 3 a 8 parágrafos. O oculto segue oculto: só o que o personagem pode ver ou ouvir, sem nada do SÓ O MESTRE (o dono de uma frente, o dom de alguém, o plano de um rival).
- **Para voltar:** tirar esta seção (a VOZ e o formato ficam).

## O MAPA E A HISTÓRIA (o jogador, Dia 85: "queria ver um mapa do mundo"; "o mundo deve ter uma história antes do meu personagem ter nascido")
- **O mapa:** `python3 mapa.py` escreve `mundo/MAPA.svg` (os povoados pelo tamanho, as estradas com os blocos e o perigo, os ermos, as masmorras junto do vizinho, a estrela onde o personagem está, o ✓ onde já esteve). Só o público: nem frente, nem dragão, nem o que há numa masmorra. Refazer quando o personagem andar estrada nova, e mandar ao jogador quando ele pedir.
- **A história:** `python3 historia_publica.py` escreve `mundo/HISTORIA.md` (os reinos, a linha do tempo, as guerras, as casas e a linhagem, as lendas, as pestes e as fomes, os lugares). Fica fora o que a crônica marca `ruína` (a origem das masmorras), `peça` (os mestres ferreiros e as peças de nome: Ferord falhou duas vezes ao perguntar, nos Dias 25 e 26) e `feito` (o primeiro de cada feito), e a peça que ficou com o corpo da lenda. Dois blocos são do Mestre e sobrevivem quando o livro é refeito: a história contada (`MESTRE:contada`) e o que o personagem já ouviu (`MESTRE:ouviu`). O que ele ouvir de novo (das peças, das masmorras, dos mestres) entra no bloco `ouviu`, com quem contou e o dia.

## OS DOZE ATRIBUTOS (o jogador, Dia 157: "tem que ser alguma coisa mais complexa"; REGRAS 1.1 e 32)
- Doze em quatro grupos; os seis novos não entram na luta. Na **forja e no couro**, nove dos doze contam (só o Carisma, a Astúcia e a Empatia ficam de fora; a seção do Dia 310). O resto entra pelas portas do 32.3 e soma por cima (atributo − 50) ÷ 5 (a receita, o estudo, a loja, a barganha, o achado...).
- Sobem pelo nível (um dos três do caminho) e pelo USO (o que se faz treina; o custo dobra a cada 10). A linha "Pelo uso: ..." da MESA vai à VOZ ([+1 em Percepção, pelo uso: 53.]). `atributos.py ver` mostra o treino e o custo do próximo ponto.

## AS CLASSES E A MISSÃO OCULTA (o jogador, Dia 157: "habilidades, classes secretas, épicas, lendárias, míticas"; REGRAS 33)
- O mundo reconhece e OFERECE a classe quando as chaves fecham (o `reconhece` do fim do ato); o jogador aceita (`classe.py aceita CHAVE`) ou recusa. A oferta e a pista vão à mesa; a secreta, o feito torto e o selado, nunca.
- A missão oculta: o pedido de confiança de cada nomeado abre com a opinião +4 e o feito (a mão de Treinado no caminho dele); `classe.py missao` mostra a janela; o recado, o segredo e a vingança o Mestre julga (`classe.py missao cumpre PID` num evento do Mestre).
- **A HABILIDADE ÚNICA (REGRAS 33.12):** cada classe tem uma que só ela dá. A MESA mostra a linha `ÚNICA:` do jogador; a de cada classe, com a ordem, o preço e o limite: `python3 unica.py ver CLASSE`. Na luta, `luta "Nome: fazer PALAVRA [escolha] [em ALVO | casa N] [sempre]"` (a que não gasta ação, depois da ordem de golpe) e `luta "Nome: sem PALAVRA"`; fora dela, o comando da ficha ou `python3 unica.py usa CHAVE`. O Mestre diz o preço antes da ordem, oferece-a quando ela cabe e narra a dos outros pelo que se vê (o nome, só de quem o personagem conhece). Onde a mesa disser "[o motor ainda não faz]", não se usa nem se promete.
- **As únicas fora da luta.** A PALAVRA ESCRITA: passado o dia de uma linha do caderno, o SÓ O MESTRE pergunta se o outro cumpriu; decidir pela cena e fechar: `fala.py caderno QUEM cumpriu|quebrou` (passados 7 dias, quebra sozinha). A VERDADE ARRANCADA: quando o SÓ O MESTRE diz que alguém deve uma verdade, a resposta na cena é verdadeira (ou "não sei"). As que dão verdades ou leem o chão e o rastro: só o que o save sabe. As do ofício se dizem ao abrir, ao sair ou no meio (`oficio.py forjar ... rebite`, `caca.py sair ... lua`, `caca.py toco ...`; a saída `devagar` para a cada bloco). A JURA GRAVADA: quebrada na cena, `encanto.py quebra ITEM` (na dúvida, avisar antes).

## O PESO E A BUILD (o jogador, turnos 41 a 43: "os atributos e as habilidades são fracos"; "quero montar a build"; REGRAS 37)
- **O peso (Dia 310: ligado fora da luta; REGRAS 37.1).** O atributo põe no teste 5 + (atributo − 50) ÷ 5 **e os dados**: 1d6 a cada 10 acima de 40, e 1d3 no 5 do meio. O script rola e escreve; o Mestre só escolhe o número do teste solto: **23** fácil · **27** comum · **31** difícil · **37** duro · **43** quase impossível (o 50 passa em 4 de 5 · 2 de 3 · quase metade · 1 de 4 · 1 de 9; o 70, sempre · 9 de 10 · 6 de 7 · 2 de 3 · 2 de 5). Na luta segue o atributo ÷ 10; a obra tem a conta dela.
- **Na cena, o atributo aparece:** quem tem 70 faz bem o que o mediano faz às vezes, e quem tem 40 falha no que os outros acham fácil. O conselho ao jogador: mandar quem tem o atributo.
- O nível vai até **500** (turno 48). Os AVANÇOS DE CLASSE no 100, 200, 300, 400 e 500 estão decididos e ainda não estão no motor (`projeto/etapa_ramos/RASCUNHO_AVANCO.md`).
- A build: `arvore.py ver [CAMINHO]`, `pontos`, `poe CHAVE` (a forquilha é para a vida). Os pontos: os livres pela FAIXA do nível (até o 150, 1 a cada 2 níveis; do 151 ao 300, 1 por nível; do 301 ao 500, 2 por nível) e 1 por ponto de maestria na árvore do caminho. As vagas: 4, e +1 a cada 25 níveis até o 150, a cada 15 até o 300, a cada 10 até o 500.
  A escolha é do jogador: o Mestre mostra a árvore e os pontos na pergunta, e só compra o nó que ele disser. Quando o nível ou a mão dão pontos novos, a linha BUILD da MESA mostra, e o Mestre pergunta.
- **AS ARTES (a magia do guerreiro; REGRAS 29.11):** 24 golpes com nome, dois por ramo das árvores de arma: a pequena paga fôlego, a grande paga Mana. `arvore.py ver fio|haste|peso|tiro` mostra o nó. Na luta: `luta "Nome: fazer corte de brasa em ALVO"`, `"Nome: fazer chuva de setas casa 7"`, `sempre` para repetir. O rival e o mestre de armas podem saber uma (a lição: 29.6).

## AS PEÇAS DO MUNDO E OS PREÇOS (a fase 5a; REGRAS 35)
- As peças altas da crônica têm efeitos pela semente (`pecas.py ver|semente`, SÓ O MESTRE); da Lendária para cima, um poder de lenda. O jogador descobre o que cada uma tem ao VER a peça ou por boato.
- O tesouro Raro ou melhor pode sair com efeito (rolagem oculta). O rival e o ferreiro do mundo forjam pelos mesmos quatro dados, com a oficina da mão deles (Ferord, com as ferramentas do save).
- A SEDE (`oficio.py forjar arma ... rancor=QUEM`): a arma do rancor, +50% de dano ao acordar, a mão não larga e a maldição anda por luta; sai com a contrapeça. O VIDRO (`oficio.py efeito ITEM CHAVE vidro`): o efeito de cima que se parte quando o dono cai.

## O GRAU 5 DA MAGIA (a fase 5b; REGRAS 36; o jogador: 1a · 2a · 3a)
- Cinco feitiços de grau 5 (a Hora Parada, a Chuva de Brasa, o Chamado de Volta, o Ermo em Armas, a Dívida Passada): ninguém vivo os ensina; os cinco escritos jazem em tesouros e túmulos (onde, `magia5.py ver`, SÓ O MESTRE). O jogador sabe que existem.
- O preço, fora da luta, a cada lance: um núcleo Lendário ou maior, um décimo da vida do povo em anos, ou a Mana máxima à metade por 28 dias; na luta, 10 de Mana. O lance deixa o lugar maldito e vira notícia.
- O Modo Rubro e a Jura do Sangue param no grau 4 (no grau 5, só pagam os 10 de Mana). A lança de fogo é 2d10. A Refletora devolve o feitiço a um quarto do dano; o Domínio dá +3 na Conjuração.

## O PESO DA HISTÓRIA (o jogador, Dia 157: "as primeiras histórias tinham peso demais"; o relato em `projeto/inspiracao/AS_DUAS_PRIMEIRAS_HISTORIAS.md`)
O motor dá o rigor; o Mestre dá o peso. A cada turno, sem inventar fato fora do estado (o que a cena cria entra por evento do Mestre):
- **O mundo chega até ele.** O que o MUNDO conta não fica longe: a frente que anda puxa alguém, um preço, uma estrada ou um pedido até o lugar do personagem
  quando houver motivo no estado. O ofício dele toca o mundo: quem usa a arma dele volta, ajuda, cobra ou quer o que é dele.
- **A gente quer e esconde.** Toda pessoa com nome que aparece quer uma coisa e esconde outra; a mestra cobra, o aliado tem ganância, o amigo discorda.
  A opinião e a memória (`gente.py`) pesam no tom: quem foi magoado responde seco, quem gosta diz a verdade que dói.
- **Um retorno por turno:** um nome, uma peça, uma dívida, um favor ou uma ofensa de mais de 30 dias volta com consequência.
- **Toda vitória mostra o custo** na mesma cena, e **a morte tem nome**: quem morre deixa alguém, e o Mestre mostra quem.
- **O segredo vem em camadas:** o rastro aparece antes da resposta (uma conta que não fecha, um silêncio, uma marca numa peça velha).
- **A rotina não engole a história:** num turno de muitos dias de bancada, o mundo interrompe ao menos uma vez com algo que pede escolha.
- **O motor do peso (REGRAS 34):** o FIO (`fio.py ver/investigar/mestre`: o antepassado da crônica, o erro, o inimigo em camadas com relógio que anda sozinho; as cinco chaves abrem
  pelo estado), os LAÇOS (`gente.py presente/corte/pede/paga`: o afeto e o rancor de cada nomeado, o cônjuge, o companheiro que quer e pode trair; a mesa mostra o GESTO, nunca o número)
  e o PERIGO (o diretor escolhe pelo peso; a frente no passo 4 se espalha; o mundo não fica quieto perto dele). A frente do fio não vai às "frentes que você conhece":
  o Mestre mostra o EFEITO do passo (o metal comprado, o aprendiz levado, o preço na cabeça), e o nome do inimigo só depois da terceira camada.
- **Para voltar:** tirar esta seção (o motor do peso fica; só a voz muda).

## O REFORÇO E A RUNA DE OFÍCIO (o jogador, turnos 76 e 77: "treinar para reforçar o meu pior martelo para ele virar rara"; "quero tentar encantar meu martelo de forja"; as respostas 1b e 3b)
- **O REFORÇO** (`oficio.py forjar ferramenta FORMA CAT reforca=ITEM`): a ferramenta própria volta à bigorna com a matéria da obra (a da obra nova da mesma peça), os blocos e as MESMAS quatro partes da obra nova (o `quarto=` e o `capricho=` valem nele). Sai acima dela: ela sobe à categoria que saiu, guarda o nome (se tinha nome próprio), a história e os efeitos que tinha, e ganha os da faixa até o teto de efeitos (o que não cabe se perde). Sai igual, abaixo ou perdida: a peça fica como estava, a matéria se gasta (o recobro vale), e não há experiência. O ganho é não juntar ferramentas sem uso; a chance é a da obra nova. Só ferramenta, até o teto da obra.
- **A RUNA DE OFÍCIO** (`encanto.py runa ITEM EFEITO [conta]`; `conta` mostra a chance sem rolar, e vai à mesa antes): a mesa de runas grava na ferramenta própria UM efeito de ferramenta que ela não tem, da força que a categoria dela abre, FORA do teto de efeitos (uma runa por ferramenta; a chave leva `runa: true`). Sem feitiço: a mão de encanto de quem grava. A essência e os blocos da gravação (até o Raro, 4 de osso e 2 de erva da categoria da peça; Incomum, 1 bloco) e o teste da gravação (2d20 + maestria de encanto + Afinidade ÷ 10 + runas + preparo, contra 28 + 6 por categoria). Falhou: a essência some; por 5 ou mais, −5 de durabilidade; por 10 ou mais, a peça sai MALDITA (quebra devolvendo-a à mesa onde se gravou). O prumo da runa soma com os outros (até 5); o mesmo efeito em duas ferramentas vale o maior.
- **Para voltar:** tirar a seção e o `reforca=` do `oficio.py` e o `runa` do `encanto.py` (a peça que já leva a runa a guarda).

## A ETAPA DO DIA 310 (o jogador, turno 88: a build, as únicas, a forja de quatro partes, os povos, a matéria Rara, o mundo mágico)
- **A entrada no save:** `python3 etapa310.py entrada`, UMA vez (a segunda recusa; a saída, SÓ O MESTRE, vai a `mundo/saidas/entrada_310.txt`); `python3 etapa310.py ver` diz se já rodou. Só depois, `python3 cria.py reabre`.
- **A FORJA DE QUATRO PARTES (REGRAS 7.3 e 7.6):** quatro dados, um por parte: MATÉRIA (Percepção, Inteligência, a matéria, o núcleo, a receita) · PROCESSO (Vigor, Sabedoria, a oficina, o fogo; com núcleo, a Afinidade no lugar do Vigor) · TÉCNICA (Força, Agilidade, o martelo e a tenaz, a bigorna) · ACASO (a Sorte em dobro, o ajudante) ou PACIÊNCIA (a Vontade em dobro). Antes de abrir a obra, o Mestre roda `oficio.py pede PEÇA CAT` e leva à mesa a chance, o que mais paga e as duas escolhas do jogador: `quarto=acaso|paciencia` e `capricho=PARTE` (cada uma, metade a mais dos blocos; sem resposta, o acaso, sem capricho). Um 1 tira um efeito; dois 1, uma categoria; três 1 perdem tudo; dois 20, obra-prima.
- **A Lendária:** uma tentativa são 243 blocos (cerca de 70 dias) e um núcleo Lendário, e o dado rola uma vez, no fim. O Lendário de build comum acerta 1 em 8; o melhor possível, 4 em 5. Falhou, sai Única.
- **A PEÇA RUBRA:** quem tem a Última Martelada, o Avesso, a Brasa na Cinza ou o Ferro com Sede vê os quatro dados antes de a obra fechar: o Mestre mostra a mesa, com as ordens e os preços, e PERGUNTA (`oficio.py fecha` fecha como está; nada se rola outra vez).
- **A LOJA E O BALCÃO (REGRAS 8.8):** a loja paga **40%** pelas peças (mais 5 pontos por grau de comércio; 20% a menos por igual que já tem). A primeira peça sai inteira; cada lugar ocupado no balcão tira 30% da seguinte, seja qual for: a OBRA NOVA (de autor vivo) ocupa 1, 2, 4 ou 8 lugares pela categoria; a peça achada, tomada, herdada ou antiga, 1. O balcão esvazia um lugar a cada 7 a 14 dias. A linha **O balcão** da MESA diz quanto ela paga hoje e quando volta ao inteiro: o Mestre diz isso ANTES de o jogador vender a segunda peça. Vende-se a melhor primeiro; o resto espera ou vai a outra loja.
- **O MUNDO É MÁGICO** (REGRAS 39): quase todos sabem um truque da casa, e um em cinco, magia de luta; na cena a magia é ofício, e só a que "Quem está aqui" e "A magia daqui" dizem. Há poção de cura em todo lugar de povo (aldeia e posto: 2 a 4); o truque, qualquer um que saiba ensina (3 blocos). A Noite da Maré (Dia 310) é fato do mundo: todos ouviram, e quem acordou com um truque se lembra.

## O que o Mestre lembra
- O mundo anda sozinho a cada dia que vira (os rivais, as frentes, as notícias, a gente): o personagem só sabe o que chegou aonde ele está.
- O que a cena inventa entra por evento do Mestre (`estado.py mestre '[...]' "o que houve"`), com os mesmos verbos.
- A semente que reprova no banco do ano não vira save; o mundo de verdade é a semente 5.
- A ECONOMIA DE TOKENS (o jogador, Dia 128: "economizar tokens sem perder a qualidade"): abrir lê só o RETOMAR, este guia e a saída do `abre`;
  o `REGRAS.md` e os `projeto/` só pelo capítulo (grep, ou o arquivista); o `eventos.jsonl` e as `saidas/` velhas nunca inteiros; saída que decide a cena vai a `mundo/saidas/` e é lida inteira;
  o `fecha` escreve os livros (o Mestre não os relê); e a cada uns 8 turnos (ou depois de um resumo da conversa) o Mestre sugere sessão nova.
