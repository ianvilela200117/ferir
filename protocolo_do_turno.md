> **MOTOR 6.1 (Dia 379) — VALE ANTES DE TUDO ABAIXO.** Para retomar: `python3 contexto.py`, ler o `BRIEFING.md` (o painel) e o `MESTRE.md`, e depois a matéria de fundo (cânone, regras, estado, último bloco do diário). O jogador quer detalhe primeiro. Onde este texto mandar declarar a tabela no envelope e depois rolar, usar `selo.py` (ele escreve as duas linhas). Onde mandar rodar `reino.py semana`, não rodar: o tick semanal já roda, junto com o clima, as facções, os relógios e o livro. Correr dias: `tick.py bloco N` (saída inteira). XP e cofre: `ficha.py`. Conselho: `conselho.py`. A lista do que mudou: `MELHORIAS_v6.md`. As regras do jogo e as regras do jogador continuam as mesmas; as camadas novas (clima, facções, boatos) estão descritas lá.

# PROTOCOLO DO TURNO — o Mestre segue isto em TODA resposta (Dia 200)

## 0. Antes de responder (sempre; obrigatório depois de qualquer resumo ou conversa nova)
- Ler `claude/estado_vivo.md`, o diário mais novo (`claude/diario_sessao2f.md`) (a ficha de agora), `claude/regras_da_casa_dia199.md`, o fim do envelope mais novo (agora `claude/envelope_sessao2n.md`, desde a tarde do 210; o 2k vai da tarde do 209 à tarde do 210; o 2j vai do 207 à tarde do 209; o 2i do sótão ao Dia 206; o 2h até a rodada 7 do sótão) e o `claude/npcs.json`.
- O `estado.json` e o `estado.md` do projeto são do DIA 159: arquivo, NÃO ficha atual.

## 1. A LISTA DO QUE O MUNDO SIMULA (conferir item por item, todo turno)
Ninguém precisa me lembrar disto:
1. **Laços** (Herkald, Nouliel, Tilde, Ulurve, Brara, Aeliae): 1 momento ou 1 atrito por semana; de vez em quando, PERGUNTAR o que Ferir sente.
2. **XP de Ferir**: toda obra, encantamento, luta, descoberta, feito; conferir o nível (N custa 100 × N).
3. **XP e nível dos NPCs**: `cresce.py xp` na hora (luta: nível do inimigo × 10 cada um que lutou; ajudante 1/4; passo 500; feito 500/1.000; quem MATA um Lendário leva × 10).
4. **A semana dos NPCs**: missões, ouro e XP (`semana_npc.py`, roda no Tick).
5. **CLASSES**: todo NPC em cena age pela classe (família, assinatura, magia). Mago lança feitiço, assassino usa veneno e sombra, runista risca runa, capitão comanda. Guerreiros hábeis usam as técnicas de aura.
6. **MAGIA no mundo**: é comum. Mostrar magos, bruxas, clérigos e runistas em cena; usar o grimório (`feiticos.py`); o dano é multiplicado pelo foco.
7. **Forja e encantamento**: `obra_valor.py` (LEI DO VALOR, Dia 201: tudo soma, sem teto; reforja, conserto e reforço); mostrar a SOMA DE VALORES e os dados.
8. **Relógios** de facção, vilão, culto e Lendários; **vínculos** entre NPCs; **cobiça** das peças.
9. **Cidade**: pilares (Comida, Comércio, Dinheiro, Saúde), livro da casa (ouro que Ferir sabe e o real), comida, material, obras em andamento.
10. **Mundo** (`mundo.py` e `mundo_vivo.py` no tick; mundo.json e mundo_vivo.json: os 8 LENDÁRIOS com desejo, ambição, relógio e rival · MONSTROS GRANDES · POVOS-MONSTRO · TRAMAS de amor, ódio, ressentimento · ESPIONAGEM e redes inimigas · infiltrados): Pressão e eventos, bestiário vivo e avistamentos, fios ativos, pendentes do Envelope (quem chega quando).
11. **Ferir**: PV, Mana, Fortuna, Revés, prática das perícias, pontos de habilidade e talentos não gastos.

## 2. Antes de rolar
- Declarar no Envelope a tabela de cada dado, em **d20** (Dia 204, pedido do jogador: mais variedade), com saída SURPRESA que puxa o `gerador.py novidade`, e só depois rolar. Testes de perícia seguem o `aberto.py`.

## 3. Rolagens
- OBRA: `obra_valor.py`. Teste: `aberto.py` (DOIS DADOS desde o 207: soma de valores + 2d20 explosivos + nível ÷ 10, CD +10; o 20 morde com o outro dado 11+). Combate: X.2 com o 20 que morde; contra MONSTRO ou um contra muitos, `luta.py` (LEI DA FERA + LEI DAS AÇÕES, Dia 203: ações por nível, sem bônus de grupo, golpe que varre, nível ÷ 5 no dano). ANTES de toda luta: simular (`luta.py ARQ sim=2000`, sem valor de jogo) e DECLARAR A RÉGUA no Envelope e ao jogador quando ele puder saber.
- MUNDO: `mundo.py` roda no tick; cada novidade que chega a Ireviel entra na cena do dia em que chega. EXPANDIR: todo turno, pelo menos 1 coisa nova do mundo em cena (gente, lugar, notícia, magia).
- Dado que o personagem não vê aparece como "rolagem oculta".
- ENCANTAMENTO: a PEÇA e o FEITIÇO são escolhidos pelos DADOS (d da peça livre, d do feitiço conhecido; o que não cabe rerrola). Nunca perguntar ao jogador.
- FAÍSCAS: toda resposta usa pelo menos 1 faísca (`mundo_vivo.py faisca 3`) ou do tick: uma ideia nova que junta coisas que já existem. Anotar no Envelope qual foi usada.
- TRAMA que EXPLODE vira cena na mesma resposta. Notícia que chega hoje (mundo.py, mundo_vivo.py) entra na cena de hoje.
- O MESTRE MELHORA SOZINHO: a cada auditoria, escrever no REGISTRO 1 coisa que esqueci e 1 sistema que ajustei.

## 3b. Conferências que eu já esqueci (auditoria 203)
- Mortos não vivem a semana · toda tabela que um script cita ("lista de segredos") tem de existir ANTES de rolar · peça nova no corpo de alguém entra nos bônus dele (espionagem, testes) · cobiça rola toda semana · resultado de Lendário só depois dos choques · estado de infiltrado é só 'solto'/'identificado' (pista em campo à parte) · a CD de espionagem vem do ESTADO da cidade (atualizar quando a cidade mudar).

## 4. Ticks
- `tick.py dia` todo dia. No semanal ele roda o `semana_npc.py` e o `cresce.py tick` e imprime o checklist. Na auditoria (a cada 5 dias), conferir TUDO sozinho e escrever no REGISTRO o que achei.

## 5. Fim do turno
- Envelope (oculto), Diário (cânone), `estado_vivo.md`, `npcs.json`: ler cada um inteiro e salvar no projeto.

## 6. A resposta
⏳ PENDENTE · 🕰️ RELÓGIO · 🎲 ROLAGEM · 🎭 CENA · 👁️ O QUE VOCÊ VÊ · 🧵 FIOS ATIVOS (máx. 7) · 🎯 OPÇÕES · 📊 ESTADO (com Laços) · 📜 REGISTRO.
- Leitura da escolha ambígua no topo. Não facilitar; propor ideias de equipamento; admitir erro (regra 14).

