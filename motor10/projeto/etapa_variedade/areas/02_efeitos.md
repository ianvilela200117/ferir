# Área 2: EFEITOS DAS PEÇAS, MARCAS, ESTADOS, REAÇÕES E COMBINAÇÕES (desenho final)
Arquivos: `tabelas_efeitos_var.py` (todos os dicts daqui), `reacoes.py` (a conta, os ganchos e os comandos), `provas_reacoes.py`. Índice de categoria: Comum 0, Incomum 1, Rara 2, Épica 3, Única 4, Lendária 5, Mítica 6, Primordial 7. Segredos: `02_SO_O_MESTRE.md`.
Ao todo: 24 efeitos novos, 6 lembranças, 10 nomes, 8 decretos, 6 presenças, 12 estados (mais 3 que já existem), 18 reações, 16 combinações.

## 1. O que muda na mão do jogador
1. A peça dá **verbos**: guardar um golpe, puxar alguém pela corrente, riscar um feitiço da luta, abrir uma conta, levantar a própria sombra. Nenhum efeito novo é "+N".
2. O chão, a água e o fogo valem tanto quanto a arma: molhar primeiro e bater depois é jogada. Todo estado ajuda um pouco quem o sofre, e reação não escolhe lado.
3. Duas peças podem conversar e formar um terceiro efeito, que toma o lugar dos dois. Quem forja pensa na outra peça.
4. A matéria e o núcleo puxam o sorteio dos efeitos, sem garantir. A Rara lembra, a Única tem nome, a Lendária dita uma lei para os dois lados, a Mítica muda uma guerra e cobra da cidade.
5. O inimigo tem tudo isto, e ler a peça dele antes de bater vale a vida. Nada vem explicado: a primeira vez é um susto, a segunda é uma arma.

**As cinco perguntas.** (1) *Diferente:* a ordem dos golpes, quem fica perto de quem, quando soltar, o que deixar quebrar. (2) *Ruim:* todo efeito tem defeito e resposta; todo estado tem troco; toda reação gasta o que a armou e pega aliado; toda combinação desliga os pais. (3) *Quem quer:* a coluna `quer`; os dez nomes são contados; o ferreiro vende a página da combinação, e o rival a esconde. (4) *Combina e briga:* essências da matéria (1), núcleo (3), feitiço (7), cenário (11). (5) *História:* o segredo dado em penhor, o escudo que morreu no lugar dele, "o raio matou o que estava ao lado, não o que o chamou".

## 2. Os 24 efeitos
### 2.1 As palavras da tabela
- **G**: o dano do último golpe do dono que feriu nesta luta (`f['fxv']['g']`); antes do primeiro, 8% do PV máximo do alvo. É a medida de todo dano que não é golpe: nada fica fixo nem envelhece com o nível.
- **Peça contra Firmeza**: 2d20 + 2 + 4 × categoria contra a Firmeza do alvo (a conta das maldições). O dado só rola quando o efeito é usado, sempre por `luta.D`.
- **Soltura** (golpe guardado, dose, trovão): dano por `unica_luta._fere`, com texto próprio. Nenhuma tira mais que 3/4 do PV máximo do alvo; de chefe e bicho grande (`luta._chefe`), 1/3. A cobrança da Conta Aberta usa a mesma porta, sem esse teto.
- **Chamar**: a ordem é uma só, `NOME: chamar EFEITO [em ALVO]`. (`usar` já é dos encantos e nunca chega ao ponto `luta.ordem`.) Gasta ação só se a tabela diz. O estado de cada um mora em `f['fxv']`, sempre por `.get`.
- "Colado" é até 1 casa. "Toca fogo (raio, som)" quer dizer que chama `reacoes.toca`: pode reagir (seção 5).

