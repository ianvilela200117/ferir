# OBRA EM CURSO: a etapa do Dia 310 (ler ANTES de qualquer comando do jogo)

Este arquivo existe só enquanto a obra não acaba. Quando ela acabar, ele é apagado e a linha do `CLAUDE.md` que aponta para ele sai.

## O estado
- **O motor novo já está neste ramo, mas AINDA NÃO ENTROU NO SAVE e tem defeitos conhecidos.** Não rodar comando do jogo contra `motor10/mundo/` (nem `turno.py abre`, nem `cria.py`, nem `etapa310.py entrada`) antes de terminar a lista abaixo. Ensaios só numa cópia: `cp -r motor10/mundo /tmp/copia` e `MOTOR10_MUNDO=/tmp/copia python3 ...`.
- O save está no Dia 310, com o personagem morto (Fenrir) e o turno 88 aberto. No caderno (`mundo/turno.json`) estão abertas as perguntas 1 a 4 (a criação antiga) e 5 a 9 (o motor).
- **O que o jogador respondeu (turno 88):** 5a, "mas a habilidade deve ser de acordo com a build montada no nascimento"; 6a (a forja de quatro partes, em que tudo o que ele evolui conta); 7c (a matéria Rara à venda E o coletor contratado); 8a (os povos com vantagem e desvantagem muito grandes); 9a (o personagem novo espera o motor novo); "o save é muito medieval e pouco mágico" (poção de cura, muitos magos, muitas classes); e depois: "cada classe deve ter habilidades únicas" e "quando terminar, você abre as perguntas do personagem de novo".
- **O que está feito neste ramo:** a forja de quatro partes, o peso novo, os povos, a matéria Rara (a feira rara e o contrato), o mundo mágico (a Maré, as poções, 37 variantes de classe, 11 berços), as 24 Artes, as 359 habilidades únicas, as 33 builds do nascimento, as ORDENS DE AGORA na luta, a economia (a loja a 40% e o balcão), a entrada (`etapa310.py`), a oferta enxuta (`cria.py ofertas curto`), e os quatro livros (REGRAS, MUDANCAS, LEIA, GUIA) com os treze rascunhos de `projeto/etapa_310/regra_*.md` juntos (por conferir).
- **A revisão:** cinco revisores e três conferentes acharam 51 defeitos (35 confirmados, 16 pequenos sem conferência, nenhum derrubado). A lista inteira, com a prova de cada um: `projeto/etapa_310/revisao_achados.json`.

## O que falta, nesta ordem
1. **Consertar os defeitos da revisão**, em quatro frentes (as decisões do Mestre de cada frente estão no fim deste arquivo). Cada defeito alto ganha uma prova nova que falha no código de antes.
2. **Rodar os bancos tocados** com N=300 (de dentro de `motor10/`): provas_build, provas_unicas, provas_unicas_luta (LU), provas_mercado, provas_oficio, provas_manha, provas_povos, provas_peso, provas_mare, provas_masmorra, provas_dragoes, provas_regiao, provas_caca. Falhas ANTIGAS, que já existiam antes da etapa e não são dela: provas M10, provas_habilidades HB1, provas_dons DN1, provas_ano AN5 e AN7 (acaso).
3. **Refazer a entrada numa cópia do save** e conferir a saída: cerca de 54 eventos; a feira rara em Vale do Corvo, Várzea da Névoa e Ribeira da Névoa; quatro coletores Treinados; a Maré com cerca de 38 pessoas novas, 160 que acordam com um truque, 80 que largam a classe que meio mundo tinha, 58 peças novas; a prata do mundo igual. Se o conserto da "gente que o personagem conhecia" derrubar esses números (o boato não conta como conhecer), está errado.
4. **Acertar os livros com os consertos** (REGRAS, MUDANCAS, GUIA, LEIA) e ler o `GUIA_MUNDO.md` inteiro (teto de 27 KB).
5. **Levar ao save, na mão do Mestre, de dentro de `motor10/`, nesta ordem:**
   - `python3 turno.py livre 5 "a, mas a habilidade devem ser de acordo com a build montada no nascimento"`
   - `python3 turno.py responde "6a.7c.8a.9a"`
   - `python3 etapa310.py entrada` (ler `mundo/saidas/entrada_310.txt` inteiro)
   - `python3 cria.py reabre`
   - `python3 turno.py abre` (ler a MESA inteira)
   - `python3 turno.py nota "..."` (o que o próximo Mestre precisa)
   - `python3 turno.py fecha "..." parado git` (conferir o RETOMAR e o push)