## REGRA DO JOGADOR (Dia 362): sem régua na mesa
- Não mostrar régua de combate ao jogador, a não ser quando Ferir tiver em jogo o poder ou a percepção de ver o futuro (a Visão do Tempo: uma hora à frente, luta curta, só quando ele a usa). Sem isso, o Mestre só pergunta e deixa o jogador "se lascar". A régua segue escondida no envelope para as decisões dos NPCs (o Marechal, o conselho). A parada do bloco é por decisão, não por régua.

## O PEDIDO DO JOGADOR (Dia 366): o tom
- "Quero que você como mestre me leve a uma história que dê medo, emoção, imprevisibilidade, e quando eu conquistar algo eu sinta que conquistei por merecer." O Mestre: perigo de verdade e consequência que fica; nada de atalho nem vitória de graça; o mundo age pelas próprias razões; surpresa pelo dado, nunca contra ele; a conquista vem do plano, do preço pago e do risco corrido.
- OBJETIVO DO JOGADOR (366): ACABAR COM A LIGA DE VEZ. "Quando a gente enfiar a faca, tem que rodar": todos mortos, presos ou servindo a casa.

## MOTOR 7.2 (Dia 402, pedido do rei; o jogador foi avisado)
- **G1 · A GUILDA DOS AVENTUREIROS (Ireviel; abre no 412; mestre: o Starkald):** na abertura 2d6+6 membros (nível 10 a 40). Toda semana: **missões privadas** d20 (1-8 nada · 9-16 um contrato · 17-19 dois · 20 surpresa: gerador missão; a coroa leva 1d6×20 por contrato) · **missão da cidade** (a coroa paga 300 por semana) d20 + nível do mestre ÷ 20: 1-3 desastre (1d4 feridos, d20 cada: 1-3 morre) · 4-9 1d6 kg Comum · 10-15 1d4 kg Incomum ou 0,5 kg Raro · 16-18 1 kg Raro e um RUMOR DE NÚCLEO (fera Épica+ do bestiário: vira Caçada) · 19+ 0,5 kg Épico ou NÚCLEO À VENDA (d6: 1-5 Épico, 3d6×1.000 · 6 Único, 3d6×3.000; dura uma semana) · 20 natural: isso e surpresa. **Ordem de compra:** a Intendente compra se o cofre ficar acima de 10.000; senão o rei decide.
- **G2 · A GUILDA DOS MINEIROS (Levis; abre no 409; mestre: o Gurka; forma C, só as minas de baixo):** 200 por semana · 2d6×10 kg de ferro por semana (um quinto à forja; o resto ao mercado: o ferro cai 5 por semana até 80 em Levis e Ireviel) · Comércio de Levis +1 enquanto funcionar · d20: 20 → veio novo (d6: 1-3 Incomum · 4-5 Raro · 6 Épico; 1d4 kg) · Saúde de Levis +1 no 423.
- **G3 · O RECRUTAMENTO:** 20 lanças da cidade (prontas no 423; +280 por semana) · o CHAMADO ANUNCIADO: +3 no chamado da semana; quem entra pede uma peça da forja (Raro+) no lugar de soldo, dentro de uma lua.
- **G4 · A CURA:** sara 1/10 do PV máximo por noite de descanso, para todos.
- **TETO LENDÁRIO DE UMA PEÇA QUE ALCANÇOU MAIS:** ficam 3 efeitos e a magia, pela ordem rolada.
- **G5 · O ESTOQUE DA CIDADE (403, ordem do rei; vale desde a semana do 406):** a Intendente separa 400 por semana para material de forja nos mercados das quatro cidades; d20 por semana: 1-10 Comum, 2d6 kg (12/kg) · 11-17 Incomum, 1d4 kg (50/kg) · 18-19 Raro, 1 kg (200/kg) · 20 Épico, 0,5 kg (800/kg: passa do orçamento, o rei decide) ou um rumor de núcleo; o que sobra volta ao cofre; núcleos pela ordem do G1 (compra se o cofre ficar acima de 10.000); nomes do Livro pelo gerador.py material. · **O CHAMADO** rola **d20+3** desde o 406 (G3; corrigido na rotina.json).
- **G6 · O DESCONTO DOS FORÇADOS (noite do 406, palavra do rei; o jogador foi avisado):** enquanto os condenados ao trabalho forçado servirem (a conta viva está em `estado.json › forcados.n`, G41; no 503, **131**: os 78 do Ardenghi, os 2 saqueadores da costa, o Skarkek, os 6 da guarda da Torre Acesa, desde o 434 os 32 da barca da Liga (servem em Levis) e, desde o 502, os 12 do vau com o Zutocca (as minas de cima de Levis, para os da Mina Fechada); cinco anos a contar do 401, do 404, do 434 e do 502), toda **OBRA DO REINO** nova (`reino.py projeto`, em qualquer das quatro cidades) custa **quatro quintos** do preço: cobrar com `ficha.py cofre` o valor já descontado, arredondado para cima. **Não vale** para obra já paga, forja, material, soldo nem para a despesa semanal das guildas. Quem foge, morre, é resgatado ou toma a marca da Mão Queimada sai da conta: com **menos de 44** servindo (a metade) o desconto acaba. Lembrar na auditoria de 5 em 5 dias: contar os forçados.
- **G7 · A SÉRIE DE OFÍCIO (dia 422, palavra do rei; o jogador foi avisado):** a forja grande pode trocar a SÉRIE de armas da semana por uma série de FERRAMENTAS para uma cidade (picaretas, ferraduras e eixos, arados, anzóis e âncoras, lâminas de físico): custo de 300 a 600 conforme a série (a cidade de fora paga metade); UMA série por semana na forja grande, e na semana dela a série de armas não sai (o Herkald não ganha o XP das armas). Outras forjas do reino (a fundição velha de Levis; ferreiros pagos em Farenta) podem fazer uma série ao mesmo tempo, pagas à parte. EFEITO quando fica pronta: **+1 (mod) num pilar da cidade, até o 480** (o inverno; o motivo leva 'até o 480' para vencer sozinho). Não acumula: duas séries no mesmo pilar da mesma cidade valem +1. Não substitui obra: a obra dá passo DE VEZ; a série só ajuda o dado.

### G8 — O MUNDO QUE SE MEXE (pedido do jogador, Dia 422)
- **A (tick.py, corrigida no 423 pelo jogador: 'a PRESSÃO deve rolar 3 eventos'):** quando a PRESSÃO enche, saem **3 EVENTOS DE MUNDO**: 1 LONGE (só terras fora do reino e dos vizinhos), 1 PERTO (Ireviel, Levis, Marasar, Farenta, Lumade, o Delta, o brejo do oeste, a costa) e 1 ALEATÓRIO (qualquer terra). O mundo.py do dia voltou ao de antes (1 novidade por dia, 3 no tick semanal, terra aleatória). O tick do 423 rodou com 3 novidades diárias (a leitura errada do Mestre); o que ele trouxe fica, porque já chegou à casa.
- **B (a cena):** toda cena abre com uma coisa do mundo que chega à casa **só se a casa tiver como saber** (a notícia chegou pelo dado, alguém viu, um espião, um viajante, um sinal no céu). Sem canal, não chega. Nada que JÁ CHEGOU fica guardado pelo Mestre mais de 3 dias.
- **C:** as surpresas e faíscas atrasadas saem, uma ou mais por cena, até zerar a fila.
- **D (faccoes.py):** facção INIMIGA ou hostil **não dorme**: no 2-8 da semana rola 1d6: 1-3 junta gente (força +1) · 4-6 age pelo objetivo (relógio +1). A casa vê o sinal só pelo canal de B.