### 2.2 A tabela (colar em `tabelas_efeitos_var.NOVOS`)
Campos: `nome, ess, forca, pecas, usos, acao (ações que gasta), faz (a regra), defeito, resposta, robo (o inimigo), quer (quem mais quer), cena (onde se mede), n (os números que a prova pode mexer)`. Os usos de `dia` voltam por `efeitos_gastos`; os de semana e mês se anotam em `peca/IID.usou` {efeito: dia}.
```python
NOVOS = {
# ---- arma
'le_na_ferida': dict(nome='Lê na Ferida', ess='luz', forca='normal', pecas=('arma',), usos=None, acao=0, faz='cada golpe que fere mostra UMA coisa que o alvo escondia (técnica, elixir, efeito de peça, feitiço; na ordem do que ele usaria primeiro). A coisa mostrada custa a ele 1 ação a mais da primeira vez que a usar', defeito='a lâmina clareia: o dono não se esconde nem faz emboscada com ela na mão', resposta='gastar o trunfo antes de ser ferido; quem não esconde nada não perde nada', robo='o capitão com ela fala alto o que viu, e os dele passam a contar com isso', quer='juízes, caçadores de prêmio, quem investiga', cena='contra quem traz técnica e elixir', n=dict(acao_mais=1)),
'arpeu': dict(nome='Arpéu', ess='espinho', forca='normal', pecas=('arma',), usos=None, acao=0, faz='o golpe que fere põe `ancorado` 3 turnos no alvo (um por vez), preso ao dono a 2 casas (12 no arco e na besta). Enquanto dura, no turno dele o dono puxa o ancorado 1 casa, de graça, e voador puxado desce', defeito='a corrente tem duas pontas: o dono também não recua nem salta; o que é maior que ele é que o puxa', resposta='`soltar`: 1 ação do preso, que leva um filete de 1/3 de G por 2 rodadas; derrubar o dono', robo='bandido de estrada ancora quem leva a carga; o caçador, o que voa', quer='caçadores de serpe, baleeiros, cobradores', cena='contra atirador que recua', n=dict(casas=2, filete=1/3)),
'golpe_guardado': dict(nome='Golpe Guardado', ess='tempo', forca='forte', pecas=('arma',), usos='luta', acao=0, faz='chamado a primeira vez, o golpe que acerta não fere: fica na lâmina, até 3. Chamado de novo, o próximo que acerta leva junto todos os guardados, valendo o dobro em quem os teria levado, e o valor simples em qualquer outro. Um ciclo por luta', defeito='a lâmina carregada brilha e pesa: todos veem quantos há; se o dono cai ou larga a arma, metade cai nele', resposta='desarmar, derrubar, ou obrigá-lo a soltar no lacaio', robo='o chefe guarda no guarda do jogador e solta nele; a mesa mostra "a lâmina dele leva 2 golpes"', quer='duelistas de aposta, assassinos de um golpe só', cena='duelo', n=dict(ate=3, vezes=2.0)),
'dose_que_espera': dict(nome='Dose que Espera', ess='veneno', forca='forte', pecas=('arma',), usos='luta', acao=0, faz='cada golpe que fere deixa uma dose dormindo no alvo (até 3; cada uma 0,8 de G). Não dói. Chamada pelo dono no turno dele, acordam todas. Fora da luta duram 3 noites, e a palavra as acorda no mesmo lugar, a qualquer distância', defeito='se o dono cai, morrem com ele; e fogo no alvo as estoura antes da hora (reação `estoura`), cegando quem está colado', resposta='antídoto e sal tiram todas; quem não tem vida não as leva', robo='o envenenador fere, recua e negocia: rendição ou a palavra', quer='chantagistas, casas em guerra; é crime de forca onde há lei', cena='duelo', n=dict(ate=3, dose=0.8, noites=3)),
'come_o_nome': dict(nome='Come o Nome', ess='fome', forca='forte', pecas=('arma', 'amuleto'), usos='luta', acao=0, faz='derrubado pelo dono alguém com nome ou um chefe, a peça come UMA coisa que ele sabia lutar (a de menor porte que o dono não tem) e a empresta, 1 uso por luta, até comer outro nome', defeito='a cada 28 dias sem nome novo ela come uma página do caderno do dono, a mais velha: aquilo volta a ser "?"', resposta='deixá-la com fome; tirá-la dele: o que ela comeu não obedece à mão seguinte', robo='o rival com ela aparece usando a técnica de alguém que o jogador conheceu', quer='campeões de arena; parentes do comido, para calar a peça', cena='duelo, com uma Arte pequena comida', n=dict(usos=1, dias=28)),
# ---- armadura
'passa_por_baixo': dict(nome='Passa por Baixo', ess='vento', forca='normal', pecas=('armadura',), material=('couro', 'malha'), usos=None, acao=0, faz='uma vez por rodada, quem erra o dono de perto o deixa andar 1 casa sem golpe livre, até para o outro lado dele; tendo passado, o próximo golpe do dono nesse inimigo conta como de flanco', defeito='quem passa larga o que guardava: o aliado de trás fica descoberto', resposta='lama, água, corredor cheio e `preso` o seguram; quem não erra não o deixa passar', robo='o batedor atravessa a linha e vai ao mago', quer='mensageiros, ladrões, dançarinos de feira', cena='duelo', n=dict(casas=1)),
'prende_o_aco': dict(nome='Prende o Aço', ess='gelo', forca='normal', pecas=('armadura',), usos='luta', acao=0, faz='duas vezes por luta, a arma de perto que feriu o dono fica presa na peça: o inimigo gasta 1 ação para arrancá-la, ou a larga e luta com o que tiver', defeito='enquanto está presa, o dono não sai do lugar: estão os dois amarrados', resposta='dente e garra não prendem; o fogo solta na hora; ter outra arma no cinto', robo='o guarda veterano espera o golpe grande para prendê-lo', quer='carcereiros, guardas de porta', cena='duelo', n=dict(usos=2)),
'nada_gruda': dict(nome='Nada Gruda', ess='sal', forca='forte', pecas=('armadura',), usos=None, acao=0, faz='no fim de cada rodada, depois de morderem uma vez, caem do dono todo estado e todo filete: preso, exposto, gelado, sangue, fogo, veneno', defeito='o que é bom também cai: bênção, casca, elixir de luta e postura de feitiço duram uma rodada nele', resposta='bater muito na mesma rodada em que se põe o estado; golpe limpo', robo='o morto antigo com ela ignora o mago: a mesa mostra que nada pega', quer='quem caça bruxa e serpe; clérigos a detestam', cena='contra quem põe estados', n=dict(rodadas=0)),
'tocha_viva': dict(nome='Tocha Viva', ess='fogo', forca='forte', pecas=('armadura', 'escudo'), usos=None, acao=1, faz='o dono se acende. A casa dele e cada casa que ele deixa queimam até o fim da rodada seguinte: quem entra nela ou acaba a rodada ali, amigo também, leva um filete de fogo (5% do PV máximo, 2 rodadas) e é TOCADO por fogo. Ninguém o agarra; teia e raiz nele se queimam', defeito='ele perde 2,5% por rodada; apagar custa 1 ação; não se esconde; queima o que carrega de papel e erva', resposta='água, chuva e distância; empurrá-lo para junto dos dele', robo='o fanático se acende e corre pelo meio do grupo; quem foge fecha o corredor atrás de si', quer='ordens de fogo; aldeias a temem', cena='corredor, um contra três, e duelo', n=dict(filete=0.05, rodadas=2, dono=0.025)),
# ---- escudo
'compasso': dict(nome='Compasso', ess='som', forca='normal', pecas=('escudo',), usos='luta', acao=1, faz='duas vezes por luta, o dono marca o compasso no escudo: os seus a até 3 casas que ainda não agiram nesta rodada agem já, antes de qualquer inimigo; com `em NOME`, esse vai primeiro', defeito='na rodada seguinte, os que ele apressou agem por último; e ouve-se longe: no ermo e na masmorra soma um encontro na conta do bloco', resposta='agir antes do dono; quem está `calado` ou longe não acompanha; derrubá-lo', robo='o capitão adianta os arqueiros contra um alvo só; a mesa mostra "ele ergue o escudo para bater"', quer='guardas de caravana, remadores, sineiros da Charneca', cena='3 contra 3, dono rápido', n=dict(usos=2, casas=3)),
'guarda_trovao': dict(nome='Guarda-Trovão', ess='raio', forca='normal', pecas=('escudo',), usos=None, acao=1, faz='cada golpe aparado carrega o escudo (até 3). Chamado em alguém colado: 0,8 de G por carga, e TOCA raio; se a reação não faz o salto, metade salta para um vizinho dele que vista metal', defeito='carregado, chama raio: o feitiço de raio não erra o dono; encharcado, a carga cai nele', resposta='não bater no escudo: agarrar, atirar, dar a volta; jogar água', robo='espera ter 2 cargas; a mesa mostra "o escudo dele estala"', quer='torres de vigia, mineiros que abrem rocha', cena='duelo de escudo', n=dict(ate=3, dano=0.8, salto=0.5)),
'cai_por_voce': dict(nome='Cai por Você', ess='podridão', forca='forte', pecas=('escudo',), usos='luta', acao=0, faz='o golpe que derrubaria o dono, ou que lhe tiraria 1/3 do PV, dá no escudo e não fere. Duas vezes por luta, TRÊS na vida da peça. `chamar cai por você: só o mortal | qualquer grande | nunca` (não gasta ação)', defeito='cada vez tira da peça 1/3 da durabilidade máxima; na terceira o efeito morre, e só reforçar a peça com matéria nova o acorda', resposta='muitos golpes pequenos; feitiço que não é golpe; gastar o escudo antes', robo='o chefe perde o escudo aos pedaços, à vista; sem ele, muda o jeito de lutar', quer='pais que mandam filho à guerra; reis velhos', cena='duelo', n=dict(luta=2, vida=3, parte=1/3)),
'conta_aberta': dict(nome='Conta Aberta', ess='sangue', forca='apelão', pecas=('escudo',), usos='luta', acao=0, faz='uma vez por luta o dono abre a conta: por 2 rodadas, golpe e feitiço não o ferem, só se escrevem no escudo, cada um com o nome de quem deu. No fim da segunda, a conta cai inteira nele. O que foi escrito por quem já caiu, fugiu ou se rendeu está pago. Cada golpe dele que fere risca 1/4 do que aquele inimigo escreveu', defeito='a conta não olha armadura, e o salvamento de 1 PV não a segura', resposta='parar de bater e recuar duas rodadas; escrever e sair vivo do alcance dele; fogo e sangue seguem valendo', robo='o senhor da guerra a abre abaixo de metade do PV e parte para cima do que mais o feriu', quer='banqueiro a penhora como tesouro; mercenários', cena='duelo e um contra três', n=dict(rodadas=2, risca=0.25)),
# ---- amuleto
'punhado_de_casa': dict(nome='Punhado de Casa', ess='terra', forca='fraco', pecas=('amuleto',), usos=None, acao=0, faz='leva terra de um lugar escolhido. Com ele, dormir no chão descansa como cama, e chuva e frio não entram no sono; perdido, sabe para que lado fica a casa', defeito='pede terra nova a cada 28 dias, colhida lá; e quem foge de uma luta a derrama: cala até encher de novo', resposta='roubar a terra, ou não deixar voltar para buscá-la', robo='o caçador e o guarda de estrada com ele não param em estalagem: chegam antes', quer='carreteiros, exilados (há quem pague caro por terra de um lugar que perdeu)', cena='fora', n=dict(dias=28)),
'boca_costurada': dict(nome='Boca Costurada', ess='silêncio', forca='normal', pecas=('amuleto',), usos='semana', acao=0, faz='uma vez a cada 7 dias, na fala: a pessoa conta uma verdade que calava (o segredo dela, área 14), porque sabe que dali não sai. O dono fica com ela escrita, e não a pode repetir', defeito='repetiu (numa fala, notícia ou pedido; ou o Mestre o declara): a peça trinca, sem efeito até consertar, e a pessoa sabe na hora', resposta='quem não tem segredo não tem o que dar; quem odeia o dono recusa', robo='o confessor de uma casa a usa: o que o jogador disser na frente dele vira segredo guardado por outro', quer='confessores, espiões, amantes', cena='fora', n=dict(dias=7)),
'palavra_de_peso': dict(nome='Palavra de Peso', ess='peso', forca='normal', pecas=('amuleto',), usos='mês', acao=0, faz='uma vez a cada 28 dias, a palavra dada com a mão no amuleto vale como penhor: leva-se fiado até o preço do próprio amuleto, ou fecha-se um acordo sem fiador. Nasce uma dívida com dia certo (`peca/IID.fiado` = {credor, valor, ate})', defeito='passou o dia, o amuleto é do credor, onde quer que esteja, e quem quebrou leva o mau nome na praça', resposta='credor que já foi enganado não aceita; roubá-lo não cobra a dívida, cobra do ladrão', robo='o mercador rival compra a matéria que o jogador queria, sem ter prata', quer='banqueiros, noivos, reis sem tesouro', cena='fora', n=dict(dias=28, teto=1.0)),
'risca_feitico': dict(nome='Risca o Feitiço', ess='vazio', forca='normal', pecas=('amuleto', 'foco'), usos='luta', acao=1, faz='uma vez por luta, o dono risca um feitiço que já viu lançar (nesta luta, ou escrito no caderno): ninguém mais o lança até o fim, de lado nenhum; o que estava no ar com esse nome acaba', defeito='risca também para o dono e os dele, até a cura', resposta='saber mais de um feitiço; esconder o melhor até a hora', robo='o mago velho risca a cura do grupo do jogador assim que a vê', quer='caçadores de mago; onde a magia é lei, só mestre o usa', cena='mago contra mago', n=dict(usos=1)),
'sombra_de_pe': dict(nome='Sombra de Pé', ess='sombra', forca='apelão', pecas=('amuleto',), usos='dia', acao=1, faz='uma vez por dia, a sombra do dono se levanta ao lado dele e golpeia uma vez por turno dele, com a arma dele, 3/4 do dano e sem os efeitos da peça. Dura 4 rodadas', defeito='desfeita antes do prazo, ele fica sem sombra até o amanhecer: −3 de Firmeza, e gente que repara nisso se benze', resposta='`apagar sombra em NOME`: 1 ação de quem está a 1 casa (ou um tiro), sem dado; golpe de área que o pega a desfaz; no escuro sem luz ela não vem', robo='o chefe a levanta quando fica sozinho', quer='assassinos, atores; o clero a queima', cena='duelo, com luz', n=dict(dano=0.75, rodadas=4, firmeza=-3)),
# ---- foco (e o que serve em dois)
'troca_de_casa': dict(nome='Troca de Casa', ess='passagem', forca='forte', pecas=('foco', 'escudo'), usos='luta', acao=1, faz='duas vezes por luta, o dono e outra pessoa a até 4 casas trocam de lugar. Aliado aceita; inimigo resiste (peça contra Firmeza). Quem estava preso ou agarrado sai livre; quem agarrava fica com o que chegou', defeito='o dono vai parar no meio deles; e se o inimigo resiste, o uso se perde', resposta='quem está `ancorado` ou `enraizado`, ou é maior, não troca (reação `nao_sai`)', robo='o assassino troca com o guarda e fica colado em quem ele guardava', quer='guarda-costas, ladrões de noiva', cena='3 contra 3, mago atrás', n=dict(usos=2, casas=4)),
'agua_passada': dict(nome='Água Passada', ess='água', forca='forte', pecas=('foco', 'amuleto'), usos='luta', acao=1, faz='uma vez por luta, tira de um corpo (o dono ou um aliado a 3 casas) todo estado ruim e todo filete, e os entrega a um inimigo a 3 casas, com o prazo que restava', defeito='se o inimigo resiste (peça contra Firmeza), tudo vai para o dono, não para quem o tinha', resposta='não encher de males quem está ao lado do foco; Nada Gruda', robo='a bruxa deixa que a envenenem e devolve', quer='curandeiros sem escrúpulo', cena='contra quem põe estados', n=dict(usos=1, casas=3)),
'feitico_que_pensa': dict(nome='Feitiço que Pensa', ess='mente', forca='apelão', pecas=('foco',), usos='luta', acao=0, faz='uma vez por luta, um feitiço de dano de grau 1 ou 2 que o dono lança não acaba: fica numa casa, vivo, e no começo de cada rodada sai de novo, inteiro e sem Mana, no corpo mais perto DELE. Quatro rodadas', defeito='escolhe o mais perto, amigo ou não; só o dono ele não toca', resposta='`apagar feitiço`: um golpe nele (Defesa 12 + 2 × categoria) ou um contra-feitiço o mata; afastar-se e deixá-lo com os deles', robo='o mago o solta no corredor e fecha a porta', quer='mestres de escola, que os guardam em gaiola', cena='mago contra mago e 3 contra 3', n=dict(rodadas=4, defesa=(12, 2))),
}
# FERRAMENTA: (força, porta, None, o que faz, o que vale), o molde de tabelas_oficio.FERRAMENTA_EFEITOS
FERRAMENTA_NOVOS = {
'mao_dada': ('forte', 3, None, 'ao abrir a obra com outro ferreiro junto e de acordo (com=PID), UM efeito de uma ferramenta de forja dele vale na sua obra, à sua escolha; e, por 28 dias, um da sua vale numa obra dele', 'efeito'),
'enxerto': ('forte', 3, None, 'uma vez a cada 28 dias, 3 blocos: desmancha uma peça de luta e passa UM efeito dela, sorteado entre os que cabem, para outra do mesmo tipo que ainda tenha lugar. Cada peça recebe um enxerto na vida', 'efeito'),}
COLETA_NOVOS = {'mao_errada': ('forte', 3, None, 'um em cada seis blocos que passam traz, no lugar do que se buscava, UMA unidade de matéria de nome da região, que chega como "?" (no máximo uma a cada 7 dias)', 'achado')}
FERRAMENTA_LADO = {
'mao_dada': dict(ess='elo', defeito='a peça sai com os dois sinetes, e o outro aprende o que viu entrar no fogo: a página da matéria e da liga', resposta='ferreiro sozinho, ou brigado com todos, não a usa; quem deu a mão pode contar o segredo', quer='guildas, rivais que têm a ferramenta certa', mundo='o rival traz um mestre de fora para uma obra só, e a praça vê quem entrou na oficina dele'),
'enxerto': dict(ess='vida', defeito='a que recebe herda o que a outra era: maldição, lembrança, dono antigo que a reconhece. Não serve de doadora: peça com núcleo, Única ou acima', resposta='essências opostas (a da matéria de uma e do efeito da outra): não pega, e as duas se perdem', quer='ladrão de cova, casa com arma velha e nome novo', mundo='ferreiro do mundo com ela compra peça quebrada de defunto; covas começam a amanhecer abertas'),
'mao_errada': dict(ess='sorte', defeito='o bloco não traz o que se foi buscar: na encomenda com pressa, atrapalha', resposta='Golpe Certo e veio de nome já aberto a calam', quer='herboristas, colecionadores, quem procura o que não sabe o nome', mundo='um coletor do mercado aparece com um punhado de coisa que ele não sabe o que é')}
```
Contagem: arma 5, armadura 4, escudo 6, amuleto 7, foco 4 (cinco valem em duas peças: 21) e ferramenta 3. **24, um por essência.** Força: 1 fraco, 9 normais, 11 fortes, 3 apelões (escudo, amuleto e foco, que não tinham nenhum só deles).
**Conferido contra as outras áreas:** o Arpéu amarra e puxa (o aço-anzol da área 1 faz o dono ir junto; na mesma arma, vale o Arpéu). O Guarda-Trovão carrega por aparar (o ferro de mastro, por levar raio). Escudo que chama os golpes para si é do latão de pregoeiro, e peça que sente a irmã de longe é do ferro gêmeo: não há efeito igual.