6. **Contar ao jogador** o que mudou, em português simples, e fazer as 🎯 PERGUNTAS do personagem (povo, berço, inclinação, build e, só para o humano, a segunda inclinação; e o nome), pela oferta enxuta (`python3 cria.py ofertas curto`).
7. Apagar este arquivo e a linha do `CLAUDE.md`.

## As decisões do Mestre para os consertos (por frente)

### Frente A: nascimento-e-entrada

O NASCIMENTO, A ENTRADA E O TURNO. Os achados das frentes "entrada" e "nascimento" do achados.json (todos, também os baixos).
Os arquivos: cria.py, turno.py, etapa310.py, gera.py (só o marco), mare.py, contrato.py, tabelas_build.py (os textos), tabelas_regiao.py, e o que mostra o voto ao jogador; provas_build.py e provas_mare.py (as provas novas). NÃO toque em unica_luta.py, agora.py, luta.py, ato.py, oficio.py, manha.py, unica_gente.py, unica_oficio.py, mercado.py nem em dados/unicas/.
AS DECISÕES DO MESTRE (valem sobre o "conserto" sugerido):
1. A PRATA DO BERÇO sai primeiro da bolsa de quem cria o personagem (o chefe do berço: as moedas dele), e o que faltar sai do caixa do lugar (como hoje); nada cria prata. A oferta (a inteira, a curta, a do berço) e a pergunta dizem a prata que ele VAI levar hoje, calculada pela mesma função do nascimento (com a build, que pode mudar a prata); se é menos do que o berço daria, diz: "(a casa está apertada: daria N)".
2. A BUILD QUE MUDA O QUE O BERÇO LEVA: a linha da build diz o que muda (a prata, a carga, os feitiços, as peças), curto.
3. A MESA DA CRIAÇÃO ENXUTA (hoje 34 KB): os povos inteiros; os berços e as builds no formato curto do cria.ofertas_curta (já existe: uma linha por berço e por build); a inclinação numa linha; quando o berço já foi respondido, as três builds DELE inteiras (isso já existe no respondeu). O "cria.py reabre" imprime a oferta curta, não a inteira. A oferta inteira segue no "cria.py ofertas" e no "ofertas berco=LETRA". Meta: a MESA da criação abaixo de 12 KB.
4. O MARCO: o mundo que o gera.py faz já nasce com mundo.oculto['entrada/310'] (como nasce com o da Maré), e o etapa310.py trata esse mundo como "já entrou" (o ver e a entrada sem se contradizer). No save que tem região e NÃO tem o marco: cria.py perguntas, reabre e nasce RECUSAM com uma frase ("a etapa do Dia 310 não entrou neste save: python3 etapa310.py entrada primeiro"), e o turno.py abre avisa no SÓ O MESTRE. As provas que usam mundos de antes (o _velho da provas_mare, a BN7) seguem passando.
5. AS LETRAS: o nascimento confere que a letra do berço respondida aponta a MESMA família que a pergunta aberta mostrou (o texto da opção guardada no caderno); se o mundo mudou (outro dia, a entrada no meio), recusa e manda reabrir as perguntas. O mesmo para a build (a letra é da build do berço escolhido).
6. O NASCIMENTO NÃO COMPLETA CALADO: sem povo, berço, inclinação ou build ditos, recusa dizendo o que falta; o humano sem a 5 recusa ("responda a 5, ou 5r: nenhuma"); quem não é humano e respondeu a 5: ignora a resposta e diz numa linha que ignorou; o humano que repete o caminho da 3 na 5: recusa dizendo a saída. O que se diz por extenso (povo=...) vale por cima do caderno, de fato.
7. CÓDIGOS NUM TURNO, NOME NO OUTRO: o turno.py fecha, enquanto não há personagem vivo e a criação está aberta, devolve as perguntas da criação já respondidas à lista das abertas, NA FRENTE, com os números de sempre (1 a 5), e põe no SÓ O MESTRE do RETOMAR o que o jogador já tinha respondido ("o jogador já respondeu: 1a 2c 3e 4b; falta o nome"): no turno seguinte o Mestre repete o responde com os mesmos códigos e nasce.
8. A GENTE QUE O PERSONAGEM CONHECIA: o mare.conhece vale para todos os personagens que o jogador já teve neste mundo (os mortos também: eu, eu_2...), não só para quem tem a cadeira agora. Ache o jeito certo de reconhecê-los no save (leia cria._deixa_cadeira e o que ele deixa no morto) e meça na cópia do save quantas pessoas deixam de trocar de classe.
9. O RETOMAR: os fatos do turno não mostram o que é segredo do Mestre (a gente que desceu à estrada, quem ganhou mão de Treinado, quem acordou com o quê); o que o jogador pediu e aconteceu às claras (a Noite da Maré, a feira rara aberta, as boticas com a cura) aparece. Decida pelo tipo e pelo texto do evento, com o menor conserto, sem esconder fatos de outros turnos que hoje aparecem.
10. O VOTO (e o laço, e a dívida) que o personagem traz do berço: ele SABE o dele. A saída do nascimento e a MESA dizem qual é e o que proíbe, e a ordem que o quebraria avisa antes (ou a mesa diz o que o quebra).
11. Os baixos: o feminino do papel (PAPEL_ELA); o cajado do druida que o berço não alcança (dê ao berço um foco que ele alcança, ou acerte o requisito: o menor conserto); o "contra" do nobre (um contra que seja dele); os textos tortos; a HISTORIA.md (se o turno.py fecha não a escreve, veja quem escreve, historia_publica.py, e diga no relato o que o Mestre deve rodar: não mude o fecha por isso).