### G9 — A TRAVA DA LUTA (pedido do jogador, Dia 426, depois do erro da forquilha)
- **Antes de toda luta:** `combate.py monta ...` agora mostra a CONFERÊNCIA (os feitiços e as peças de cada um na ficha, e o que o estado vivo e o cânone dizem que a pessoa carrega) e NÃO MONTA sem `conferido=1`. O Mestre confere peça por peça (gorjal, foco, maça, lança) e o nível, e acerta a ficha antes.
- **Os feitiços entram em lista** (`"magias"` no json; o luta.py usa o primeiro que tem a rodada). Quem tem feitiço forte lança desde a 1ª rodada. O feitiço da Essência que o bicho teme vai na ficha (o fogo contra o Morek).
- **Depois de toda luta:** se alguém morreu ou caiu, o luta.py imprime ⛔ G9 e o Mestre PARA DENTRO DA HORA, antes de o tempo andar, e oferece ao jogador o que o rei sabe: ERGUER O CAÍDO (Luz 6º, até 1 hora), o SERVO ARMADO (a receita do rei), Medicina, onde estão os corpos.
- **Antes de dizer "não dá":** o Mestre procura nos livros (estado vivo, cânone, grimório) o que o rei já sabe e tem. Nada de responder de memória.

### G10 — A PERGUNTA PASSA PELA CABEÇA DE QUEM RESPONDE (pedido do jogador, Dia 427)
- **Pergunta DENTRO DO JOGO** (o que o rei saberia, leria, perceberia ou acharia; o que um conselheiro aconselha): o Mestre rola o saber da pessoa com `python3 saber.py DOMINIO DIFICULDADE "pergunta" [quem=Nome] [mais=N]` e responde do tamanho da margem. Rei bom de forja responde bem de forja; rei fraco de gente responde mal de gente. O conselho também: cada cadeira rola o dela (`quem=Nome`), e quem é do ofício sabe mais.
- **Graus:** FALHA FEIA = a pessoa acredita numa coisa errada (à mesa: "o rei acha que..."; a verdade fica no envelope) · FALHA = não sabe, só o óbvio · SUCESSO = o essencial · GANHO = e um detalhe útil · EXTRAORDINÁRIO = tudo e uma pista nova.
- **O ERUDITO do rei** (talento do 120): 1 vez por sessão vira uma falha num fato verdadeiro que ele plausivelmente saberia.
- **Pergunta FORA DO JOGO** (regras, código, scripts, como o jogo funciona, "você está rolando a pressão?"): resposta inteira e direta, sem dado.
- O que o Mestre já procurou nos livros e é FATO DA FICHA (o que o rei tem, o que ele aprendeu) não se rola: o rei sabe o que está escrito que ele sabe (a G9).

### G11 — A VIGIA DO REINO (pedido do jogador, Dia 428: "temos que traçar planos para os monstros no nosso reino, não quero eles atacando livre"; o jogador foi avisado)
- **O PLANO:** todo monstro Épico ou maior nas terras do reino, e todo Raro que ameace gente, tem uma linha no `campanha_cacada.md`: quem VIGIA, quem CAÇA e em que ordem. A caçada planejada segue a G9.
- **O POSTO DE VIGIA:** gente de olho no bicho (a Guilda, os do Croque, a Luz do Cais, os salineiros, os mineiros, os barqueiros, as torres). Custa **50 por semana por posto** (a Intendente paga, no livro). No máximo **1 posto por bicho**. As torres de vigia de Ireviel (obra, pronta no 449) valem um posto de graça no rio e na várzea de Ireviel.
- **QUANDO O BICHO VIGIADO SE MEXE contra o reino** (o tick traz: caça perto do habitat, gado ou gente some, assalta estrada, destrói ponte ou mina, atrai monstros menores, cria, marca território, aparece de dia), o Mestre rola a vigia: `selo.py dr ID "a vigia de BICHO" d20+2 "1-7: não viu a tempo: o dano vem inteiro | 8-14: AVISO A TEMPO: gente abrigada e gado recolhido, o dano cai pela METADE | 15-21: o aviso e o LUGAR EXATO: o dano cai pela metade e a casa ganha um RUMOR EXATO (fraqueza, toca ou drop) | 22+: o bicho é PEGO NO LUGAR: abre caçada já, com SURPRESA na primeira rodada | 20n: SURPRESA (gerador novidade)"`.
- **O canal (G8-B):** a notícia do bicho vigiado chega no mesmo dia, pelo posto. Bicho SEM posto age livre, como antes (o dado do tick inteiro, a notícia pelo caminho de sempre).
- **Equilíbrio:** a vigia não mata nem afasta o bicho; ela tira a surpresa dele e dá à casa a hora e o lugar. Matar é a caçada.

### G12 — AS GUILDAS DO MUNDO (pedido do jogador, Dia 432: "faltam guildas pelo mundo, de verdade, que agem com chefes"; aprovada como proposta; começa no tick semanal do 434)
- **Seis guildas grandes** fora do reino (`mundo_vivo.json`, "guildas"), geradas no dado (GU1 a GU6 no envelope): o Círculo da Areia Cantante e a Torre dos Sete Véus (magos, Yaelane), os Arpões do Sal Vermelho (caçadores, Shizess), a Ordem da Tocha Branca (cruzados, Telosus), a Companhia do Último Gancho (caçadores, Qulosus) e as Mãos de Breu (ladrões, Qulosus). Cada uma tem CHEFE com nome e nível (175 a 300), dois membros fortes, força 1 a 6, cofre, FAMA, um OBJETIVO com relógio de 8 e uma postura para a casa.
- **Toda semana** o tick roda `guildas.py semana`: d20 por guilda (contratos, recrutas, objetivo, CAÇA DE MONSTRO do bestiário vivo, EXPLORAÇÃO de lugar que guarda núcleo, GUERRA DE GUILDA, compra no mercado, procura a casa, o chefe sobe, gesto público, surpresa). Hostil não dorme (como a G8-D). A tabela inteira está no cabeçalho do `guildas.py`.
- **Elas disputam com a casa:** o bicho que uma guilda mata sai do mundo (e o núcleo é dela); o lugar que ela esvazia fica vazio. O chefe de cada uma é NPC de verdade: entra em cena com `tracos.py`/`npc.py` quando aparecer (a ficha nasce na primeira cena).
- **RANKING DE FAMA** (`guildas.py ranking`), com a Guilda dos Aventureiros de Ireviel (a da casa): ela ganha fama com missão da cidade bem feita (+1), caçada de bicho Épico ou maior (+3), feito grande (+2) (`guildas.py fama casa +N "motivo"`).
- **A notícia** de cada movimento segue a G8-B (pelo dado, com atraso, ou não chega sozinha); o que toca o reino (o rio de Ireviel, um bicho das terras do reino) chega mais fácil.

