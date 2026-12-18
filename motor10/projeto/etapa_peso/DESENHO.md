# ETAPA DO PESO: o desenho (o contrato)

O pedido (o jogador, Dia 157 do Ferord, depois de contar as duas primeiras histórias: `projeto/inspiracao/AS_DUAS_PRIMEIRAS_HISTORIAS.md`):
"as primeiras histórias tinham peso demais". As respostas: **H1a** o fio do personagem como etapa; **H2a** os laços com peso como etapa; **H3a** o perigo que chega.
A ordem: a etapa dos atributos termina, o turno 35 é jogado (já com "O PESO DA HISTÓRIA" do GUIA), e esta etapa é construída depois.
Ela mexe em `gente.py`, `frentes.py` e `diretor.py`, que a etapa dos atributos também toca: só começa com a dos atributos guardada.

## Os princípios
1. **Nada nasce de cabeça.** O fio, o afeto e o perigo saem do estado e do dado do mundo (`estado.sorte`), uma vez, e ficam gravados por evento.
   O Mestre narra o que o motor diz; o que a cena inventa entra por evento do Mestre, como hoje.
2. **O oculto segue oculto.** O fio, o relógio do inimigo, o afeto em número e o rancor de quem odeia são SÓ O MESTRE. O personagem vê o que chegou até ele
   (a camada aberta, o gesto, a fala, a notícia), e investiga para saber mais.
3. **A luta e a Lei do Valor não mudam.** O `provas.py 600` segue 114/114; o estresse sai igual. O que o fio dá entra pelas portas que já existem
   (a peça, a receita, o dom, a alcunha, a missão), com os mesmos tetos.
4. **A prata nunca aparece nem some.** O que o inimigo leva sai de alguém; o que o cônjuge gasta sai da casa.
5. **O mundo anda igual para todos.** O inimigo do fio, o amigo que trai e a frente que se espalha usam as regras de qualquer um: morrem, erram, cansam.
6. **O save abre por um evento de entrada** (`python3 peso.py entrada`), uma vez, como a etapa dos atributos.

## A. O FIO (H1a): `fio.py`, `tabelas_fio.py`
O gancho pessoal do personagem, tirado da HISTÓRIA DE BELOGAR (a crônica já tem as casas, as guerras, as lendas mortas e os mestres que forjaram as peças altas:
"O mestre Constança forja o Martelo da Aurora (Lendária)", ano 493; o Martelo do Lobo, o Gume do Inverno...).
- **A entrada tira, pelo dado do mundo e pelo berço do personagem:**
  - o ANTEPASSADO: para o ferreiro, um dos mestres da crônica (os cinco de Belogar); para outro berço, uma lenda morta ou uma casa caída;
  - a HERANÇA: o que ele deixou (a peça alta que ele forjou, onde ela está hoje pela crônica; ou a bigorna, a matriz ou a receita dele, guardada num lugar
    do mapa: uma masmorra, uma ruína, uma casa nobre);
  - o ERRO: o que deu errado (o aprendiz que traiu, o pacto, a peça que prende alguma coisa, a dívida da casa, a guerra que a peça causou), de uma tabela de
    erros que casam com o tipo do antepassado;
  - o HERDEIRO DO ERRO: o inimigo. Uma pessoa viva do mundo que casa com o erro (um rival, o dono de uma frente, o chefe de uma casa), ou uma nova, nascida
    com a força certa para o nível do personagem e acima dele (o jogador quer "alguém muito forte").
- **As CINCO CAMADAS.** Cada uma é um segredo com uma CHAVE que o estado confere: um feito (forjar uma peça de certa categoria, limpar uma masmorra),
  uma investigação num lugar certo (o teste, como `frentes.py investigar`), uma pessoa que lembra (a memória do `gente.py`; ela conta se a opinião deixar),
  uma peça achada. Cada camada aberta DÁ alguma coisa de verdade: um efeito de receita, o caminho até a herança, o nome do inimigo, uma alcunha, um dom que só o
  fio acorda (pelos tetos de hoje). A quinta camada é o desfecho: a herança na mão, ou o erro desfeito.
- **O inimigo tem RELÓGIO PRÓPRIO** de 6 passos (uma frente do tipo `fio`, com dono e meta), que anda por semana contra a resistência, como as outras.
  Cada camada que o personagem abre tira um passo; cada passo do inimigo muda número no mundo (compra o metal, leva um aprendiz, põe preço na cabeça,
  pega um amigo, toma a herança). O passo 6 é sem volta. Morto o inimigo, o fio não acaba: o erro pode ter herdeiro (a segunda e a terceira camada do mal,
  como o banqueiro, o forjador primário e o aprendiz dele), sorteado na entrada como CAMADAS DO INIMIGO (de 1 a 3).
- **O fio se liga às frentes que já existem:** o erro pode ser a raiz de uma delas (o cartel, o culto, a ambição da casa), e então barrar o fio mexe nela.
- Comandos: `fio.py ver` (o que o personagem já sabe) · `fio.py investigar` · `fio.py mestre` (SÓ O MESTRE: tudo).