### 2.3 Regras de casa
1. Um apelão de regra por peça e um acordado por pessoa (já é assim: `TE.apelao_de_regra`); o novo ocupa dois lugares na sintonia.
2. Os `NOVOS` entram no FIM de `TE.EFEITOS`, com `tipo='regra'` e `var=True`. **Mundo sem o marco não os vê:** `efeitos_que_cabem(it, emprestado, var=False)` os deixa de fora, e quem tem `E` chama com `var=G.vale(E)`; `pecas._cabe` e os embaralhos de `receita_do_jeito` também os descontam. Assim o sorteio de antes e a B0 ficam iguais.
3. `itens.EFEITOS` se monta no import: os de ferramenta e coleta têm de estar em `O.FERRAMENTA_EFEITOS` e `O.COLETA_EFEITOS` antes (uma linha no fim de `tabelas_oficio.py`, `# (variedade)`), com o mesmo desconto de `var`. `TE.cabe` lê o campo `material` (o Passa por Baixo não vai na placa).
4. `_fere` passa pelo ponto `luta.feitico`: a Conta Aberta não escreve a própria cobrança (conferir pelo texto da soltura), senão a dívida nunca cai.
5. O que dura além da luta mora em `mundo.oculto['peca/IID']`: `usou, caiu` (0 a 3), `comeu` {hab, de, dia}, `segredo` {de, dia}, `terra` {lugar, dia}, `fiado`, `doses` {pid: [dia, valor]}, `enxerto` {de, dia}.
6. Custo sem quem o cobre não existe: o do Come o Nome, o da terra e o do fiado se conferem na `virada` de `reacoes.py`, só nas peças que têm a chave. A mesma `virada` dá nome ou decreto à Única e à Lendária que nasceram fora da bigorna (tesouro, rival).

## 3. A marca de cada categoria
Comum e Incomum não têm marca; a Épica já tem a dela (a porta do efeito forte e do núcleo). **A marca não ocupa vaga de efeito nem lugar no teto.** A Única também lembra; a Lendária feita de um nome antigo guarda os dois. A peça da história que já tem poder de lenda fica com ele no lugar do decreto. Primordial: só achada; a presença dela não se desliga, e ninguém a manda calar.

### 3.1 A Rara lembra (`LEMBRANCAS`; `peca/IID.lembra` = {k, com, dia})
Guarda UMA coisa que viveu, e isso abre uma regra. Feito novo: a peça pergunta "guardo este e esqueço o outro?" (🎯 PERGUNTA do turno; sem resposta, fica a velha). De mão em mão, vai junto. **Resposta:** lavá-la com um feito novo, ou evitar quem a reconhece.
| chave | nasce quando, com a peça em uso | o que abre | o que cobra |
|---|---|---|---|
| `o_bicho` o cheiro | o dono derruba o terceiro da mesma espécie | ao abrir luta com ela: vê-se o que ela traz e teme (`esp/ESPECIE` no caderno) | ela também o reconhece, e vai primeiro nele |
| `a_guarda` o ombro | levou um golpe no lugar de alguém com nome | essa pessoa atende um pedido dele como se fosse amiga um degrau acima, uma vez a cada 28 dias | quem quer mal a ela passa a querer mal a ele |
| `a_queda` o chão | caiu com ela e viveu | uma vez por luta, abaixo de 1/4 do PV, recua até 2 casas sem golpe livre | quem o derrubou a reconhece, e nada dele o assusta mais |
| `a_vergonha` a mancha | matou quem se rendeu, ou fugiu com um dos seus caído | gente de estrada se rende mais cedo (a rendição se testa a partir de 40% do PV) | quem é honesto e a vê fala com ele um degrau abaixo |
| `o_dono_antigo` a saudade | passou de um morto a outro que o conheceu | quem amou o morto a reconhece: conta uma coisa dele, uma vez por pessoa | essa gente pode pedi-la de volta, e negar pesa |
| `a_obra` a mão (só ferramenta) | dela saiu a primeira peça de uma categoria | uma vez a cada 28 dias, uma falha que perderia a matéria só perde metade | o rival paga por ela mais do que vale, ou manda buscar |

### 3.2 A Única tem nome (`SINGULARES`; registro do mundo `oculto['singular/K']` = IID)
**São dez, e por que são dez ninguém sabe dizer.** Ao nascer uma Única, o poder sai por sorteio entre os livres, puxado pela essência. Sem livre, ela nasce **calada**: bonita, com o lugar vazio, à espera de que outra se quebre. Quebrou, foi desmanchada ou teve o nome raspado: o poder fica solto 28 dias e pousa numa calada (sorte fixa). A pessoa dá o nome; dito em voz alta por quem sabe, a praça sabe de quem é.
**Resposta de todas:** raspar o nome (1 bloco numa bigorna, por quem a tem na mão). Cala o poder até outra pessoa a batizar.
| chave | nome | ess | o que faz | o que cobra |
|---|---|---|---|---|
| `volta` | a que Volta | passagem | ao amanhecer está onde o dono a guarda, tenha ido parar onde for (até 3 dias de estrada) | não se vende: volta também de quem pagou |
| `testemunha` | a que Repete | som | repete, na voz de quem falou, a última frase dita antes de ela ferir | repete para qualquer um que a pegue |
| `abre` | a que Abre | luz | uma vez a cada 7 dias, abre uma porta, cela, arca ou algema fechada | nada do dono fica trancado enquanto ela está em casa |
| `poupa` | a que Poupa | elo | escolhida uma pessoa pelo nome, não a fere nunca, em mão nenhuma | a escolha é uma na vida do dono, e essa pessoa não o teme |
| `hospeda` | a que Hospeda | terra | quem dorme no mesmo teto que ela não é achado por quem o procura | o dono não pode negar teto a quem pede |
| `pesa` | a que Pesa | mente | quem a segura não consegue mentir | vale para o dono |
| `aponta` | a que Aponta | sangue | depois de provar o sangue de alguém, vira-se para onde ele está, por 28 dias | aponta também para quem é do sangue do dono, à vista de todos |
| `herda` | a que Herda | tempo | empresta a melhor técnica de ofício ou de luta do último dono morto, 1 uso por dia | o dono sonha com ele: acorda com 1 de cansaço nas noites em que a usou |
| `reparte` | a que Reparte | fome | uma vez a cada 7 dias, dá de comer a um lugar inteiro por um dia | o dono não sente gosto de nada: comida não lhe levanta o ânimo |
| `guarda_luto` | a que Vela | silêncio | na mão de quem enterra, o morto não se levanta nem é chamado, nunca | no dia em que há alegria na casa, não sai da bainha |