## MOTOR 8 (Dia 433, pedido do jogador: "pode aplicar todos"): as ideias de D&D e dos RPGs online, G13 a G22
O jogador aprovou as dez de uma vez; o Mestre as escreveu equilibradas. Valem daqui em diante; nada do que já foi rolado muda.

### G13 — O COVIL E AS AÇÕES LENDÁRIAS (luta.py)
- **AÇÕES LENDÁRIAS:** bicho Lendário faz 1 golpe a mais por rodada fora da vez dele, Mítico 2, Primordial 3, sempre em quem o feriu por último (o luta.py faz sozinho pela categoria; `"lendarias": N` na ficha muda o número; gente não tem).
- **O COVIL:** bicho Épico ou maior lutando NA TOCA dele ganha `"covil": {"nome", "dano", "cd", "efeito"}` na ficha. No começo de cada rodada, d6: 1-2 o covil respira · 3-5 acerta um do grupo (resistência d20 + nível ÷ 10 contra a CD: falha, o dano inteiro e o efeito; sucesso, metade) · 6 acerta TODOS (metade do dado; quem resiste não leva nada). O dano do covil vai pelo degrau do bicho (Épico 4d6 · Único 6d6 · Lendário 8d6 · Mítico 12d6 · Primordial 20d6; CD 15 + degrau × 2). Fora da toca, sem covil.
- Antes da luta, a G9 confere também o covil e as lendárias da ficha do bicho.

### G14 — AS MASMORRAS POR SALAS (masmorra.py)
- Lugar fechado (Ithium, Alnesar, Quoium, Iroule, Eryssa e os que vierem) vira um mapa de 5 a 9 salas, gerado no dado na primeira vez que a casa entra ou manda olhos: `masmorra.py gera NOME CAT "o que guarda"`. A última sala é O CORAÇÃO. A tabela das salas está no cabeçalho do script. A casa escolhe o caminho sala a sala; o mapa inteiro fica oculto (`masmorra.py ver NOME`; o Mestre vê tudo com "tudo").
- Uma sala por cena curta; uma masmorra grande leva um dia. Sair e voltar deixa o lugar se mexer (o que habita sabe que alguém entrou: +2 nos perigos da volta).
- Sala de TESOURO (leitura do Mestre, 437): a G17 pelo degrau do LUGAR; como não há bicho, o 1-6 ("nada além do bicho") vira MOEDA.
- O GRITO QUE DÁ MEDO (traço do gerador; 437): roda no luta.py ("grito": {cd}): na 1ª rodada em que o bicho age, cada um rola Vontade (2d20 + nível ÷ 10 + peças contra medo, "vontade_medo") contra a CD + 14; falha: AMEDRONTADO (G16: só o feitiço de longe, −2 no ataque; rola de novo a cada rodada para sair).

### G15 — O TEMPO LIVRE DA CASA (toda semana)
- No tick semanal, até 3 NPCs da casa que não estejam em missão fazem UMA atividade (o jogador escolhe; sem escolha, o Mestre pega os parados pela ficha): **TREINAR** (uma perícia ou técnica: +1 de prática; 10 semanas = sobe um grau; custa 50) · **PESQUISAR** (uma pergunta ao Livro pelo saber.py com +2) · **TRABALHAR** (1d6 × 50 ao cofre) · **FESTEJAR** (opinião +5 de alguém; um boato do tick chega à casa; custa 1d6 × 20) · **CURAR-SE** (o ferido sara o dobro na semana). O dado vai pelo selo.py.

### G16 — AS CONDIÇÕES (nome curto, efeito fixo; na ficha da luta e na cena)
- **ENVENENADO:** −2 no ataque; o dano do veneno por rodada até tratar (Medicina CD 15) · **AGARRADO:** não se move; −2 na Defesa; sair: Força ou Agilidade contra a CD de quem agarra · **CAÍDO:** −4 na Defesa contra corpo a corpo; levantar gasta 1 ação · **AMEDRONTADO:** não avança contra o que teme; −2 no ataque; Vontade CD 15 a cada rodada para sair · **CEGO:** −8 no ataque; quem o ataca, +4 · **ATORDOADO:** perde a próxima rodada · **SURDO:** não ouve aviso nem ordem; magia de voz não o pega.
- **EXAUSTÃO** (graus 1 a 5): −1 por grau em todo teste e no ataque; o 5º derruba. Ganha 1 grau: noite sem dormir; marcha forçada; calor forte de armadura (uma tarde); veneno grave. Perde 1 grau por noite de descanso (e o G4 não cura PV na noite em que tira exaustão do grau 3 para cima). Na ficha: `ficha.py set exaustao N "motivo"`; nos NPCs, uma nota.

### G17 — O TESOURO DO COVIL (quando o bicho Épico ou maior morre na toca dele)
- Além do núcleo e dos despojos, d20 pelo degrau do bicho: 1-6 nada além do bicho · 7-12 MOEDA dos que ele comeu: degrau × 1d6 × 100 · 13-16 MATERIAL (gerador.py material, um degrau abaixo) · 17-19 uma PEÇA ANTIGA de quem morreu ali (um degrau abaixo; tem história e às vezes dono vivo) · 20 as três coisas. Pelo selo.py; o que for de alguém, alguém vem buscar.

### G18 — O BÔNUS DE CONJUNTO (a forja do rei)
- Duas ou três peças forjadas ou AJUSTADAS pelo rei para o MESMO portador, com Sob Medida e pelo menos uma Essência em comum, podem ser marcadas como CONJUNTO (o rei declara antes da obra ou do ajuste; o ajuste de uma peça velha gasta uma noite na Fornalha).
- **2 peças:** +1 efeito MENOR de conjunto (d6 pela Essência comum: +1 na Defesa · RD +2 contra a Essência oposta · +1 no ataque · 1x por cena rerrola um teste de resistência · +1d6 de dano da Essência · não pode ser desarmado). **3 peças:** e +1 efeito MAIOR (1x por cena um feitiço da Essência de 1º a 3º círculo sem Mana · ou dobra o efeito menor). O conjunto só vale com todas vestidas; o requisito de nível de cada peça segue valendo.

### G19 — AS MISSÕES DE CLASSE (os heróis da casa)
- NPC herói da casa que passa do nível 100, 150, 200 ou 250 pode abrir uma MISSÃO DE CLASSE (o jogador pede, ou o Mestre oferece quando o NPC chega lá): uma cadeia de 3 passos (gerador.py missao, um grau por passo), na ficção do ofício dele. Cumprida: a classe sobe uma raridade (Comum → Incomum → Rara → Épica → Única → Lendária) e ganha 1 habilidade nova da árvore dele (pelo Livro). Falhada: a cadeia fecha por uma lua. Uma missão de classe por vez na casa.