## B. OS LAÇOS COM PESO (H2a): `gente.py` (ampliado), `tabelas_lacos.py`
O motor já tem a memória (até 12 fatos com peso), a opinião que sai dela, os laços de família e o querer da semana. Soma-se:
- **O AFETO e o RANCOR** de cada pessoa com nome pelo personagem (0 a 100 cada, separados: alguém pode amar e guardar mágoa), movidos pelos fatos da memória
  e pelos atos (o presente, a palavra cumprida ou quebrada, a peça feita para ela, o parente salvo ou morto, a traição). **A mágoa dura:** o rancor cai devagar
  (por estação), o afeto cai mais depressa se ninguém o alimenta. A Empatia e o Carisma da etapa dos atributos entram aqui pelas portas desenhadas lá.
- **Os degraus:** conhecido, amigo (afeto 40), amigo do peito (70), inimigo (rancor 60). O amigo do peito ajuda sem ser pago e diz a verdade que dói;
  o inimigo age no querer da semana dele (o boato, a denúncia, o preço baixo na loja, o capanga, a venda ao inimigo do fio), pelo dado e pelo estado.
- **O AMOR E O CASAMENTO:** a corte (pela fala, com afeto 70, os dois livres, pelo dado), o pedido, a festa (custa prata e tempo), o cônjuge que mora com ele
  e tem o próprio querer, que se magoa e pode ir embora (rancor acima do afeto). A família do cônjuge vira laço. (Os filhos ficam fora desta etapa.)
- **O COMPANHEIRO COM QUERER E GANÂNCIA:** cada companheiro quer uma coisa (prata, fama, vingança, uma peça, voltar para casa) e tem um preço. A lealdade é o afeto
  menos o rancor; com a lealdade baixa e uma oferta de fora (de um rival, do dono de uma frente, do inimigo do fio), ele pode trair, pelo dado.
- **A INIMIGA QUE VIRA AMIGA:** o rancor e o afeto podem mudar de lado pelos atos (a captura sem morte, o pai desmascarado, o tempo longe): o motor não proíbe,
  e a volta de quem foi embora é um querer possível.
- **A MORTE COM NOME:** quem morre deixa fatos de peso na memória de quem tinha laço ou afeto por ele; a notícia diz quem ficou.
- Comandos: `gente.py ver PID` (ganha o afeto e o rancor no SÓ O MESTRE; o personagem vê o degrau pelo gesto) · `gente.py corte PID` · `gente.py pede PID`.

## C. O PERIGO QUE CHEGA (H3a): `frentes.py`, `diretor.py`
- **O diretor escolhe pelo peso** (o passo, a força, a distância, e se toca alguém de laço do personagem), e continua não gravando nada.
- **A frente que se espalha:** a frente no passo 4 ou mais, de tipo que anda (a horda, o bando, o culto, o cartel, a praga, a guerra, a calamidade),
  pode abrir um ramo num lugar vizinho, pelo dado do mundo, por semana. Se nenhuma frente viva está a duas estradas do personagem há quatro semanas,
  a chance sobe: o mundo não fica quieto para sempre. No máximo um ramo novo perto dele por mês.
- **A GUERRA:** a ambição do trono no passo 6, ou o reino vizinho (a crônica já tem as guerras velhas), vira guerra: o recrutamento, as estradas fechadas,
  o preço do metal e do pão, o exército que passa, o pedido de armas ao ferreiro (com prata de verdade, de quem paga), e o saque.
- **A PRAGA:** a falta e a praga andam pelas estradas, com gente que adoece e morre pela regra do corpo que já existe.

## As metas (o banco: `provas_peso.py`, dentro do `provas_mundo.py`)
- PS1: a luta e o estresse saem iguais; `provas.py 600` 114/114.
- PS2: a entrada é determinística pela semente e gravada por evento; rodar duas vezes não muda nada.
- PS3: o fio do ferreiro sempre tem antepassado da crônica, herança num lugar que existe, inimigo vivo e cinco chaves alcançáveis pelo estado.
- PS4: o relógio do inimigo anda e recua pela regra; o passo 6 fecha sem volta; o inimigo morto passa a camada seguinte quando houver.
- PS5: a prata fecha a conta em todo o ano (o que o inimigo leva sai de alguém).
- PS6: o afeto e o rancor saem da memória e dos atos; o rancor dura mais; o casamento e a traição acontecem na faixa certa num ano de robôs.
- PS7: no `provas_ano.py 20 robos=5`, cada personagem robô vê ao menos uma frente a duas estradas em cada estação, e nenhum mês tem mais de um ramo novo perto dele.
- PS8: o oculto não vaza: a MESA e a VOZ não mostram número de afeto, relógio do fio nem o nome do inimigo antes da camada que o abre.
- PS9: a MESA cresce no máximo 0,6 KB.

## Fora desta etapa
Os filhos; o reino que o personagem governa; o fio dos rivais (só o personagem tem fio); a reescrita dos 157 dias (o fio nasce agora, como segredo que já estava lá).

## A construção (duas ondas, depois da etapa dos atributos guardada)
1. O fio e a entrada (A), com o banco PS1 a PS5 e PS8.
2. Os laços (B) e o perigo (C), com PS6, PS7 e PS9; depois, a regra no `REGRAS.md`, o GUIA e o `MUDANCAS.md`, e a entrada no save de verdade.