### 3.3 A Lendária dita um decreto (`DECRETOS`)
1 ação, uma vez por dia, dura 3 rodadas, **vale para os dois lados**, e a tela mostra o nome e o prazo (`chamar decreto`). Sorteado ao nascer entre os oito, puxado pela essência. Fora da luta, uma vez a cada 28 dias, dita-se numa sala: vale uma cena.
**Resposta:** esperar as 3 rodadas; usar a regra contra quem a ditou; derrubá-lo acaba com ela. Dois decretos no campo: vale o de maior categoria; iguais, os dois caem. **O dono que foge, se rende ou larga a peça enquanto o decreto vale:** ela dorme 28 dias, sem efeito nenhum.
| chave | o decreto | ess | na luta | numa sala |
|---|---|---|---|---|
| `ninguem_foge` | Ninguém Foge | espinho | ninguém foge, salta nem some | ninguém deixa a mesa antes do fim da conversa |
| `so_aco` | Só o Aço | vazio | nenhum feitiço, elixir nem poder de núcleo | runa, tranca e ilusão se apagam |
| `um_por_um` | Um Por Um | elo | cada um diz o seu par; golpe em quem não é o par vale metade | um duelo pedido não se recusa sem perder o nome |
| `ninguem_morre` | Ninguém Morre Aqui | vida | quem chega a zero cai vivo e firme, dos dois lados | doente e ferido passam a noite |
| `meio_dia` | Meio-Dia | luz | nada se esconde: técnica, peça, plano, emboscada, dos dois lados | a mentira dita em voz alta falha, a do dono também |
| `sem_ordem` | Cada Um Sabe de Si | silêncio | nenhuma ordem, brado nem guarda; o grupo age sozinho | ninguém fala por outro: o lorde responde sem o conselheiro |
| `pe_no_chao` | Pé no Chão | terra | ninguém muda de casa, por vontade ou empurrão | ninguém é expulso, preso nem levado |
| `quem_fere_sangra` | Quem Fere Sangra | sangue | todo golpe que fere tira do dono dele 1/4 do que tirou | quem levanta a mão primeiro sangra, e todos veem |

### 3.4 A Mítica muda uma guerra (`PRESENCAS`; `oculto['presenca/K']` = {iid, lugar, ate})
Uma por peça, decidida pela saga da forja (área 4), não por sorteio. Uma vez a cada 28 dias, o dono **estando no lugar**, um bloco. Em 7 dias todos os reinos sabem onde ela está.
**Resposta:** tirar o dono de lá (duelo, intriga, filho doente a três dias de estrada). **Duas Míticas na mesma praça calam uma à outra.**
| chave | nome | ess | o que faz à guerra | o que cobra do lugar |
|---|---|---|---|---|
| `porta` | a Porta que Não Cai | terra | por 28 dias o lugar não se toma de assalto: só pela fome | come o dobro do estoque; ninguém novo entra |
| `de_pe` | o Exército de Pé | sangue | a tropa que marcha com ela não debanda; a frente anda 2 passos no mês, não 1 | um em cada dez não volta a ser quem era: braço a menos na vila por um ano |
| `selo` | a Palavra Jurada | mente | o tratado jurado sobre ela não se quebra: o rei que o quebra adoece (maldição da categoria dela) | qualquer dos que juraram pode chamar o dono, e ele tem de ir |
| `ceu` | o Céu que Obedece | água | escolhe o tempo da região por 7 dias (chuva, seca, neblina, vento) | a região vizinha leva o contrário: seca por chuva, e sabe de quem |
| `volta_dos_seus` | a Última Noite | podridão | os mortos da batalha de hoje lutam mais uma noite, pelo lado do dono | o campo vira lugar maldito por um ano |
| `esquecida` | a Terra Esquecida | sombra | por 28 dias nenhum exército, carta ou cobrador acha o caminho do lugar | nem o mercador: praça sem compra, venda nem notícia |

## 4. O sorteio que a matéria puxa
**Peso, não garantia.** O efeito continua sorteado para todos. Ponto `obra.pesos` (já ligado em `oficio.sorteia`): `{chave: peso}`, tudo 1,0 na entrada.
1. Cada efeito, velho ou novo, tem uma essência. Sem matéria de nome nem núcleo, tudo fica 1,0 e o dado é o de sempre, igual.
2. Para cada essência que a peça traz (matéria, liga, núcleo): a dela ×3, a vizinha ×1,5, a oposta ×0,3 (`essencias.puxa`). Matéria e núcleo se multiplicam; o peso final fica entre 0,3 e 5.
3. **Nenhum efeito passa de 35% da chance de um sorteio** (o que passar desce até lá). Nada chega a zero.
4. **O gosto do ferreiro do mundo:** quem não é o jogador puxa ×2 os efeitos do jeito dele (`TE.JEITO_LUTA` mais `JEITO_NOVOS`). "As lâminas da casa tal sangram" é verdade, e se aprende comprando. A mão do jogador não tem gosto escondido. (A Boca Costurada e os três apelões não estão em jeito nenhum: ninguém os faz por costume.) E o ferreiro que tem a página de uma combinação e faz as duas peças do mesmo dono puxa o par ×2.
5. O nome da Única e o decreto usam a mesma conta sobre a lista deles.
```python
ESSENCIA_DO_EFEITO = {   # os que já existem (os novos trazem a deles em 'ess'); None: não puxa nem é puxado
 'gume': None, 'certeira': 'luz', 'critico': 'sorte', 'cacadora': 'mente', 'vampira': 'sangue', 'sangria': 'sangue', 'aturdir': 'som', 'medo': 'sombra', 'segundo_golpe': 'tempo', 'perfura': 'espinho',
 'couraca': 'terra', 'devolve': 'espinho', 'regenera': 'vida', 'temivel': 'sombra', 'robusta': 'peso', 'guarda': None, 'firmeza': 'silêncio', 'coragem': 'mente', 'guarda_magica': 'vazio', 'chama': 'fogo', 'foco_certeiro': 'luz',
 'leve': 'vento', 'pesa': 'peso', 'nao_quebra': 'sal', 'derruba': 'peso', 'firme': 'terra', 'luz': 'luz', 'fio_manso': 'vida', 'arrancada': 'raio', 'aparadora': 'água', 'expoe': 'gelo', 'ponta_certa': 'sorte', 'desforra': 'sangue', 'escancara': 'podridão', 'amolece': 'veneno', 'folego': 'vento', 'ceifadora': 'fome', 'varredura': 'vento', 'brasa': 'fogo', 'atar': 'silêncio', 'refletora': 'vazio', 'escudo_que_conta': 'som',
 'guardia': 'elo', 'golpe_do_fim': 'peso', 'tempestade': 'raio', 'imortal': 'vida', 'dominio': 'tempo',
 'afinada': 'som', 'fagulha': 'fogo', 'recobro': 'água', 'remendo': 'vida', 'mao_de_medida': 'mente', 'sinete': None, 'prumo': 'terra', 'poupa_ferro': 'fome', 'lastro': 'peso', 'tempera': 'gelo', 'molde': 'mente', 'degrau': 'sorte',
 'cabo_leve': 'vento', 'passo_manso': 'silêncio', 'olho_do_veio': 'terra', 'mao_que_aprende': 'mente', 'insistencia': 'espinho', 'pe_na_trilha': 'vento', 'segunda_batida': 'sorte', 'veio_farto': 'terra', 'braco_de_pedra': 'peso',
 'veio_irmao': 'elo', 'terra_calma': 'silêncio', 'veio_vivo': 'vida', 'golpe_certo': 'luz', 'sangue_da_terra': 'sangue' }
JEITO_NOVOS = dict(gume=('le_na_ferida', 'golpe_guardado', 'come_o_nome', 'dose_que_espera'), guarda=('cai_por_voce', 'prende_o_aco', 'nada_gruda', 'risca_feitico'),
 fôlego=('passa_por_baixo', 'punhado_de_casa', 'troca_de_casa', 'agua_passada', 'compasso'), tranco=('arpeu', 'guarda_trovao', 'tocha_viva', 'palavra_de_peso'))
```
**Quanto puxa** (contado sobre as tabelas de hoje mais as novas, com o corte dos 35%; chance de sair ao menos UM efeito da essência, na média das essências que têm efeito naquela peça):
| peça, efeitos | sem matéria | com matéria | matéria e núcleo iguais | sai algum efeito novo, sem puxar |
|---|---|---|---|---|
| arma Rara, 2 | 12% | 28% | (núcleo só da Épica) | 18% |
| arma Épica, 3 | 14% | 34% | 45% | 42% |
| armadura Épica, 3 | 27% | 55% | 68% | 66% |
| escudo Épico, 3 | 21% | 48% | 61% | 74% |
| amuleto Épico, 3 | 33% | 63% | 74% | 94% |
| foco Épico, 3 | 37% | 68% | 75% | 76% |

Onde a essência não tem efeito nem vizinho que caiba (fogo num amuleto Raro), ela não puxa nada, e a tela diz: "a matéria se cala no sorteio". A característica certa dela continua.