### G20 — OS EVENTOS DE MUNDO COM PRAZO
- Em toda LUA NOVA, d20: 1-14 nada grande · 15-19 um EVENTO GRANDE é anunciado (d6: 1 uma horda ou bando desce · 2 uma fera grande muda de terra · 3 a coberta afina numa região (magia selvagem, mortos que se mexem) · 4 um torneio ou feira das guildas · 5 um mercado de núcleos e relíquias · 6 uma praga ou fome), com PRAZO de 2d6 + 7 dias à vista de todos · 20 dois eventos.
- Quem participa soma CONTRIBUIÇÃO (feitos na cena; as guildas da G12 rolam a delas, d20 + força × 2); no fim, a recompensa vai pelo ranking: 1º lugar fama +5 e o prêmio grande (núcleo, relíquia ou terra), 2º e 3º prêmio menor; quem não foi, nada. Se ninguém der conta, o evento cobra da terra.

### G21 — A REPUTAÇÃO (reputacao.py)
- Um número de −100 a +100 por cidade, por poder e por guilda (as faixas e o guia estão no script). Abre preço, missão e porta, ou fecha. A partida (433) saiu das relações do reino × 20, das posturas das guildas × 30 e, nas cidades e nos aliados, do que a casa viveu com eles (no envelope).

### G22 — OS TÍTULOS COM EFEITO (habilidades.py titulo)
- Todo FEITO GRANDE do rei (matar pela própria mão bicho Épico ou maior · obra Mítica ou acima · vitória em batalha que ele comandou · julgamento em praça · uma cidade salva) pode dar um TÍTULO (d6 pela ficção do feito: 1-4 nada além da glória · 5-6 um título). O título tem efeito pequeno e estreito (+1 ou +2 num teste ou contra um tipo de inimigo; uma porta que abre) e o mundo o conhece (fama da casa +1). Os títulos somam, mas cada um só vale no que nomeia.

### G23 — O EXÉRCITO DE OSSO (proposta do Mestre, APROVADA pelo jogador no 437)
- O que o Livro já dava: Servo de Osso (4º, 1 dia) · Toque do Ceifador (quem o Toque derruba a 0 levanta como servo) · a Receita do Servo Armado, a Mestra (o corpo; um núcleo no peito; a palavra gravada; o nome; o morto ACEITA pelo Falar com Morto; metade do nível em vida, 3/4 se aceita, inteiro com núcleo Mítico) · a Tenaz de Eiurvo e o Osso Gravado no preço · o Osso que Cresce · o Senhor dos Servos. Osso cobra sempre: 1d6 × círculo de PV por conjuração.
- (a) O servo do TOQUE anda até a próxima aurora, com metade do nível, a não ser que a Receita do Servo Armado seja feita no corpo antes dela.
- (b) MONSTRO como Servo Armado: pode. A "arma" do bicho é o corpo: o núcleo do peito é da categoria DELE (o próprio coração serve, e então não vai à forja). Metade do nível; o bicho que fala pode aceitar: 3/4. Guarda tamanho, Essência e poder; perde a regeneração e o que vinha da cabeça. O corpo serve enquanto está inteiro (num lugar frio, uma semana).
- (c) O TETO de servos armados ao mesmo tempo: 1 a cada 50 níveis do rei, dobrado pelo Senhor dos Servos; os de 1 dia contam enquanto andam.
- (d) O PREÇO por aurora (a palavra): 1d6 × 4; a Tenaz de Eiurvo e o Osso Gravado cortam pela metade cada um (os dois juntos: 1d6).
- (e) O MUNDO: na primeira vez que uma cidade vê o exército andando, reputação −5 nela (G21).

### G24 — AVISAR AS HABILIDADES (pedido do jogador, 437)
- Sempre que o rei (ou a casa) puder usar uma habilidade, um feitiço, uma peça ou um talento que mude o que está para acontecer, o Mestre AVISA antes, com o custo, e espera a palavra do jogador quando a escolha for dele (a Visão do Tempo e a régua continuam só quando o jogador pede: o aviso diz que ela está livre). O aviso vai numa linha 🛠️ HABILIDADES À MÃO, antes das 🎯 PERGUNTAS.

## MOTOR 9 (Dia 437, pedido do jogador: "revisão completa... magias, leis, habilidades, talentos, como um jogo completo"): o LIVRO NOVE, G25 a G34
O texto inteiro está em `compendio/08_livro_nove.md` (a aba "Livro Nove" do Livro). A revisão que o gerou: `REVISAO_MOTOR9.md`. Aqui, só o que o Mestre tem de lembrar a cada turno.

### G25 — CRIAS E MONTARIAS (Livro Nove 8.5)
- Cria vem de ninho, de "cria no ventre", de compra. Cresce em uma lua por degrau; come degrau × 20 por semana; sem laço, d6 1-3 foge ou ataca. Adulta: metade do nível do pai; sobe com XP. Teto: uma por 100 níveis do dono.

### G26 — O DESPERTAR (Livro Nove 4)
- Nos níveis 100, 200 e 300, um Dom (com preço). Quem já passou escolhe agora; NPC recebe no d12 quando entra em cena (declarado no envelope).

### G27 — O CÓDIGO DE IREVIEL (Livro Nove 10.2)
- Édito: o rei propõe, o conselho vota (`conselho.py`), vale no tick semanal seguinte. Teto: 2 + Legitimidade ÷ 3. Passar por cima do voto: Legitimidade −1. O efeito entra pelo `reino.py mod` e pelo livro da semana; o preço também.

### G28 — CANÇÕES DE FEITO (Livro Nove 11)
- Feito grande + um cantor: d20 + Fama. 16+: corre o mundo (+1 de Fama e +1 permanente num atributo, entre dois oferecidos) e anda 1 no relógio de um rival. Uma por lua.

### G29 — AS BÊNÇÃOS DAS FÉS (Livro Nove 12)
- Uma bênção por pessoa, pelo voto da fé. Quebrar o voto tira a bênção e custa 10 de reputação com a fé.

### G30 — AURA ALTA, ARTES DE ARMA E ENCADEAR (Livro Nove 3)
- Luta Mestre e nível 50: técnicas até o 4º círculo; Luta Lendário e nível 150: até o 6º; +1 técnica a cada 50 níveis. A Arte que fere: dano da arma + 2d6 × círculo, com METADE do multiplicador da arma. Vale para os heróis da casa e para os inimigos (Lei 7). As técnicas de cada um são escolhidas pela arma e declaradas no envelope antes da primeira luta em que entram; vão para a ficha de combate (G9).

### G31 — A MAGIA QUE FALTAVA (Livro Nove 1 e 2)
- Truques (1 de Mana) · concentração (um feitiço de cena por vez) · ritual (utilidade e cura em 1 hora: metade da Mana) · pergaminho · escolas opostas e o Choque · feitiço de assinatura · feitiço composto · 39 feitiços novos (a lista fechada tem 286).
- **Feitiço de ÁREA entra na ficha com METADE do multiplicador do foco, sempre** (erro achado na revisão: a Chuva de Brasas estava inteira).
- A MANA volta inteira com uma noite de sono (a linha do Livro para os recursos: Estamina e Foco; 448: o Mestre não lançava). Lançar na aurora: `ficha.py mana cheio`.
- Feitiço de Sangue ou de Osso PRESO EM PEÇA não cobra sangue de quem a usa (a peça pagou na obra): era assim que se jogava; agora está escrito.

### G32 — ITENS (Livro Nove 7)
- Peça que Cresce · Arma Viva (d20 na obra Mítica com núcleo de criatura que falava: 19-20) · Efeito Selado · Desmanchar · Fundir · a lista fechada de consumíveis (poções, óleos, frascos).