Os achados desta frente (o título de cada um; o resto no `revisao_achados.json`):

- [alta] A oferta do berço promete prata que o nascimento não dá: 5 dos 11 berços do save nascem com 0, em lugar onde não há como ganhar
- [alta] Se o `cria.py reabre` roda antes da entrada (ou é esquecido), o jogador escolhe um berço e nasce em outro, sem aviso
- [media] O RETOMAR do turno da entrada põe o segredo do Mestre nos fatos do jogador e corta justamente o que ele pediu
- [baixa] 'A gente que o personagem conhecia segue quem era': a guarda só olha quem tem a cadeira agora, e quem tratou com Ferord trocou de classe
- [media] Motor novo sem a entrada: nada avisa, e o personagem nasce com build, classe e única num mundo sem feira rara, sem coletora e sem Maré
- [baixa] `etapa310.py ver` e `etapa310.py entrada` se contradizem no save que só tem o marco da Maré (todo mundo novo do gera.py nasce assim)
- [baixa] O `turno.py fecha` não escreve a HISTORIA.md (o CLAUDE.md diz que escreve): no save ela ainda é a de Ferord
- [baixa] A MESA da criação foi de uma oferta de 2,7 KB para 33,8 KB, e o Mestre a recebe duas vezes no turno da entrada
- [baixa] O papel da coletora sai no masculino: 'Ferorada, lenhador', 'Inês, mineiro'
- [media] Quem não é humano e responde a pergunta 5: o `responde` aceita, o `nasce` recusa sem dizer a saída, e nem os códigos na mão destravam
- [alta] A oferta promete prata que a casa não tem: em 5 dos 11 berços (15 das 33 builds) nasce-se com 0 de prata
- [alta] cria.py nasce completa calado o que falta: o humano do exemplo nasce sem a segunda inclinação, e a resposta por extenso do povo é ignorada (o caderno diz anão, nasce humano)
- [alta] Códigos num turno e nome no seguinte: as respostas da criação somem ao fechar o turno, e repetir os códigos marca outras perguntas
- [media] Quem não é humano e responde a 5 (ou o humano que repete o caminho) cai numa recusa sem saída dita: só cria.py nasce '5r' destrava
- [media] Dez builds mudam a prata, a carga ou os feitiços do berço, e a oferta não diz
- [media] A cola do Mestre ainda ensina o código velho da criação ('1a.2c.3e.4r'): seguido à risca, dá recusa
- [media] O voto do Martelo do Altar: o jogador nunca fica sabendo qual é nem o que ele proíbe, e empunhar uma lâmina o quebra na hora, sem aviso
- [baixa] O berço do druida entrega um cajado que o próprio berço não alcança: −1 ou −2 na Conjuração desde o nascimento
- [baixa] O contra do nobre ('tem inimigos que nunca viu') não é do nobre: todo berço nasce com os mesmos dois inimigos ocultos
- [baixa] As letras dos berços são sorteadas de novo a cada dia e bloco: a pergunta guardada e o nascimento podem apontar famílias diferentes
- [baixa] Textos tortos na oferta, na pergunta 4 e nas recusas
- [baixa] Depois da entrada e do reabre, as cinco perguntas de desenho que a etapa já cumpriu continuam abertas (6 a 10) e voltam como 1 a 5 no turno seguinte ao nascimento