## 5. Os estados e as reações
**O que já existe não se duplica.** `preso, cego, lento` e o `mudo` da mordaça já moram em `f['est']` (magia). `esta()` lê os dois lugares; `poe()` só escreve em `f['rx']`. O breu (untado), a casca, o exposto, o amolecido e o chão seguem como estão.
```python
# f['rx'] = {estado: [ate, de, casas]}. ate = f['turnos_n'] + n (TURNOS DE QUEM O TEM; vale enquanto turnos_n <= ate). de = 'NOME' ou 'NOME:modo'. modo: raiz | teia | gelo | ferro | luz | arpeu. Luta velha: sempre f.get('rx')
def poe(S, e, estado, rodadas, de, casas=2)   # -> True se pegou. Sem dado: quem pede Firmeza testa antes de chamar. `casas`: só o ancorado
def esta(S, e, estado)                        # 'preso': rx, est.preso ou e['preso'] · 'calado': rx ou est.mudo · 'cego','lento': rx ou est · 'encharcado': rx ou magia._molhado · 'fogo','sangue': os filetes e o sangra · 'veneno': e['veneno'] ou dose dormindo
def tira(S, e, estado, porque='')             # estado='tudo': os doze, os de f['est'], filetes, veneno, doses, exposto e amolecido (Nada Gruda); estado='ruim': o mesmo, menos os bons
def toca(S, a, e, ess, dano=0, w=None, parte=None)     # a essência tocou e: se há reação, acontece e devolve a chave; senão None (e quem chamou põe o estado dele)
def racha(S, e, parte, rodadas=2)             # a parte protege METADE até o fim da rodada seguinte (luta.protecao); parte None: o corpo todo (o bicho). A quebra da área 3 usa esta
def nevoa(S, x, casas, rodadas, fecha=False)  # névoa na casa x e nas do lado (S['rx_nevoa'] = [x, casas, r_final, fecha]); fecha=True (o aço de neblina): o tiro não passa, em vez de −4
def pode_saltar(S, f)                         # None, ou o porquê (ancorado): as áreas 3, 5, 6, 7 e 8 perguntam antes de todo salto
```
**Leis dos estados:** até 3 turnos de prazo, sempre · até 3 dos doze por corpo (o quarto tira o mais velho) · o mesmo estado pega uma vez por rodada · **o corpo aprende:** cada vez que `preso, cego, calado` ou `confuso` acaba, `f['rx_calejo'][estado] += 1`, e o próximo dura isso a menos (chegou a 0, não pega); chefe e bicho grande já começam com 1; o que cai por Nada Gruda não ensina · nenhum estado tira turno inteiro (quem tira é `magia.tira_turno`, com o freio dela) · sem vida: não fica `faminto, confuso`, envenenado nem sangra · imaterial: não fica `preso, gelado, encharcado, pesado` · o golpe põe no máximo um estado.
```python
ESTADOS = {  # dura: turnos de base · poe: a essência que o traz · sai: além do prazo · 'soltar' = a ordem de 1 ação
 'encharcado': dict(nome='encharcado', dura=3, poe='água', sai=('fogo','sal','soltar'),
    faz='o raio salta dele, o gelo o prende; tiro dele com arco ou besta: -2', troco='fogo não pega nele: filete de fogo apaga e nenhum abre'),
 'gelado':     dict(nome='gelado', dura=1, poe='gelo (só voz e lei: o sussurro põe `lento`)', sai=('fogo','soltar'),
    faz='sem reação: não apara com Aparadora, não guarda ninguém, não dá golpe livre (reac=0); impacto o trinca', troco='o sangue e o veneno dele PARAM enquanto dura (não tiram PV nem gastam prazo), e voltam depois'),
 'preso':      dict(nome='preso', dura=2, poe='vida (raiz), espinho (teia, laço), gelo', sai=('soltar','fogo se é raiz ou teia','passagem','água na voz ou acima'),
    faz='não anda, não recua, não foge', troco='nada o derruba, empurra ou puxa'),
 'lento':      dict(nome='de perna pesada', dura=2, poe='gelo (sussurro), tempo', sai=('soltar','vento'),
    faz='anda 1 casa por ação', troco='quem anda devagar não dá as costas: não leva golpe livre ao recuar'),
 'marcado':    dict(nome='marcado', dura=3, poe='luz', sai=('sombra','soltar'),
    faz='não se esconde nem some; escuro, neblina e cobertura não pesam em quem o ataca', troco='a luz é dele também: o escuro não pesa no golpe dele'),
 'calado':     dict(nome='sem voz', dura=2, poe='silêncio', sai=('som',),
    faz='não lança feitiço, não dá ordem nem brado, não chama reforço, e NÃO CONSEGUE SE RENDER', troco='grito, canto, brado e medo de peça não o pegam'),
 'cego':       dict(nome='cego', dura=1, poe='luz (crítico), cinza, fumo', sai=('água','soltar'),
    faz='-4 no golpe, -8 no tiro, sem golpe livre (os números de hoje)', troco='não vê o que apavora: Pavor, Temível e Medo não o testam'),
 'pesado':     dict(nome='pesado', dura=2, poe='peso', sai=('vento','soltar'),
    faz='quem voa desce; todo golpe dele custa 1 de fôlego a mais; não salta', troco='o golpe dele de perto cai com +15% (luta.pilha), e nada o empurra'),
 'confuso':    dict(nome='sem saber quem é quem', dura=1, poe='mente, sorte virada', sai=('levar dano','soltar de um aliado'),
    faz='no começo do turno perde 1 ação e acerta quem estiver MAIS PERTO dentro do alcance, de qualquer lado (metade de unica_luta._medio, sem dado; empate: quem o feriu por último, depois o nome)', troco='ninguém lê o que ele vai fazer ("?" na tela), e medo não o pega'),
 'faminto':    dict(nome='faminto', dura=3, poe='fome', sai=('derrubar alguém','beber ou comer (1 ação)'),
    faz='o fôlego que volta no turno (+1) vai para quem o pôs assim, se este está de pé a até 3 casas', troco='se ele derruba alguém, o fôlego enche inteiro'),
 'enraizado':  dict(nome='fincado', dura=3, poe='terra (em si, por escolha)', sai=('soltar','fogo se é raiz'),
    faz='nada o empurra, puxa ou derruba, e nenhum inimigo passa por ele', troco='não anda; +25% do dano de feitiço de área nele'),
 'ancorado':   dict(nome='ancorado', dura=2, poe='espinho', sai=('soltar','quem o ancorou cair'),
    faz='não salta, não some, e não se afasta mais de `casas` de quem o ancorou', troco='a corrente tem duas pontas: quem o ancorou também não salta nem passa disso'),
}
# os de hoje: 'fogo' = L._filete(..., 'fogo') · 'sangue' = filete de Sangria ou e['sangra'] · 'veneno' = e['veneno']
```
Como cada um age no código:
- `gelado` guarda `filetes` de sangue, `sangra` e `veneno` em `f['rx_guarda']` e os devolve ao sair (e em `luta.volta`, se a luta acaba antes); o que abrir nesse meio também vai para lá. `reac=0` ao pôr e em `luta.turno`.
- `cego`, `encharcado` (tiro): `luta.fixo` com número negativo; se `est.cego` já vale, nada a mais. `cego`, `calado`, `confuso`: em `luta.fecha_rodada`, `medo_fontes` se esvazia antes do teste. `marcado`: devolve em `luta.fixo` a pena que o escuro, a neblina ou a cobertura tirou.
- `calado`: `luta.vai_lancar` devolve "sem voz". A rendição: quem quebraria se rendendo larga a arma (`sem_arma`, `f['rx_maos']=True`) e só espera, e a luta NÃO para: **cabe ao jogador ver.** A frase: "larga a arma e abre as mãos; não sai som". Se ninguém o golpeia até a voz voltar, `L._rende` o rende; se o golpeiam, pega a arma e luta até o fim.
- `pesado`: ao pôr, tira `'voa'` de `f['tracos']` e guarda em `f['rx_voa']`; o fôlego a mais sai em `luta.golpeou` e `luta.errou`.
- `enraizado` e `ancorado`: `luta.barra`. O salto: `pode_saltar`; os feitiços de tipo `salto`, em `luta.vai_lancar`.

### 5.1 As quatro ordens (`luta.ordem`, `luta.acao`, `luta.ato`, `tabelas_palavras.py`)
- **`chamar EFEITO [em ALVO]`** · seção 2.1. O decreto também: `chamar decreto`. De novo no que é liga e desliga (Tocha, Golpe Guardado): troca.
- **`soltar [ALIADO] [com fogo]`** · 1 ação, em si ou num aliado colado: tira UM estado da coluna `sai` (o que mais prende primeiro: preso, ancorado, cego, confuso, gelado, pesado, lento, encharcado; `marcado` só se for o único; `enraizado`, sempre). Confuso, ou preso no modo `ferro`, não se solta sozinho. A perna presa de ferida (`e['preso']` de hoje) não é laço: não sai assim. **Com fogo** (pede arma com fogo, tocha ou braseiro ao lado): queima a raiz ou a teia, ou fecha TODO o sangue de uma vez (reação `cauteriza`).
- **`apagar sombra em NOME | apagar feitiço`** · 1 ação: desfaz a Sombra de Pé (sem dado) ou golpeia o Feitiço que Pensa.
- **`juntar NOME | nada`** · não gasta ação, uma vez por luta: acende (ou apaga) uma combinação que já está no caderno.

Tupla: `dict(acao='var', ac=['rx_soltar', NOME, com_fogo], diz=...)` e as irmãs `rx_chamar, rx_apagar`.