### G33 — MONSTROS (Livro Nove 8)
- Dezesseis traços novos no gerador · Resistência Lendária (1, 2, 3 por dia) · a segunda FASE dos chefes Únicos ou acima aos 50% (d6) · NOMEADOS (o gerador avisa: 1 em 20).
- Traço que o `luta.py` não roda: o Mestre escreve no envelope, ANTES da luta, como vai aplicá-lo, e lê a saída inteira (G9).

### G34 — MASMORRA (Livro Nove 9)
- A armadilha tem tipo (d12) · a sala de segredo pode ter enigma (d8) · O RELÓGIO: da quarta sala em diante, d6 ao entrar; com 1, um perigo de sala não vista vem até a casa · dormir lá dentro cura a metade e rola o relógio duas vezes.

### A linha 🛠️ HABILIDADES À MÃO (G24)
- A fonte é `python3 habilidades.py mao` (a ficha de habilidades do rei foi refeita no 437: feitiços, peças com carga, receitas). Depois de cada uso: `habilidades.py usa "Nome"` e `habilidades.py carga "Nome" -1`. As cargas de cena e de dia são recarregadas pelo Mestre ao virar a cena e o dia.

## MOTOR 9b (Dia 438, pedido do jogador: "antes de continuar o save, fazer todas as correções do 4"): G35 a G37 e os scripts do Livro Nove

### G35 — OS OFÍCIOS DE COLETA (Livro Nove 14; `coleta.py`)
- Coleta com grau pelo uso; equipes de 50 por semana que o tick semanal rola sozinho; a esfola soma 10% de despojo por grau.

### G36 — AS FESTAS DO CALENDÁRIO (Livro Nove 15; `festas.py`)
- O tick diário avisa da festa de hoje e das dos próximos 7 dias. O efeito de base vale sempre; o ganho só se o rei paga (o Mestre pergunta ao jogador quando a festa está a até 7 dias).

### G37 — O ATLAS DE MASMORRAS (Livro Nove 16; `atlas.py`)
- O tick semanal rola o boato (d20, 18+). `atlas.py ver tudo` é só do Mestre. Lugar novo que o mundo gera entra no atlas (`atlas.py nova`).

### G38 — O QUE É "POR SESSÃO" (Dia 457, pergunta do jogador: "quando recupero o Erudito?"; o jogador foi avisado)
- O Livro diz "1x por sessão" (o ERUDITO, a Oportunidade do Motor) e não diz o que é uma sessão. O jogo aqui é contínuo, sem noite de mesa marcada, então a SESSÃO é a **SEMANA DE JOGO**: vai de um tick semanal ao seguinte.
- O que é "1x por sessão" **volta no tick semanal** (o próximo é o do 462). É um recurso no `ficha.json` com `renova: semana`: o tick o enche sozinho; gastar é `python3 ficha.py usa Erudito`.
- O ERUDITO pode ser usado de dois jeitos (os dois gastam a vez): o jogador pede um fato e a resposta é verdadeira (o texto do talento), ou vira uma FALHA do `saber.py` num fato verdadeiro (G10).

### G39 — OS ENCADEAMENTOS (Dia 502, pedido do jogador: "se ativar um, ative o outro para não esquecer"; `encadeia.py`)
O que depende de outra coisa agora vem ligado no script, e o Mestre não precisa lembrar. A lista inteira está no topo do `encadeia.py`.
- **LUTA → XP.** Todo `luta.py` de luta de verdade (não o simulador) lança sozinho, no fim, o XP de quem lutou e ficou de pé. É nível do caído × 10 × caídos, × 10 se for Lendário, Mítico ou Primordial e × 5 se for chefe; no enxame vale `quantos`. Ferir recebe pelo `ficha.py` e os outros pelo `cresce.py`. Depois ele lembra o despojo e anota no envelope. `sem_xp` no comando desliga (luta de treino). Quem ajudou sem estar na ficha da luta ganha 1/4, à mão, no `cresce.py xp`.
- **OBRA → XP.** `obra_valor.py ... lanca=1 ajudantes=A,B` lança o XP de Ferir e 1/4 para cada ajudante. Sem `lanca=1` o script mostra as duas linhas prontas. `teto=lendario` para a peça no teto (sem núcleo): os 20 seguem dando efeito, o QUASE e a Obra-Prima não passam do teto, e a magia sai da faixa da categoria final.
- **NÍVEL → O RESTO.** Quando o `cresce.py tick` sobe um NPC, o `encadeia.subiu` faz o resto na hora:
  - (a) a ficha de combate ganha PV +2 por nível (Motor IV) e o `nivel_ref` novo;
  - (b) se a FAIXA da classe mudou (20, 50, 100, 150), corre a PROVA no d6: 1-2 falha e fica `prova_pendente`; 3-6 passa, e a classe sobe para uma da mesma família na raridade nova, sorteada do Livro, guardando as assinaturas antigas;
  - (c) no 100, 200 e 300, o Despertar (`despertar.py rola`);
  - (d) no 50, 150, 200, 250 e 300, as Artes da arma (`artes.py aplica`).
- **REI SOBE → ESCOLHA.** Cada ponto (a cada 3 níveis) e talento (a cada 10) do rei fica em `ficha.json › escolhas_pendentes` até o jogador escolher (`python3 ficha.py escolhido "TALENTO do 60"`). O `ficha.py ver` e o tick mostram o que está em aberto.
- **TODO DIA → AS PENDÊNCIAS.** O tick diário roda `encadeia.pendencias(3)` e põe no resumo:
  - prazo da casa que vence em 3 dias e prazo vencido;
  - escolha do jogador em aberto;
  - herói sem o Dom do nível dele;
  - ficha de combate de nível velho;
  - Prova da classe por passar.
  À mão: `python3 encadeia.py pendencias [DIAS]` (a 🧵 do turno lê daqui) · `python3 encadeia.py sincroniza` (todas as fichas de combate pelo nível).
- **TODA SEMANA → O DESPERTAR.** O tick semanal roda `despertar.py rola` depois do `cresce.py` (pega quem escapou).
- **EVENTO QUE "VOLTA EM 1d6 DIAS".** O tick rola o d6 na hora e põe na agenda o dia em que o evento volta. Antes ficava escrito e ninguém rolava (481).
- **AURORA → O DESCANSO (508).** O tick devolve sozinho, a cada aurora, a Mana inteira ao rei e 1/10 do PV (G4). Numa noite sem sono, pôr `estado.json › tempo.sem_sono = true` ANTES de rodar o dia. É noite de vigília, de luta ou de marcha, e ela dá a Exaustão da G16. O 509 rodou sem isso, e o descanso foi desfeito à mão.
- **FIM DE LUTA → O PV DO REI (507).** O PV do rei no fim da luta vai à ficha sozinho. A ficha de combate dele segue o nível e o PV do `ficha.json` (`encadeia.py sincroniza`; as pendências avisam se não bater).
- **O QUE É OCULTO NÃO VAI À MESA.** Nas pendências, item oculto da agenda aparece sem o texto.
- **O MODIFICADOR DE CIDADE.** As pendências acusam modificador com chave fora dos pilares ou com prazo sem data ('até o N').
- O que ainda é à mão (fica no checklist): o XP da semana de quem fez algo fora de luta e obra (`cresce.py xp`, pela tabela XVI.4); o despojo; a Prova contada na cena.