### Frente B: luta

A LUTA. Os achados da frente "luta" do achados.json (todos, também o baixo).
Os arquivos: unica_luta.py, agora.py, luta.py, ato.py, habilidade.py (só se preciso), dados/unicas/comuns.json (e outra linha dos dados das únicas SÓ para número ou texto de luta), provas_unicas_luta.py, e um banco novo se precisar (por exemplo provas_luta_cli.py, para o que só aparece em processos separados). NÃO toque em cria.py, turno.py, oficio.py, manha.py, unica_gente.py, unica_oficio.py, mercado.py, provas_build.py.
O QUE NÃO PODE FALTAR:
1. RETOMAR A LUTA EM OUTRO PROCESSO (o defeito mais grave: cada ordem do Mestre é um processo novo): ligue o módulo da luta de um jeito que não dependa de qual porta foi chamada primeiro. A prova: uma luta tocada de verdade pela linha de comando (subprocess, numa cópia do save com um personagem nascido), com paradas no meio da rodada, várias sementes e builds, até o fim, sem traceback.
2. A LUTA QUE NÃO FECHA QUANDO UMA TÉCNICA SOBE DE GRAU: a luta marca o fim antes da subida. A prova: fechar pela linha de comando uma luta em que a técnica sobe (prepare as marcas na cópia). Veja também o "ato.py luta larga": o que ele devolve ao estado está certo?
3. CADA ÚNICA DAS 20 CLASSES DAS BUILDS FAZ O QUE O TEXTO DIZ: para cada uma apontada (Rebite, Vapor nos Olhos, Couro Cru, Casaco Vazio, Salto da Vara, Pele Emprestada, Emplastro, Duas na Corda, Convite, Quebra-Dedo, e a Raiz Amarga citada de passagem), ou o código cumpre o texto, ou o texto diz o que o código faz. A matéria que o texto cobra é pedida e gasta (ou o texto deixa de cobrar). Depois de mexer em número de luta de uma única: python3 provas_unicas_luta.py guarda 1000 CHAVES (refaz a medida dela), e a LU2 tem de seguir passando (a faixa da raridade).
4. AS ORDENS DE AGORA: o conjurador vê a forma com "sempre"; a linha mostra as penas (acerto, dano, Defesa) que o uso cobra; a única "sem gastar ação" não some calada; "(armada)" só para a que está armada; os textos tortos (vírgula dupla, chave crua).
5. No fim: provas_unicas.py 300 so=LU1,LU2,LU3,LU4,CL-TEXTO,CU4,CU5 e provas_build.py 300 bn3 passando (a BN3 confere que toda ordem listada é aceita); e a sua prova nova.

Os achados desta frente (o título de cada um; o resto no `revisao_achados.json`):

- [alta] Retomar a luta no meio da rodada dá traceback (unica_luta.L vazio): a luta fica presa
- [alta] A luta em que uma técnica sobe de grau não fecha: 'há uma luta aberta' para sempre, e o resultado não volta ao estado
- [alta] Rebite (Malhador): a linha promete −2 no acerto e 'protege 15% a menos até o fim da luta'; o código não cobra o −2 e o corte da proteção vale só naquele golpe
- [alta] Vapor nos Olhos (Destilador) e Couro Cru (Curtidor): a matéria que o texto cobra não é pedida nem gasta (poder de graça toda luta)
- [media] Condições e limites escritos que a luta não confere: Casaco Vazio sem nada no tronco, Salto da Vara de placa nas pernas, Pele Emprestada com o ermo do laço vazio, Emplastro duas vezes na mesma pessoa
- [media] ORDENS DE AGORA do conjurador: `lancar X em ALVO` vale um feitiço só; depois o mago bate de cajado e anda para o corpo a corpo (o `sempre` não aparece)
- [media] A única 'sem gastar ação' escrita antes do golpe some em silêncio, e o quadro diz '(armada)' para a que não está armada
- [media] Duas na Corda (Seteiro): na Recebida as duas flechas vão no mesmo alvo, o que o texto guarda para a Plena; a linha só oferece um alvo
- [media] Pele Emprestada (Silvano): o texto do nascimento e da linha promete o JAVALI e o URSO; a Recebida só veste a corça e o lobo
- [media] O preço mostrado na linha esconde as penas de acerto, dano e Defesa (e o Salto da Vara bate com 70% do dano que texto nenhum diz)
- [media] Convite: o −5 de Defesa some no primeiro golpe aceito (o texto diz até o próximo turno, contra todos); Quebra-Dedo: o −2 no acerto, que o texto dá só ao bicho, cai também em gente
- [baixa] Texto da tabela e do registro: vírgula dupla, chave crua, nome da ordem diferente no registro, dois preços para o mesmo uso