### 5.2 As reações
**Leis:** uma reação por alvo por rodada (`e['rx_r']`) · nenhuma rola dado · a reação gasta o que a armou, menos onde diz · a mesma reação no mesmo alvo vale duas vezes por luta · o dano dela sai por `unica_luta._fere`, com teto de 20% do PV máximo de quem leva (chefe e grande: 8%; o resto se perde), e não dispara outra (`S['rx_dentro']`) · **aliado, inimigo e você: mesma conta** · par fora da lista convive, sem nada.
**De onde vem o toque, já com o que existe:** fogo = Brasa, corpo ardente, Tocha Viva, feitiço e sopro de fogo · raio, gelo, vento, sombra = `elem` do feitiço (e o Guarda-Trovão) · impacto = `w['golpe']` · luz = efeito Luz, `clarão` · água = chuva e água de `S['tempo']` (no estado). O resto (sal, som, tempo, passagem, água de arma) vem de `w['ess'] = [(essência, nível)]`, que a área 5 copia em `ficha.peca`. A quebra por fraqueza (área 3) vem depois da reação, no mesmo golpe.
```python
REACOES = {  # tem: o que já está no alvo · toque: o que chega · a ordem é a do dict (a primeira que serve é a que acontece)
 'chamariz':   dict(tem='OUTRO corpo marcado a até 3 casas do atingido', toque='raio', nome='O chamariz', faz='30% do dano do raio salta para o marcado, seco ou molhado, em vez de procurar o vizinho', gasta='a marca', troco='o marcado pode ser um dos seus'),
 'salta':      dict(tem='encharcado', toque='raio', nome='O raio que salta', faz='30% do dano pula para até 2 outros a 1 casa dele que estejam encharcados ou de malha ou placa', gasta='só o encharcado do primeiro (a chuva não acaba)', troco='pega os seus, e você se estiver molhado e colado; quem tem terra (matéria, ou enraizado) engole o salto'),
 'prende':     dict(tem='encharcado', toque='gelo', nome='A água que segura', faz='fica preso 1 turno (modo gelo). No feitiço, o COMBINA já o faz: aqui só gasta', gasta='o encharcado', troco='preso, ele não pode ser derrubado nem empurrado'),
 'trinca':     dict(tem='gelado', toque='impacto', nome='O trinco', faz='a parte atingida racha (`racha`): protege METADE até o fim da rodada seguinte; parte nua: fica exposto na rodada', gasta='o gelado', troco='a arma que trincou perde 2 de durabilidade; e o sangue parado volta a correr'),
 'derrete':    dict(tem='gelado', toque='fogo', nome='O degelo', faz='sai o gelado, fica encharcado 2 turnos', gasta='o gelado e o fogo do golpe (não abre filete)', troco='você apagou o próprio fogo: a jogada agora é o raio'),
 'nevoa':      dict(tem='encharcado', toque='fogo', nome='A névoa', faz='vapor na casa dele e nas duas do lado até o fim da rodada seguinte: tiro que a cruza, -4; dentro dela ninguém fica marcado e quem sai não leva golpe livre', gasta='o encharcado e o fogo (com chuva ou luta na água não há névoa: o fogo só morre)', troco='a névoa é de todos: é por ela que o ferido foge'),
 'estoura':    dict(tem='veneno (ou dose dormindo)', toque='fogo', nome='O veneno que estoura', faz='tira de uma vez 75% do que o veneno e as doses ainda tirariam', gasta='o veneno, as doses e o fogo do golpe', troco='a fumaça cega 1 turno todos os colados nele, de qualquer lado, inclusive você'),
 'queima_raiz':dict(tem='preso ou enraizado, de raiz ou teia', toque='fogo', nome='A teia que arde', faz='solta na hora', gasta='a prisão', troco='quem estava dentro fica com um filete de fogo (5% do PV por 2 rodadas)'),
 'cauteriza':  dict(tem='sangue', toque='fogo de um ALIADO, pela ordem `soltar com fogo`', nome='O ferro na ferida', faz='fecha todo o sangue, até o que não se ata', gasta='os filetes de sangue', troco='6% do PV máximo e exposto até o fim da rodada'),
 'espalha':    dict(tem='fogo', toque='vento', nome='O fogo que anda', faz='o filete mais forte passa também, pela metade, a quem estiver mais perto dele para o lado que o vento sopra (até 2 casas)', gasta='nada; se o filete só tinha 1 rodada, o vento o APAGA', troco='o vento sopra para longe de quem o lançou: do outro lado, sopra em você'),
 'revela':     dict(tem='escondido, na sombra ou com sombra acesa', toque='luz', nome='Quem estava ali', faz='perde o esconderijo e fica marcado 1 turno; a Sombra de Pé se desfaz', gasta='a sombra', troco='o contrário também vale: sombra tocando um marcado apaga a marca'),
 'limpa':      dict(tem='veneno, dose ou podridão', toque='sal', nome='O sal na ferida', faz='sai o veneno e a ferida volta a fechar', gasta='tudo isso', troco='arde: cura nele rende metade por 2 turnos'),
 'estilhaca':  dict(tem='rígido: placa, escudo, osso, carapaça ou gelado', toque='som', nome='O estilhaço', faz='placa e escudo perdem 3 de durabilidade; osso, carapaça e gelado racham como no trinco', gasta='o gelado', troco='BARULHO: acorda quem dorme; na masmorra, alarme +1'),
 'nao_sai':    dict(tem='ancorado', toque='passagem', nome='A corrente', faz='o salto falha e se gasta; quem tentou fica preso 1 turno (ferro)', gasta='o ancorado', troco='a corrente arrebenta: quem ancorou perde a dele'),
 'afunda':     dict(tem='encharcado', toque='peso', nome='O fundo', faz='vai ao chão; se a luta é na água, fica preso 1 turno em vez disso', gasta='o encharcado', troco='caído na água ou na lama, nem fogo nem raio de arma o acham até levantar'),
 'desnorteia': dict(tem='cego', toque='som', nome='De que lado?', faz='fica confuso 1 turno', gasta='o cego', troco='confuso, bate no mais perto: afaste-se, ou é você'),
 'lava':       dict(tem='veneno acordado e sangue juntos', toque='(fim da rodada)', nome='O sangue leva', faz='o veneno perde 1 rodada de prazo a mais', gasta='nada', troco='quem ata o sangue segura o veneno dentro: escolher qual dos dois'),
 'cobra':      dict(tem='fogo, sangue ou veneno', toque='tempo', nome='A conta agora', faz='tudo o que o mais forte deles ainda tiraria sai já, com 80%', gasta='ele', troco='dava para atar e curar; agora não: serve também para ACABAR com o seu, se você aguenta'),
}
```
**A corrente que se aprende:** gelo → fogo → raio (gelado, encharcado, salto) pede três mãos e ao menos duas rodadas. O Compasso junta duas mãos antes que o inimigo se solte.

## 6. As combinações: duas peças que conversam
**As leis.** (1) Nasce de dois efeitos ACORDADOS no mesmo corpo (peças diferentes ou a mesma); nunca se grava na peça: `reacoes.combina(f)` a calcula. (2) Uma acesa por corpo, por luta. (3) **Acesa, toma o lugar dos pais:** os marcados com `!` param de valer até o fim da luta (saem de `f['fontes'][i]['efeitos']` ou `w['efeitos']`, que são cópias da luta). (4) `dois=True`: o segundo pai pode estar num aliado COLADO; o troco cai nos dois. (5) Não ocupa lugar de efeito nem passa a porta: vale a força do pai mais forte, nunca apelão. (6) Peça quebrada ou que dorme desfaz a conversa na hora.
**Não saber é diferente de saber.** Página em branco: ela acende SOZINHA quando o gatilho acontece, boa hora ou má. Página escrita: só com `juntar NOME` (as de fora da luta: o comando pergunta antes).
```python
COMB = {  # pais: '!' = dorme enquanto acesa · f: força · e: essência · resp: a resposta
 # ---- na luta (12)
 'ferro_em_brasa': dict(nome='Ferro em Brasa', pais=('brasa','devolve!'), onde='arma + armadura', f='forte', e='fogo', dois=True, quando='alguém o golpeia de perto enquanto há um inimigo ardendo pelo seu fogo',
    faz='o que o Devolve tiraria vira filete de fogo em quem bateu (metade, por 2 rodadas) e TOCA fogo: pode reagir', troco='você brilha: fica marcado enquanto houver fogo seu aceso', resp='bater molhado ou de longe; chuva', sinal='a armadura estala como ferro saído da água'),
 'laco_de_fogo':   dict(nome='Laço de Fogo', pais=('arpeu','tocha_viva'), onde='arma + armadura ou escudo', f='forte', e='espinho', quando='você está aceso e puxa quem o Arpéu prendeu',
    faz='a corrente arde: enquanto você estiver aceso, o ancorado conta como dentro do seu fogo, esteja onde estiver, e soltar-se lhe custa 2 ações, não 1', troco='o fogo corre nos dois sentidos: você perde 5% por rodada, não 2,5%, e não pode se apagar enquanto ele estiver preso', resp='água e chuva; bater em quem está aceso; chegar a um aliado que o solte', sinal='a corrente chega quente à mão'),
 'sede_antiga':    dict(nome='Sede Antiga', pais=('vampira!','sangria'), onde='arma', f='forte', e='sangue', quando='um inimigo sangra por dois filetes seus',
    faz='no fim da rodada você cura a parte da Vampira sobre TUDO o que os seus filetes tiraram, a qualquer distância (no teto da cura do dia)', troco='o golpe não cura mais; rodada em que ninguém sangra, você perde 1 de fôlego', resp='atar, cauterizar, gelar o ferido; quem não tem sangue', sinal='o fio fica escuro antes de tocar'),
 'bate_estaca':    dict(nome='Bate-Estaca', pais=('segundo_golpe','derruba'), onde='arma', f='normal', e='peso', quando='o Segundo Golpe acerta quem está no chão',
    faz='prega o alvo: preso 1 turno (ferro), no chão; ele não levanta sem um aliado que o solte', troco='a arma fica fincada: você também fica preso 1 turno', resp='Firme; um aliado colado; quem ataca você parado, de longe', sinal='a cabeça da arma desce pesada demais'),
 'resposta_do_ferro': dict(nome='A Resposta do Ferro', pais=('segundo_golpe','devolve!'), onde='arma + armadura', f='normal', e='elo', quando='você leva dois golpes de perto na mesma rodada',
    faz='o que a armadura devolveria fica GUARDADO na arma (até um golpe médio seu) e sai inteiro, em quem você escolher, no próximo Segundo Golpe que acertar', troco='enquanto guarda, quem bate em você não leva nada; acabou a luta com ele guardado, a arma perde 3 de durabilidade', resp='não bater de perto; matar o tempo até acabarem os Segundos Golpes', sinal='o cabo treme quando a armadura leva pancada'),
 'nome_que_corre': dict(nome='O Nome que Corre', pais=('medo','temivel!'), onde='arma + armadura ou escudo', f='normal', e='sombra', quando='um inimigo foge da luta com medo de você',
    faz='no fim da rodada, os do lado dele a 2 casas têm mais uma fonte de medo (a CD do Medo da arma); quem fugir corre e CONTA', troco='os seus colados em você também testam, contra 4 a menos. E a notícia nasce com o seu nome: 30 dias, na praça dali, jeito duro +2 e jeito manso -2 (fala.conta)', resp='gente calada ou cega; chefe de moral firme; morto-vivo', sinal='o de trás recua antes de você chegar'),
 'mao_que_poupa':  dict(nome='A Mão que Poupa', pais=('fio_manso','coragem!'), onde='arma + amuleto', f='normal', e='mente', quando='você derruba alguém e ele fica vivo',
    faz='todo inimigo ACUADO se rende na hora, e todo abalado fica acuado (só gente)', troco='quem você derruba nesta luta fica vivo e firme (morte=[3,0]): não dá para acabar com ninguém; cada um deles sabe o seu rosto, e um volta (área 14)', resp='bicho e morto não se rendem; o líder de pé os segura firmes', sinal='o último golpe chega mais leve do que você deu'),
 'espelho_fundo':  dict(nome='Espelho Fundo', pais=('refletora!','guarda_magica!'), onde='escudo + amuleto', f='forte', e='vazio', quando='um feitiço que fere o acerta',
    faz='ele não fere: fica no escudo por 3 rodadas (luta.feitico devolve 0). `chamar espelho em NOME` (1 ação) o devolve com metade do dano, em quem você quiser', troco='com ele dentro, nada o protege de magia; golpe crítico em você, ou o fim do prazo, e ele estoura em VOCÊ (metade)', resp='mandar primeiro um feitiço fraco; bater no escudo', sinal='o escudo fica mais fundo do que é'),
 'rastro_quente':  dict(nome='Rastro Quente', pais=('arrancada!','ceifadora'), onde='arma, ou arma + armadura', f='forte', e='vento', quando='você derruba alguém e não alcança outro',
    faz='anda até 2 casas, de graça e sem golpe livre, até o próximo, e a Ceifadora bate', troco='você sai da linha: aberto (-4 na Defesa) até o fim da rodada seguinte, e quem você guardava fica só', resp='fila funda, chão ruim, alguém fincado no caminho', sinal='o pé vai antes da vontade'),
 'no_dos_dois':    dict(nome='O Nó dos Dois', pais=('atar','firmeza'), onde='arma + amuleto', f='forte', e='silêncio', quando='o Atar enche e ata um lançador',
    faz='enquanto o nó dura, o feitiço dele que tem alvo só sai contra VOCÊ (luta.vai_lancar: "o nó puxa a palavra"; a Mana dele fica, a ação vai)', troco='o nó é dos dois: nesses turnos você não lança, não bebe poção e cura de magia não o alcança', resp='desfazer; feitiço de área; esperar 2 turnos', sinal='a garganta aperta quando ele abre a boca'),
 'lanterna_de_caca': dict(nome='Lanterna de Caça', pais=('luz','cacadora'), onde='arma, ou arma + qualquer peça', f='forte', e='luz', dois=True, quando='você fere no escuro uma presa do tipo da Caçadora',
    faz='ela fica marcada 3 turnos; se foge marcada, a luz segue com ela no mundo: por 3 dias, +6 no rastro naquele ermo (ponto passiva, rastro)', troco='nesses 3 dias quem é visto primeiro é você: não surpreende ninguém', resp='sombra; a toca funda; água corrente', sinal='a presa olha para trás, e os olhos ficam acesos'),
 'carne_de_bigorna': dict(nome='Carne de Bigorna', pais=('regenera!','robusta'), onde='armadura (uma ou duas partes)', f='normal', e='vida', quando='no fim da rodada você tem dois males ao mesmo tempo (filete, veneno, gelado, lento, pesado, encharcado)',
    faz='a Regenera deixa de dar PV: a cada fim de rodada ela fecha UM mal (o veneno, depois o filete mais forte, depois um estado)', troco='nenhum PV volta; e o corpo cobra depois: +1 de fome ao fim da luta', resp='golpe grande e limpo, sem mal nenhum', sinal='a ferida fecha com casca escura'),
 # ---- fora da luta (4)
 'nada_se_perde':  dict(nome='Nada se Perde', pais=('poupa_ferro','recobro'), onde='martelo + tenaz', f='normal', e='fome', quando='você fecha a quinta obra de metal com as duas na mão',
    faz='cada obra de metal, boa ou perdida, deixa 1 raspa da matéria principal (nome e categoria) em marca.raspas; 5 raspas da mesma categoria, 1 bloco: viram 1 matéria, do nome que mais aparece nelas', troco='a caixa guarda o NOME de tudo o que você já forjou: numa revista, a matéria proibida está lá (área 12)', resp='roubar a caixa, ou fazê-la falar', sinal='a limalha se junta sozinha num canto da mesa'),
 'feita_para_um':  dict(nome='Feita para Um', pais=('sinete','mao_de_medida'), onde='martelo + tenaz', f='normal', e='elo', quando='você ajusta sob medida uma peça que já levou o seu sinete',
    faz='a peça passa a conhecer o dono (oculto peca/IID.um = PID): na mão de outro, o último efeito dela dorme; e marca nenhuma se falsifica nela: quem a examina lê de quem é e quem a fez', troco='não se revende: vale metade em qualquer loja; e o que ela fizer na mão dele é seu também, na boca do povo', resp='o herdeiro do dono a acorda com 1 bloco de oficina', sinal='a peça pesa menos quando ele a segura'),
 'teima_da_pedra': dict(nome='Teima da Pedra', pais=('insistencia','olho_do_veio'), onde='a mesma ferramenta de coleta', f='normal', e='terra', quando='três blocos seguidos falham no mesmo dia, no mesmo lugar',
    faz='a pedra mostra o que esconde: o nome de UM material de `lugar.veios` dali, mesmo que ninguém o conheça, ou a certeza de que não há nenhum', troco='-5 de durabilidade, e o barulho chama: a chance de bicho dobra no bloco seguinte', resp='uma vez por lugar; quem ouviu a batida também vem ver', sinal='o cabo aponta sempre para o mesmo lado'),
 'penhor_de_segredo': dict(nome='Penhor de Segredo', pais=('boca_costurada','palavra_de_peso'), onde='o mesmo amuleto', f='normal', e='mente', quando='você leva fiado pela Palavra de Peso com um segredo guardado na Boca Costurada',
    faz='o segredo entra no lugar do amuleto: venceu o dia sem pagar, a dívida morre, o amuleto fica, e o credor passa a saber o segredo', troco='no mesmo dia o dono do segredo sabe quem o vendeu (inimigo, com motivo), e a boca trinca', resp='quem já sabe aquele segredo não o aceita; o dono dele pode pagar a sua dívida antes, e aí deve-se a ele', sinal='o fio da boca afrouxa quando você fala em dinheiro'),
}
```
`COMB` aceita qualquer chave de `TE.EFEITOS` e das ferramentas. Página: `comb/CHAVE`; nenhuma chave de reação e de combinação se repete, e a página de essências da área 1 é `comb/A+B`.