### G40 — O FOCO COM FEITIÇO QUE O REI NÃO SABE (Dia 502, pedido do jogador: "ver se tem como colocar feitiços que não sei"; o jogador foi avisado)
- **Pode.** O feitiço que o rei sabe já conta como a receita do encanto. O que ele não sabe pede a **PESQUISA DE RECEITA** daquele feitiço (XXIII.9 e XI.6). Antes da primeira tentativa, o Mestre escreve no envelope a receita verdadeira: os 4 componentes e a condição.
- **O teste:** d20 + Inteligência ÷ 5 + Encantamento (hoje 23 + 6 = **+29**) contra a CD do grau, em ordem: Fragmento 15 · Esboço 20 · Receita 25 · Receita Mestra 35.
  - Cada tentativa custa **um dia** e o material do componente.
  - Cada fonte tira 2 da CD, até −4 por tentativa: um texto antigo, uma obra antiga, um mestre (uma vez cada conversa) ou uma ruína.
  - A falha rola a Serendipidade (XI.6).
  - Peça Lendária ou acima pede a **Receita Mestra**: quatro graus, ao menos quatro dias por feitiço.
  - A Receita dá 500 de XP e a Receita Mestra 1.000 (com `lanca=1`, o XP vai sozinho, G39).
- **Os tetos (o equilíbrio):**
  - (a) o círculo do encanto nunca passa da **condutividade do condutor** (XI.8; o shasha é 8, o tiald 10);
  - (b) pela categoria da peça (a mesma faixa do X.2): até Lendária, do **1º ao 6º**; o **7º e o 8º** só em peça **Mítica ou Primordial** (pede núcleo, ou um ano de vida);
  - (c) o **9º não se grava** (o preço é do conjurador);
  - (d) no 7º e no 8º, a fonte tem de ser um Lendário, uma Receita Mestra ou um grimório antigo.
- **Quantos por peça:** 1 encanto; 2 com condutor de condutividade 5 ou mais; **3 em peça Lendária ou acima** (XI.8).
- **O uso:** o feitiço da peça sai **1x por cena, sem Mana**, pela mão de quem a empunha (mais vezes só com os 20 do encanto). O multiplicador é o da peça, não o do Foco de Osso.
  - O componente que o Livro pede ao lançar (o núcleo de Luz da Ressurreição, a água de três templos, "algo que o morto amou") **segue sendo pedido a cada vez**.
  - O que se grava na peça é o feitiço, não o preço dele.
  - O feitiço de efeito **permanente** ou de um ano (a Muralha de Cidade, a Fortaleza do Chão, o Selo Santo) sai da peça **1x por semana**. O que já tem limite próprio ("1x por estação", "1x na vida") guarda o limite.
- **O outro caminho:** aprender o feitiço numa aula (uma por semana, com quem sabe). Daí em diante ele conta como receita, sem pesquisa.

### G41 — OS FORÇADOS NOS PIORES TRABALHOS (Dia 503, palavra do rei: "nossos presos que vão para o trabalho forçado vão aos piores trabalhos, para poupar os nossos"; o jogador foi avisado)
- **O que é:** todo condenado ao trabalho forçado da casa vai ao pior trabalho que houver onde ele serve. São as minas de cima e o pó, o dique na cheia, a muralha na tempestade, a cal e o esgoto. A gente da terra sai desses trabalhos.
- **O GANHO (poupar os nossos):**
  - quando um dado do reino ou do tick der acidente de obra, desabamento, febre de mina ou fogo de oficina numa cidade com forçados, quem morre ou adoece é forçado, não gente da terra;
  - o Mestre declara isso na tabela antes de rolar, e a perda sai da contagem.
- **O CUSTO (o pior trabalho mata):** o tick semanal rola 1d6 pelos forçados (`estado.json › forcados`; está no tick, ninguém lembra à mão):
  - 1: morrem 1d3;
  - 2: alguns tentam fugir. Um segundo d6 decide: 1-2, 1d3 escapam (à solta; o Mestre diz de que grupo e para onde); 3-6, a guarda pega, e a pena vai ao rei;
  - 3-6: nada.
  - Em média, uns 20 a 25 por ano saem da conta. Com **menos de 44**, o desconto da G6 acaba (o tick e as pendências da G39 avisam).
- **A contagem:** `estado.json › forcados.n` (131 no 503). Quem morre, foge, é resgatado ou cumpre a pena sai dela.

### G42 — A HISTÓRIA QUE MORDE (Dia 508, pedido do jogador: "uma história mais emocionante, com reviravolta e dificuldades realmente cruéis"; o jogador foi avisado)
O dado já é duro. A G42 faz o mundo USAR o que tem contra a casa, e faz a vitória cobrar. Tudo sai do dado declarado antes, nunca da mão do Mestre.
- **(1) A REVIRAVOLTA DO BLOCO.** Uma vez por turno, no fim do bloco, o Mestre declara e rola 1d6 sobre o que existe (o fio mais quente, o segredo guardado, a informação que vazou). A tabela de cada vez diz quem e o quê.
  - 1-2 **O PREÇO DA VITÓRIA:** o maior sucesso do bloco cobra um custo escondido (quem viu, quem perdeu, o que se quebrou).
  - 3-4 **O INIMIGO USA O QUE SABE:** uma informação que vazou (um olheiro, um preso solto, uma carta tomada) vira ação contra a casa.
  - 5 **ALGUÉM DE PERTO PAGA:** um dos laços da casa, sorteado entre os que estão longe do rei. O que paga sai no d6: ferido grave · preso ou tomado · morto · trai.
  - 6 **O MUNDO SEGUE:** sem reviravolta além do tick.
- **(2) O SEGREDO MORDE NA HORA PIOR.** O oculto do envelope que toca a casa é revelado quando dói mais (na volta de uma vitória, numa festa, no meio de uma luta). A data já está na agenda; muda só a cena em que chega.
- **(3) O INIMIGO PENSA.** Facção, vilão ou Lendário hostil que sabe algo age com isso: o Mestre põe na agenda o dia, pelo d6.
- **(4) SEM ALÍVIO.** Nada se rola de novo, e nada se salva no grito. A Lei das Caçadas é do rei: protege as decisões dele, não o mundo.
- **O equilíbrio:** a reviravolta nasce do que a casa fez e do que o mundo sabe. O sucesso grande continua grande; só deixa de ser grátis.

### G43 — A ORDEM DO GRÃO (Dia 515, palavra do rei: "não deixem as cidades passarem fome; comprem grão com ouro se necessário"; o jogador foi avisado)
- **O que é:** ordem de pé para a Intendente e os governadores. O SOCORRO DE COMIDA do reino.py (400 por semana, cidade com Comida abaixo de 2) segue como antes: impede a fome, mas não sobe o pilar.
- **A COMPRA DE GRÃO:** quando a ordem chega à cidade, quem governa compra grão a ouro por **duas semanas, 1.000 de uma vez** (ficha.py cofre), e a cidade ganha **Comida +1 na rolagem** por esse tempo (`reino.py mod CIDADE Comida 1 "a ordem do grão, até o N"`, que vence sozinho).
- Vale para toda cidade do reino que começar a semana com **Comida 1 ou menos**. Com Comida 2 ou mais, a compra para.
- **O custo:** o mercado da semana pesa. Com o índice do grão acima de 150 naquela cidade, as duas semanas custam 1.500.
- **A ordem viaja.** Ela só vale onde chegou: por carta, por enviado, ou pela boca do rei.