### Frente C: contas

AS CONTAS DA FORJA, DA MANHA E DOS POVOS. Os achados da frente "contas" do achados.json (todos, também os baixos).
Os arquivos: oficio.py, tabelas_oficio.py, manha.py, tabelas_manha.py, fala.py, povos.py, tabelas_povos.py, provas_oficio.py, provas_manha.py, provas_povos.py; e as regras escritas projeto/etapa_310/regra_forja.md, regra_povos.md, regra_peso.md, regra_uvariantes.md (os números e as frases que os achados apontam). NÃO toque em cria.py, turno.py, unica_luta.py, luta.py, ato.py, unica_gente.py, unica_oficio.py, mercado.py.
AS DECISÕES DO MESTRE:
1. A PEÇA RUBRA: quem viu os dados e larga a obra PERDE o núcleo e a matéria (os dados já caíram: a obra aconteceu). A ajuda e a mesa dizem isso antes. Largar ANTES dos dados segue como a regra diz.
2. A MANHA: o nó da árvore entra no dado, como a mesa mostra (a chance mostrada e a chance rolada são a mesma conta: uma função só). Confira se o mesmo descompasso existe em outro lugar que a etapa tocou (a coleta, a fala, a fuga: a chance que a mesa mostra contra a que o dado usa).
3. O TETO DA LENDÁRIA: a decisão é o dado contar sempre. Nenhuma obra Lendária passa de 90% de chance, seja quem for (o anão com tudo no teto ficaria em 96 a 98%): ponha o teto na conta da categoria Lendária, diga-o na mesa da forja quando ele morde, e acerte a regra_forja.md e a regra_povos.md. As outras categorias seguem como estão.
4. O MEIO-ORC: o texto da oferta e a conta têm de dizer o mesmo. O desenho é: −4 em todo pedido, e a opinião de quem o CONHECE vale 2 a menos; quem não o conhece não tem opinião para descontar. Acerte o código (fala.py) para isso, com prova.
5. Os textos: a mesa da forja não promete "uma acima da matéria" a quem não pode; "os efeitos das suas ferramentas" não leva o que vem da habilidade; o "recém-nascido da forja" da regra é o ferreiro que o cria.py faz nascer (54%), ou diga de quem é o 66%; nenhum "um terço" da loja sobra nas regras escritas (a loja paga 40%, com o balcão: projeto/etapa_310/regra_economia.md manda).
No fim: provas_oficio.py 300, provas_manha.py 300, provas_povos.py 300 e provas_peso.py 300 passando.

Os achados desta frente (o título de cada um; o resto no `revisao_achados.json`):

- [alta] A peça rubra largada devolve o núcleo: o ferreiro vê os quatro dados, larga a obra e rola de novo com o mesmo núcleo
- [alta] Os nós "+N de manha" da árvore contam na chance que a mesa mostra e não entram em dado nenhum
- [media] A mesa da forja diz "sem núcleo, uma acima da matéria" a quem não pode: o ferreiro que nasce (Iniciante) pára na categoria da matéria
- [media] "O recém-nascido da forja tira a Incomum em 66%" não é o ferreiro que o cria.py faz nascer: o de verdade tem 54%
- [baixa] O meio-orc: a oferta diz "−4 em todo pedido" e "2 a menos de quem o conhece"; a mesa cobra −6 de todo ouvinte que não é meio-orc, conheça-o ou não
- [baixa] No degrau mais alto, o anão faz do núcleo Lendário obra quase certa: 96,6% (98,5% com o capricho), fora da meta de 60 a 85%
- [baixa] Depois dos dados, a mesa atribui às ferramentas um prumo que vem da habilidade
- [baixa] Sobrou "um terço" nas regras escritas da etapa: o regra_forja.md manda escrever o preço velho e o regra_uvariantes.md faz a conta da mina com ele

### Frente D: prata