## 7. Como se descobre, e o que é "?"
- **A peça dele:** ao nascer ou ao comprar, lê o nome, a regra e o que cada uso custa. A **resposta** fica "?", com um sinal ("alguma coisa a cala"), até vê-la acontecer, perguntar a um mestre (fala), ou perder para ela. Página: `hab/efeito-CHAVE`.
- **A peça do outro:** só o sinal à vista (a lâmina brilha, o escudo estala, o homem não tem sombra). O primeiro uso, o Lê na Ferida ou o decreto Meio-Dia a mostram.
- **O que a matéria puxa:** quem tem `ess/E` lê, ao abrir a obra, "puxa para o som: perto de 1 em 2 de sair um efeito assim". Quem não tem: "o ferro parece querer alguma coisa: ?". Forjar três peças da mesma matéria escreve a página.
- **O nome da Única:** antes de batizar, só "ela espera um nome". O poder aparece na primeira vez que serviria (a porta fechada, o ladrão que acorda sem ela).
- **A reação:** o estado sempre se vê ("encharcado, 2 turnos"); o que ele arma é "?" até acontecer uma vez diante dele, venha de quem vier. `S['rx_vistas']` a guarda e `luta.volta` escreve `comb/salta` com o que ele VIU, sem número. Uma página por luta, a mais forte. O teste custa a ação e o frasco; o erro (pegou um aliado) escreve a mesma página.
- **A combinação:** 1ª vez que o gatilho acontece, só o `sinal` na tela e `marca.comb_viu.K = 1` ("o cabo treme. ?"). 2ª vez, noutra luta: acende sozinha e a página se escreve. Daí em diante, só com `juntar`.
- **A pessoa:** ferreiro, capitão ou caçador de nível 20 para cima sabe 1 página de `comb` (`estado.sorte(E, 'reacoes|sabe|'+pid)`). Vende por favor ou lição, nunca só por prata, e muda de assunto se é rival. Ver o inimigo fazer duas vezes também ensina.
- **O erro ensina:** a troca que falhou, a sombra que não veio no escuro, a dose que o fogo estourou: escreve a página daquele efeito, com a resposta. `caderno.TOTAL['comb']` conta 34 (18 e 16).

## 8. Os pontos, as linhas que faltam e os comandos
| ponto | o que faz |
|---|---|
| `ficha.gente`, `ficha.peca` | leva à ficha a técnica comida, `caiu`, o decreto, o nome, `F['rx_sabe']` (as páginas `comb/`), `F['comb_viu']` |
| `luta.abre` | `combina(f)` para cada um; o par do inimigo fica em `f['comb_pode']` |
| `luta.rodada`, `luta.turno` | o Feitiço que Pensa sai; o atraso do Compasso (`ini_mod`, devolvido em `luta.fecha_rodada`) · vence prazos, `gelado`, `faminto`, `confuso`, o puxão do Arpéu, a sombra golpeia (`L.golpe(..., extra='meio')` com `luta.dano` acertando os 3/4) |
| `luta.ordem`, `luta.acao`, `luta.ato`, `luta.opcoes` | as quatro ordens · até 2 opções na tela, só com o que cabe agora, com custo e chance · o que o inimigo prepara. O Compasso mexe em `S['fila']` |
| `luta.linha`, `luta.lugar`, `luta.esconde` | cargas, doses e estados à vista · decreto em vigor, casas acesas, "névoa na casa 3" · apaga na cópia `f['fxv']`, os `NOVOS` e o `comb_pode` do inimigo ainda não vistos |
| `luta.golpeou`, `luta.feiticou`, `luta.errou` | G, Lê na Ferida, Arpéu, doses, Prende o Aço, solturas · `toca()` com cada essência do golpe (a de maior nível primeiro; impacto por último), gatilhos (o Segundo Golpe se reconhece por `fx_usos` ter subido) · Passa por Baixo, carga do Guarda-Trovão (`e['aparou_r'] == S['r']`), fôlego do `pesado` |
| `luta.dano`, `luta.feitico`, `luta.vai_lancar` | cortam a zero e escrevem: Golpe Guardado, Cai por Você, Conta Aberta, Espelho Fundo; metade fora do par · enraizado na área (aumento: em cima do dano do feitiço, até +25%) · Risca o Feitiço, Só o Aço, calado, Nó dos Dois, salto de ancorado |
| `luta.fixo`, `luta.pilha`, `luta.protecao` | cego, marcado, névoa, flanco do Passa por Baixo, sem sombra · pesado · a parte rachada |
| `luta.barra`, `luta.pisou` | Pé no Chão, enraizado, corrente · a casa acesa da Tocha |
| `luta.decide`, `luta.alvo` | a regra `robo` de cada linha; seção 9 |
| `luta.cai`, `luta.caiu`, `luta.fecha_rodada` | Ninguém Morre Aqui · o dono caiu: golpe guardado e doses; Come o Nome; faminto, Rastro Quente, Mão que Poupa · `lava`, Sede Antiga, Carne de Bigorna, Nada Gruda, a Conta cai, prazo do decreto |
| `luta.volta`, `luta.depois` | `caiu`, `comeu`, `doses`, a lembrança que nasceu e a pergunta, páginas, `comb_viu` · notícia do Nome que Corre, alarme do estilhaço, luz da Lanterna |
| `obra.pesos`, `obra.nasce`, `obra.mostra`, `obra.fechou`, `coleta.rendeu`, `coleta.depois` | o sorteio puxado · os dois sinetes · a frase do que puxa · o nome e o decreto (aqui já há id), Nada se Perde · Mão Errada · Teima da Pedra |
| `bloco`, `fala.conta`, `fala.depois`, `passiva` | Punhado de Casa · a lembrança que alguém reconhece, o Nome que Corre · Boca Costurada, o decreto na sala · rastro da Lanterna |
| `peca.mostra`, `peca.vendida`, `heranca` | a tela da peça, Feita para Um · a que Volta · a saudade, o herdeiro que acorda a peça |