### G44 — O AVISO DO SERVO (Dia 517, pedido do jogador: "quando eu tiver oportunidade de tornar servo um cara de level alto, avise; quero algo com uma dificuldade boa e história épica"; o jogador foi avisado)
- **O corte do jogador:** servo vale a pena de **nível 150 para cima** (a palavra do 472: "só se ele for maior que 150"). Abaixo disso, o Mestre só põe uma linha curta.
- **Quando avisar** (na linha 🛠️ e numa linha ⚠️ SERVO no topo do turno, com o custo):
  - antes da luta com alguém de 150+ (na conferência da G9): o servo do TOQUE pede que o **Toque do Ceifador dê o golpe que derruba**;
  - quando alguém de 150+ cai e o corpo está ali: a **Receita do Servo Armado** (o núcleo, a palavra, o nome; antes da aurora, se for servo do Toque) e o **Prender a Alma** (até 1 hora; a Arma Viva);
  - quando um preso de 150+ vai morrer pela mão da casa (julgamento ou execução).
- **O que o aviso diz:** o nível que o servo teria (metade; 3/4 se aceitar; inteiro com núcleo Mítico), o teto de servos (1 a cada 50 níveis do rei: hoje **1**) e o preço por aurora (G23 d).
- **A lista dos grandes:** o Mestre mantém na 🧵 os inimigos conhecidos de 150+ que a casa pode encontrar. Hoje: **Meor** (275, o Círculo; vem na lua nova).
- **A história épica:** a G42 segue. O inimigo grande vira servo só se o dado deixar; a luta com ele é a mais dura do bloco.

### G45 — A HISTÓRIA COMO LIVRO (Dia 520, pedido do jogador: "quero que sua história tenha mais vida, como se eu estivesse lendo uma história num livro com vários personagens"; o jogador foi avisado)
- A CENA vira **capítulo**, com vários pontos de vista, um elenco que volta e interlúdios sem o rei. As regras de como escrever estão no fim do `ESTILO_NARRATIVO.md` ("A história como livro").
- **O que não muda:** o dado decide; nada oculto vaza, nem como cena de longe; o que Ferir sente é do jogador.
- **Antes de escrever:** `tracos.py cena` para cada voz que fala, e o desejo e o medo de quem ganha ponto de vista.

### G46 — A LEITURA ENXUTA (Dia 521, pedido do jogador: "continuar o save otimizando tokens, sem perder nada de qualidade"; o jogador foi avisado)
- Muda só o que o Mestre LÊ e o que ele escreve duas vezes. A cena, o formato do turno, o dado, os livros que se atualizam e as regras G1 a G45 ficam iguais.
- **Toda sessão, inteiros:** o `CLAUDE.md`, o `MESTRE.md`, este protocolo, o `RETOMAR_DIA407.md` (agora só o turno vivo, uns 7 KB), o `BRIEFING.md` (do `contexto.py`), o bloco do topo dos Pendentes do `estado_vivo.md` e o `tick.py status`. Antes de narrar, o `ESTILO_NARRATIVO.md`.
- **Só quando a cena pede, e só a parte certa (grep pelo nome ou pelo capítulo):** o Livro Nove e o `compendio/` (o protocolo já resume G25 a G34), o `canone.md` e o diário, os envelopes velhos (`confere.py TERMO`) e o `RETOMAR_arquivo.md`. Quem fala na cena: `tracos.py cena` e `npc.py cena`, como sempre.
- **O RETOMAR fica enxuto:** a cada turno, o "Onde paramos" de antes e o RESPONDIDO anterior descem para o fim do `RETOMAR_arquivo.md`, palavra por palavra (nada se apaga). No RETOMAR ficam: o estado de agora, o RESPONDIDO do último turno, as PERGUNTAS ABERTAS, as regras em vigor, os ocultos vivos e as notas técnicas.
- **Saída de script:** a longa vai para arquivo, como sempre, e é lida INTEIRA quando decide algo (o dia do tick, a luta, a obra, o conselho). O Mestre não a imprime de novo à mesa nem a recopia nos livros: anota o resultado e o ID do dado.
- **O que não muda:** a G9 (conferir peça por peça antes da luta), a G10, a G24, a G42 e a G45. Nenhum resumo substitui um dado, e nada que decide a cena fica sem ler.

### OS SCRIPTS NOVOS (usar sempre; nada disto se faz à mão)
- **A FICHA DO BICHO:** `gerador.py monstro ... > obras/x.txt` (a saída INTEIRA) → `python3 bicho.py obras/x.txt sims/x_base.json [nome=] [covil="..."] [volta] [surpresa]`. Ele põe sozinho: números, ações, traços, poder, veneno, fraqueza, o covil pelo degrau e a SEGUNDA FASE (d6, uma vez, oculto no envelope). O que ele listar em "NÃO RODA" o Mestre declara antes (G33).
- **O `luta.py` agora roda:** regeneração (a fraqueza corta) · o olhar e a teia que prendem · as fases dos chefes · pele que devolve · enxame · agarra · sangue que queima · casca que racha · duas vidas · come magia · faro de ferida · dono de território · cria no ventre · devora metal · os efeitos das Artes (derruba, quebra-guarda, sangra, ignora RD) · o veneno do golpe de um aliado · a palavra do servo que se rompe · o Segundo Coração · a RD contra uma Essência (Pele do Mundo) · a Voz de Mando.
- **ARTES DE ARMA (G30):** `python3 artes.py aplica` (todas as fichas de combate; o rei escolhe as dele) · `artes.py lista ARMA NIVEL` para um inimigo ou NPC sem ficha · `artes.py grandes` (os grandes de combate do mundo; oculto).
- **DESPERTAR (G26):** `python3 despertar.py rola` (uma vez por marco; os de fora ficam ocultos no envelope) · `despertar.py ver [tudo]`.
- **ÉDITOS (G27):** `python3 edito.py ver | decreta "NOME" [cidade=] [porcima] | revoga "NOME"` (o voto do conselho continua no `conselho.py`).
- **CRIAS (G25):** `python3 cria.py ver | nova ... | laco ... | morre ...`; o tick semanal cobra a carne e diz quem ficou adulta.
- **CANÇÕES (G28):** `python3 cancao.py compoe "O FEITO" [cantor=] [mestre] [contratado]` (d20 + o prestígio do reino).
- **SERVOS (G23):** `servos.json`; o tick diário ROLA e LANÇA a palavra de cada servo de pé (d6 × 2 de PV do rei) e lembra o preço e a lua nova.
- **O LIVRO ACOMPANHA O JOGO:** `python3 livro_sync.py` quando entrar bicho, material ou lugar novo (capítulos 6, 7 e o atlas do Livro Nove; refaz o HTML).
- **NPCs:** `python3 classe_mapa.py` (classe do Livro para quem não tem) e depois `python3 classe.py migra`.