A PRATA (as minas de prata). Os achados da frente "prata" do achados.json (todos, também os baixos).
Os arquivos: unica_gente.py, unica_oficio.py, mercado.py, tabelas_mercado.py, alquimia.py, dados/unicas/cruzadas.json, altas.json e variantes.json (as únicas de preço e de ofício apontadas), provas_unicas.py (a CU9 e a CU11: os robôs novos), provas_mercado.py; e as regras escritas projeto/etapa_310/regra_ugente.md e regra_uoficio.md (as frases e os números que mudarem). NÃO toque em dados/unicas/comuns.json (é de outra frente: se um conserto pedir mudança lá, diga no relato qual), nem em cria.py, turno.py, unica_luta.py, luta.py, ato.py, oficio.py, manha.py.
A RÉGUA (o que o Mestre quer): nenhuma habilidade faz prata do nada. Um oficial ganha cerca de 12 de prata por dia de jornal; uma única de preço rende, no máximo, uns poucos de prata por dia por cima de vender o mesmo à loja (as metas da CU9 e da CU11 dizem as faixas). O que hoje dá 139 por dia (o Gole de Prova), 63 por dia (a Medida do Freguês) e metal Raro de graça (a Volta ao Fogo) tem de cair para dentro da faixa, e a prova tem de ter o robô que TENTA o laço (o que compra a prateleira antes de vender; o que vende todo dia ao morador mais rico; o que derrete e reforja a mesma peça).
1. O GOLE DE PROVA: a prova só vale para dose que ele não comprou naquele lugar naquele dia, e a loja nunca paga por unidade mais do que cobrou dele hoje.
2. A MEDIDA DO FREGUÊS: o freguês veste ou empunha a peça de fato (ela entra em uso nele, no lugar da pior), tem de ter mão naquela arma ou vestir aquele tipo de armadura, e compra uma por estação e por tipo; o limite que o texto promete vale.
3. A VOLTA AO FOGO: devolve do que a obra LEVOU de fato (grave na peça a categoria e a quantidade de matéria; na falta do registro, uma categoria abaixo), nunca a categoria da peça.
4. COMPRAR E VENDER DE VOLTA (anterior à etapa, mas é prata do nada): o que a loja paga na venda nunca chega ao que ela cobra na compra, com a ficha no teto; ponha a prova de ida e volta.
5. A ENCOMENDA (o Vendido Ainda Quente, a Encomenda do Rei): paga pelo valor da peça pedida, recusa a peça que já foi da prateleira, ocupa o balcão.
6. O ASSINADO EM SANGUE: parte do preço do dia (com a fartura) e de uma quantidade que uma casa gasta. O FIADO: a peça sem os 10% que são dos bens.
7. Os baixos: a Gota Forte (acerte a regra para dizer a verdade, ou a conta); a recusa do "entrega" sem peça.
Depois de mexer: python3 provas_unicas.py 300 so=CU9,CU10,CU11,CU12,CU13,CU15 e provas_mercado.py 300 passando, com os robôs novos dentro.

Os achados desta frente (o título de cada um; o resto no `revisao_achados.json`):

- [alta] Gole de Prova (Firmada e Plena): comprar a prateleira de poção e revender no mesmo balcão dá lucro todo dia: 139,5 de prata por dia em 30 dias, sem sair da capital
- [alta] A Medida do Freguês vende a quem não vai usar e ao mesmo morador todo dia, fora do balcão: o ferreiro Mestre tira de 31 a 108 de prata por dia (média 63) na capital
- [alta] A Volta ao Fogo devolve metal da categoria da PEÇA e conta a receita cheia: 2 de metal Comum viram 2 de metal Incomum, com a tenaz que poupa ferro forja-se de graça, e o Mestre tira 12 de metal Raro num mês sem ermo nem feira
- [media] Comprar e vender de volta no mesmo balcão dá lucro ao mercador de fim de jogo (+456 de prata em três idas e voltas, na mesma hora). É anterior a esta obra
- [media] A encomenda do Vendido Ainda Quente paga pelo valor da espada seja qual for a peça, aceita a mesma peça recomprada da prateleira e não ocupa o balcão: uma adaga de 60 rende 137 na mesma hora
- [media] Assinado em Sangue vende BEM pela base, sem o preço do dia e sem fartura: '18% a mais' paga 54% a mais que a loja, e um morador gasta a bolsa inteira em 1.500 de comida
- [media] O Fiado cobra 10% a mais na PEÇA antes do juro: a adaga de 10 de prata sai por 14 ('11 mais 20%')
- [baixa] A Gota Forte dá lucro em prata com mão de Mestre em comércio (270 → 290), contra o 'nunca' da regra
- [baixa] `oficio.py entrega` sem dizer a peça recusa com o item 'None'