**Linhas `# (variedade)` nos arquivos grandes** (o ponto não cobre). Em `luta.py`: `_nao_anda` e `_passo` (`or S.get('var') and reacoes.esta(...)` para `preso`/`enraizado` e `lento`); `_derruba` (`preso, pesado, enraizado` não caem); `_moral` duas vezes (o bicho com `preso` daqui fica encurralado; o `calado` que se renderia abre as mãos); `_anda` (`colados = []` para quem está `lento` ou sai da névoa); `_ACOES` (os quatro verbos, senão são lidos como nome de técnica). Em `magia._molhado`: o encharcado arma o `COMBINA` de hoje, que não muda. Em `oficio.efeitos_em_uso`: o efeito emprestado pela Mão Dada (`o['mao_dada']` = [PID, efeito]). Em `tabelas_oficio.py`: a linha da seção 2.3.3.
**Comandos** (`python3 reacoes.py ...`, palavra errada sai com `sys.exit`, todos em `tabelas_palavras.py`): `ver IID` · `lembra IID sim|nao` · `nome IID "NOME"` · `raspa IID` · `enxerta DE PARA` · `terra IID` · `segredo IID PID` · `trinca IID` (o Mestre: o segredo foi repetido) · `fiado IID PID VALOR` · `paga IID` · `decreta IID` (na sala) · `presenca IID` · `dose PID` (a palavra, fora da luta) · `raspas PID`.

## 9. O mundo usa igual
- **Gente:** o ferreiro do mundo e o rival sorteiam da mesma lista, com o gosto deles; quem forja uma Única disputa os mesmos dez nomes. Casa ou reino com Mítica a usa na `virada` (uma conferência a cada 28 dias por peça).
- **Sem ordem** (`luta.alvo`, sem dado): quem tem um toque prefere, entre os que alcança, o que já está armado para ele, e NÃO usa raio com aliado encharcado colado no alvo. (`luta.decide`): preso com inimigo que não alcança, ou aliado colado confuso ou preso com ferro, solta. Com par na mão e nível 20+, a combinação acende no gatilho.
- **Bicho:** não veste; as mesmas regras chegam nele pelos traços e pelas quebras da área 3. Hoje, veneno (surucucu, aranha, basilisco, serpe, hidra) já arma `estoura` e `lava`; corpo ardente e sopro já tocam. Pedido à área 3: a aranha põe `preso` (teia) uma vez por luta; o que mora no brejo sai dele encharcado; o que voa teme `pesado`. A chuva encharca os dois lados desde o começo.
- **Tropa:** patrulha com lançador leva um balde: molha e recua. Quem lutar com ela aprende `salta` do jeito caro.

## 10. As ligações
- **Dá:** à 3, `racha`, `poe`, `esta` e `pode_saltar`; à 5 e à 6, a lista `NOVOS` por peça (arma de nome e conjunto não repetem estes verbos) e a razão para forjar duas peças que se falam; à 7, o encharcado que arma feitiço; à 8, estados que uma habilidade prepara e outra cobra; à 11, os estados, `toca()` para braseiro e poço, a névoa e os decretos; à 12, as presenças, a caixa de raspas e o que é crime (dose, risca, sombra); à 14, segredo, lembrança, o poupado que volta; à 16, a que Volta, a disputa pelos dez nomes e o enxerto.
- **Recebe:** da 1, `materia_de`, a essência e o nome nas raspas; da 3, `nucleo_de`, teia, brejo e fraqueza; da 4, a saga que escolhe a presença e o reforço que acorda o Cai por Você; da 5, `w['ess']`; da 7, o elemento do feitiço; da 13, `lugar.veios`; da 14, o segredo de cada um. O que ainda não existe se lê com `try/import` que cala (Boca Costurada sem a 14: o Mestre escreve o segredo à mão pelo comando).

## 11. Três cenas
1. **A conta.** O capitão dos Astolan abre a conta com metade do sangue no chão. Ferord pode bater e escrever o nome, ou recuar duas rodadas e deixar Inês sozinha na porta. O que ele golpear, se não o matar a tempo, terá sido de graça; o que ele fugir, fica escrito.
2. **A ponte na chuva.** O capitão deles, de placa, com Inês colada nele, os dois encharcados. Bater o Compasso agora faz o raio sair antes de todos, e pega Inês. Mandá-la recuar gasta o Compasso com ela, e na rodada seguinte os dois agem por último.
3. **O segredo em penhor.** O mercador tem a matéria, e sai da cidade amanhã. Ferord não tem prata; tem o que uma viúva lhe contou com a mão no amuleto. Se não pagar em 28 dias, a dívida morre sozinha, e a viúva saberá no mesmo dia quem a vendeu.

## 12. A entrada no save (Dia 432, Belogar)
`efeitos_entrada(E)`, por `sorte_fixa`, sem prata nova e sem tocar na ficha nem nas peças de Ferord. Ninguém ganha página.
1. Peça pronta não muda. As que ainda têm efeito por sortear passam a sortear da lista nova.
2. **Três peças Raras ou Épicas de gente viva com nome, na região**, com vaga de efeito, ganham um dos novos, com a história "ninguém soube dizer o que ela tem": um guarda com o Compasso, um caçador com o Arpéu, alguém da cidade com a Boca Costurada, se houver quem os use.
3. As Raras começam a lembrar **a partir de agora**. A primeira lembrança de uma peça dele é a primeira pergunta nova.
4. As Únicas que já existem tomam nome, e os ocupados saem do sorteio (a lista: `02_SO_O_MESTRE.md`, seções 2 e 3). As Lendárias da história ficam com a lenda que têm.
5. Uma notícia em Vale do Corvo: "na estrada do pinhal, o raio caiu num carreteiro molhado e matou o que ia ao lado; o de couro seco, no meio, não sentiu nada". É a pista de `salta`.
6. **A chegada:** semana 1, uma peça estranha na mão de outro e a notícia; depois, um efeito novo na bigorna dele quando forjar; a combinação, só o sinal, na primeira luta com o marco; a Única, o decreto e a guerra, por boato, até ele encontrar uma. Luta já aberta sem `S['var']` termina como começou.

## 13. O que a prova mede (`provas_reacoes.py`, até 60 s, `luta.duelos(..., var=True)`)
| o quê | meta |
|---|---|
| cada efeito de luta na `cena` dele, no molde de `provas.ef2` | fraco 0 a 5, normal 5 a 10, forte 10 a 20, apelão 20 a 40 pontos (folga 1). Fora da faixa: mexer em `n`; se nem assim, muda a força e a porta |
| estimativa de quem desenhou, a conferir | normais 6 a 9; Golpe Guardado 11, Dose 11, Cai por Você 12, Tocha 10 a 13; Conta Aberta 22, Sombra 20, Feitiço que Pensa 22 (no piso: há folga em `rodadas` e `dano`) |
| decreto no duelo de iguais, cada um | entre −3 e +5; nenhum torna uma luta sem fim |
| marca da Rara e da Única; dois novos na mesma pessoa, os 10 pares mais prováveis | até 2 pontos na luta; os pares não passam da soma em mais de 5 |
| cada reação, 2 contra 2, com e sem quem a arme | +2 a +10 contando a ação gasta para armar; aliado colado e molhado: `salta` tem de dar MENOS que não usar |
| cada combinação de luta, acesa contra os dois pais sem ela | na cena do gatilho +3 a +10 (pai forte: até +14); fora dela, zero ou negativo. Pais mais combinação nunca passam do teto de efeitos da categoria (contrato, seção 3) |
| cada estado | posto, lido, vencido no turno certo, tirado por cada coisa de `sai`, e **o troco medido no código**; `gelado` devolve o sangue e o veneno inteiros |
| freios | ninguém fica preso, cego, calado ou confuso mais de 3 dos primeiros 8 turnos (chefe: 1); reação até 20% (8% no chefe); nenhum laço em `_fere` → `feiticou` → `toca` |
| a resposta | para cada um dos 18 efeitos que agem na luta, uma luta em que a resposta escrita o anula (contador `S['conta'][chave]`) |
| o sorteio | sem matéria, a mesma escolha de antes com a mesma semente; com matéria, a tabela da seção 4 com 3 pontos de folga; nenhum acima de 35%; os dez nomes nunca têm dois donos, e quebrar solta |
| mundo sem o marco e luta sem `S['var']`; `var` ligado sem estado, toque nem par | iguais byte a byte (B0, B2, CO2) |
| frequência, 60 lutas do mundo de teste | reação em 25% a 50% das lutas com magia, fogo ou chuva; abaixo de 10% nas outras; combinação em menos de 1 em 8 |
| fora da luta | Mão Errada, até 4 unidades de nome por mês; Palavra de Peso não cria prata; o Enxerto nunca passa do teto de efeitos da peça; a virada, até 0,01 s |
| o save | `estado.aplica` aceita tudo o que `luta.volta` devolve; a luta salva e reaberta no meio de cada estado segue igual; a tela não diz a reação sem página |

**Provar primeiro, porque é o mais arriscado:** o `calado` que não se rende (o caminho de `_moral`), o `voa` retirado e devolvido, o `gelado` com luta que acaba no meio, a Sombra de Pé (não é um lutador em `S['L']`), a `fila` mexida pelo Compasso.

**Ficou para depois:** efeito próprio de besta e arco; peça que fala (núcleo, áreas 3 e 4); decreto ditado pelo jogador; efeito para anel, capa e bota (a área 6 escolhe daqui os que cabem); reação de `silêncio, sorte, vida` e `elo`; combinação de três efeitos; estado que dura depois da luta (molhado na estrada, frio); dar nome à combinação que se descobre primeiro e cobrar por ela (área 16); o par `chama` + `dominio` no foco (medir antes); `caderno.esquece` para o Come o Nome e um capítulo `efe` no lugar de `hab/efeito-CHAVE`, se o integrador quiser.
