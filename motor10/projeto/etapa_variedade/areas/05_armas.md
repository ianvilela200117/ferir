# 05 · ARMAS (o desenho final da área)
Módulo: `tabelas_armas_var.py` (todos os dicts daqui), `armas_var.py` (a conta, os ganchos, os comandos), `provas_armas_var.py`. Segredos: `05_SO_O_MESTRE.md`.
Ao todo: 12 jeitos de família, 8 tipos finos, 12 respostas, 4 olhares, 24 essências × 3 níveis (72 regras) e 24 marcas na ferida. **Todo número de força é META: nada foi rodado.** A prova mexe só nos campos `n`; a regra fica.

## 1. O que muda na mão do jogador
1. **Cada família faz uma coisa que nenhuma outra faz.** A mão nua toma, a adaga entra, o martelo abre a armadura, a alabarda fecha a passagem. "Qual eu levo?" passa a depender de com quem se vai e contra quem.
2. **Quem forja escolhe o tipo fino** (sabre, mangual, gola de ronda...). A família é a mesma, a encomenda casa igual, e a luta é outra. Um deles é arma e ferramenta.
3. **A essência dá à arma um desejo:** a de peso quer o homem no chão, a de sal quer curandeiro do outro lado, a de sangue quer que ele não possa parar. E a arma pode ser **calada**: vira só aço, sem poder e sem defeito.
4. **O inimigo olha a arma antes de bater.** O calejado responde, e a resposta custa a ele. Trocar de arma no meio, ou fingir um golpe, passa a valer.
5. **A arma assina.** Quem fez sabe onde ela quebra; quem lê a ferida sabe que essência matou, e pouca gente forja aquilo.

**As cinco perguntas.** (1) *Diferente:* quem bate primeiro no grupo, quem fica na frente, quando soltar o virote, quando calar, se quebra a couraça que queria levar inteira. (2) *Ruim:* todo jeito, tipo e essência tem defeito, resposta e uma cena em que não serve. (3) *Quem quer:* o campo `quer` de cada linha, e a arma de fama, cobiçada em plena luta. (4) *Combina e briga:* seção 8. (5) *História:* a besta na porta que pegou a pessoa errada; o soldado que não quis bater no ferreiro que o vestiu; o corpo na estrada com a ferida que só uma forja do vale faz.

## 2. As regras gerais
- **O jeito não é técnica.** Não ocupa vaga, não tem grau nem uso, não sai no catálogo. Vale para quem tem **mão 2 ou mais** (Iniciante) naquela família: jogador, companheiro, bandido, guarda. Com menos, a tela mostra o sinal e "a mão ainda não sabe: ?". Técnicas, Artes e gestos de hoje ficam como estão; nenhum jeito os repete (conferido: Riposta, Manter à Distância, Golpe de Quebra, Varrida, Guarda de Ponta, Empurrão, Passo de Lado, Virote que Joga).
- **Os três tipos:** `sempre` age sozinho · `modo` é uma ordem que não gasta ação e fica até mudar · `ação` gasta o que a tabela diz. O malho erguido e a corda esticada valem do FIM do turno em diante (`turnos_n` guarda em qual): o golpe que ainda couber nele é o de sempre.
- **Onde o número entra:** acerto e Defesa por `luta.fixo` (dentro do +8); o que aumenta dano, `luta.pilha` (dentro do +100% e do 7×); o que corta, `luta.dano`. Golpe fora da vez é `L.golpe(S, a, e, w, livre='...')`.
- **Medidas.** **G** = o dano do último golpe do dono que feriu nesta luta (antes dele, 8% do PV máximo do alvo), como na área 2. "Colado" = até 1 casa. "Fere" = dano maior que zero. "Acerta" = chegou, ainda que com 0. Dano sem golpe sai por `unica_luta._fere` ou `L._filete`; em chefe e bicho grande, até 8% do PV máximo dele por rodada, somado. O PV que a própria arma cobra do dono nunca o derruba: para em 1.
- **Ação a mais e a menos.** A mais: `f['_uni_mais']` soma 1, e o motor a põe no turno em curso; nunca em quem o começou sem fôlego. A menos (o tempo que cobra, a gola que se segura): `f['atordoado'] += 1` em `luta.turno`, no máximo 1 por turno, somadas todas as áreas (a conta da 2, seção 5). Ação que custa 2: `f['var_mais'] = 1` (pedido 2 da 8).
- **Memória:** `f['av']` (o jeito) e `f['av']['ess']` (a essência), JSON puro, sempre por `.get`. `ficha.peca` copia para `w`: `familia, tipo_fino, feito_por`. `f['ess']`, `w['ess']` e `w['ess_fala']` são de `essencias.poe_na_ficha` (6.4): daqui só se chama e se lê.
- **Teste fora do golpe:** `teste.rola`: 2d20 + bônus do atributo (+ a mão, se dita) contra o número.
- **Um ferro por corpo** (dentes, bico, azagaia, espinho, e o da área 8): o segundo fere e não fica.
- **Proteção não se multiplica.** Racha, bico, queima-roupa, sombra e a Perfura na mesma parte: vale a MENOR proteção que um deles sozinho daria, nunca o produto. A conta, com `ordem=90` no ponto (por último): `base` = `pc['rd'] × T.MATRIZ[golpe][material]`, metade no crítico; sai `min(a que chegou, max(T.NU, base/4, base × fator))`. Só a sombra de lei troca o `base/4` pelo `n3` dela. Parte nua: nada muda.

### 2.1 Quatro ordens que servem a todos (nenhuma é segredo)
| ordem | custo | o que faz |
|---|---|---|
| `sacar` | 1 ação | a reserva (`arma2`) vem à mão, a outra vai à cinta. O que o inimigo armou contra a primeira fica armado contra nada até o fim da rodada, e a segunda ele tem de reconhecer de novo |
| `livrar` | 1 ação | tira UMA coisa que a arma do outro deixou nele: a adaga dentro da guarda, os dentes, o bico, a azagaia, o espinho crescido, a gola. O que tira a mais está na linha de cada um |
| `laçar a arma` | 1 ação | amarra-a no pulso: ninguém a toma nem derruba, e ele também não larga nem saca outra até o fim da luta |
| `largar o escudo` · `apanhar o escudo` | nada · 1 ação | sem ele, a barba e a azagaia não têm o que segurar |

O robô usa as quatro. `soltar` (área 2) é para estados; `tomar` a coisa que não é arma (área 11) segue dela.

## 3. OS 12 JEITOS
```python
# robo: como o usa quem não é o jogador · n: o que a prova pode mexer · cena: onde se mede
JEITO = {
'punho': dict(nome='a Mão que Toma', tipo='ação', ordem='tomar a arma de NOME | tomar o frasco de NOME', sinal='ele olha o cinto do outro, e não o rosto',
  faz='1 ação e 1 de fôlego, em inimigo colado que esteja no chão, tonto, preso, sem fôlego, ou que errou na sua guarda (`novas.esta`): um golpe de mão nua com o acerto de sempre e SEM dano. Acertou, a coisa sai dele. A arma cai 2 casas atrás de quem a tomou, e o dono vai lá buscá-la; o frasco ou a dose passa para a mão de quem tomou. Uma vez por inimigo por luta. De mãos nuas, ou com arma de uma mão e sem escudo (aí -4)',
  ruim='braço sem escudo o tempo todo, para um momento só; quem erra a mão leva um golpe livre, se o outro tem reação', resposta='laçar a arma. Bicho não tem o que tomar', quer='ladrão; guarda que precisa do homem vivo; taverneiro',
  robo='o ladrão toma o frasco de quem vai beber; o guarda, a arma de quem está no chão', n=dict(casas=2, pena=-4), cena='duelo contra malho sem reserva'),
'adaga': dict(nome='Dentro da Guarda', tipo='sempre', ordem=None, sinal='ele não para na distância certa: continua',
  faz='o golpe de adaga que fere alguém colado deixa o dono DENTRO da guarda dele. Enquanto dura, aquele inimigo o golpeia com -4 se a arma é pesada, de haste ou de duas mãos, e com -2 se é média (bicho grande: -2)',
  ruim='quem está dentro de um está de costas para o resto: todo OUTRO inimigo colado o golpeia com +3', resposta='`livrar`: a adaga só volta a entrar no turno seguinte do dono. Acaba também se alguém muda de casa, cai, ou o dono fere outro', quer='assassino; e a mulher que anda sozinha na estrada',
  robo='escolhe quem leva a arma maior, se está sem aliado colado', n=dict(pesada=-4, media=-2, outros=3), cena='duelo contra malho; e um contra três'),
'espada': dict(nome='As Três Bocas', tipo='modo', ordem='empunhar corte | ponta | pomo (uma troca por turno)', sinal='a outra mão desce e segura a própria lâmina',
  faz='escolhe com que parte da espada bate. CORTE, o de sempre. PONTA, com a mão na lâmina: conta como golpe de ponta (acha o elo da malha). POMO, virada ao contrário: conta como impacto (amassa a placa), com 7/10 do dano',
  ruim='na ponta e no pomo, -3 na Defesa e o escudo não apara até o próximo turno dele; o pomo gasta 1 de durabilidade por golpe que acerta. Contra couro, trocar só perde', resposta='bater enquanto a mão está na lâmina; vestir couro; armadura misturada', quer='quem só pode ter uma arma: viajante, filho segundo',
  robo='mão 4: ponta contra tronco de malha, pomo contra tronco de placa; nunca com menos de um terço do PV', n=dict(defesa=-3, pomo=.70), cena='duelo contra malha, e contra placa'),
'maça': dict(nome='Bate Cansada', tipo='modo', ordem='teimar | respirar', sinal='o braço cai, e bate mesmo assim',
  faz='sem fôlego e com o braço ferido, o acerto da maça não cai. Teimando, o golpe sai mesmo sem fôlego: cada ponto que falta custa 2% do PV máximo, em vez de parar para respirar',
  ruim='a Defesa de quem está sem fôlego cai igual (-4); três golpes assim, e acaba a luta com +1 de cansaço', resposta='não disputar o fim: recuar duas casas e deixar que ele pague sozinho', quer='guarda velho, sacerdote, quem veste placa pesada demais',
  robo='teima quando o inimigo está abaixo de metade do PV; nunca com menos de um quarto do próprio', n=dict(pv=.02), cena='duelo longo, os dois de placa'),
'machado': dict(nome='a Barba do Machado', tipo='sempre', ordem=None, sinal='o golpe parou no escudo, e o machado não voltou',
  faz='golpe de machado APARADO não se perde: a barba prende na borda do escudo ou na arma, e puxa. Até o fim da rodada, a guarda dele não conta contra ninguém (sai da Defesa o que ela dava, até 8). O machado abre; quem vem depois entra',
  ruim='o machado ficou preso ali: até o fim do turno, o dono golpeia qualquer outro com -4. Contra quem não apara, não faz nada', resposta='largar o escudo; ou lutar sem aparar', quer='quem luta em grupo contra parede de escudos; orc',
  robo='bate primeiro no homem de escudo, e os dele batem no mesmo', n=dict(teto=8), cena='3 contra 3 com escudos, o machado agindo antes'),
'martelo': dict(nome='Malhar a Peça', tipo='modo', ordem='malhar o escudo | a arma | o elmo | o peito | os braços | as pernas [em NOME] · malhar nada', sinal='ele olha para a fivela, não para o homem',
  faz='o golpe é na peça: o homem leva metade do dano, e a peça escolhida perde 15% da durabilidade máxima (nunca abaixo de 1). PRIMEIRA vez: a armadura racha ali (`reacoes.racha`, até o fim da rodada seguinte); o escudo conta metade pelo mesmo prazo; a arma golpeia com -2 até o fim da luta. SEGUNDA vez na mesma peça: a racha fica até o fim da luta; o escudo não conta mais; a arma cai da mão. Da terceira em diante, só gasta. Casca de bicho: só a primeira, uma vez por luta. PEÇA FEITA PELA MÃO DE QUEM MALHA (`feito_por`): a primeira já vale pela segunda',
  ruim='o que ele abre, ele não leva inteiro; e são dois golpes sem matar ninguém', resposta='couro não racha: cede e volta. Derrubá-lo antes da segunda; pôr outro corpo na frente do malhado', quer='o quebrador de linha; o credor que quer o homem vivo e sem armadura',
  robo='mão 4, contra armadura de categoria maior que o martelo, se há aliado para aproveitar', n=dict(dano=.5, dur=.15, arma=-2), cena='duelo contra placa uma categoria acima; três contra o chefe'),
'lança': dict(nome='Por Cima do Ombro', tipo='sempre', ordem=None, sinal='ele procura um ombro amigo antes de procurar o inimigo',
  faz='com um ALIADO de pé entre a lança e o alvo, ele não atrapalha (devolve o -2), e quem a lança fere assim não contorna nem passa pelo da frente até o fim da rodada seguinte. Se o da frente cai com o culpado ao alcance, a lança bate nele na hora, sem gastar a reação (uma vez por rodada)',
  ruim='caiu o da frente, o lanceiro fica aberto (-4 na Defesa) até o próximo turno dele. Sozinha, é uma vara comprida', resposta='derrubar ou empurrar o da frente; vir por trás; atirar no lanceiro', quer='milícia de vila; quem tem um amigo de escudo',
  robo='fica uma casa atrás de quem tem escudo; se ele anda, anda junto', n=dict(aberto=-4), cena='2 contra 2, escudo na frente'),
'montante': dict(nome='Ninguém Cerca', tipo='sempre', ordem=None, sinal='a lâmina não para, e o vento dela chega antes',
  faz='no turno em que golpeou, e até o próximo dele, o segundo e o terceiro que o atacam não ganham nada por ele estar cercado (devolve o flanco de até 2 homens; com o som da veste, 6, vale o maior)',
  ruim='o giro não escolhe: aliado na MESMA casa golpeia com -2. No corredor de largura 2 ou menos não há giro, e o acerto do dono cai 2. Turno sem golpear, está cercado como qualquer um', resposta='levá-lo para lugar apertado; fazê-lo parar (preso, tonto, sem fôlego); um só, bom, em vez de quatro', quer='guarda-costas de rico; mercenário que cobra dobrado',
  robo='afasta-se dos seus e vai para onde há mais inimigos colados', n=dict(homens=2, aliado=-2, aperto=-2), cena='um contra quatro mais fracos'),
'alabarda': dict(nome='a Cancela', tipo='sempre', ordem=None, sinal='ela finca o pé e deita a haste atravessada',
  faz='quem não mudou de casa desde o turno passado, de pé e com reação, fecha o caminho: inimigo nenhum, a não ser voando, contorna nem passa pela casa dele, haja quantos houver; e quem SAI do alcance da haste (de 2 casas para 3), para qualquer lado, leva o golpe dela, gastando a reação',
  ruim='andou, abriu: a cancela só fecha no turno seguinte. Colado nela, a haste atrapalha (-2)', resposta='entrar colado e ficar; empurrar o alabardeiro; voar; gastar a reação dele com o mais resistente e passar os outros', quer='guarda de ponte e de portão; quem defende um mago',
  robo='não sai do lugar enquanto há alguém atrás dele', n=dict(alcance=2), cena='defender o mago atrás; arqueiro que recua'),
'malho': dict(nome='o Malho Erguido', tipo='ação', ordem='erguer o malho [em ALVO]', sinal='sobe por cima da cabeça, e fica',
  faz='1 ação e 1 de fôlego: o malho sobe, todos veem, e só cai no PRÓXIMO turno do dono, no primeiro golpe. Esse golpe não se apara (a guarda do alvo não conta), fere +60% e, se tira PV, joga o alvo 1 casa (a lei do `_move`)',
  ruim='com ele no alto, -3 na Defesa. Golpe que tire 10% do PV máximo o derruba dos braços: perdeu a ação e o fôlego. Ninguém ao alcance quando ele cai: racha o chão, mais 1 de fôlego. Ordem que não seja atacar baixa o malho e perde tudo', resposta='sair de perto (a ação dele pela sua); feri-lo antes; pô-lo no chão', quer='ogro, gigante, chefe; e o anão que não gosta de aparar',
  robo='ergue em quem não pode recuar (preso, no chão, encurralado); a mesa avisa "o malho dele está no alto"', n=dict(pilha=.60, defesa=-3, quebra=.10), cena='duelo contra escudo'),
'arco': dict(nome='a Corda Esticada', tipo='ação', ordem='esticar em NOME se lança | se anda', sinal='a flecha está na corda, e não sai',
  faz='1 ação e 1 de fôlego: em vez de atirar, espera UMA coisa de UM inimigo até o próximo turno. SE LANÇA: a flecha sai antes do feitiço; se tira 8% do PV máximo, o feitiço não sai (a ação dele vai, a Mana fica). SE ANDA: ela o pega no primeiro passo; se fere, ele para ali',
  ruim='ele fez outra coisa: a flecha volta à aljava, e foi-se a ação e o fôlego', resposta='ver a corda e fazer o contrário; alguém no caminho; neblina; lançar de onde ele não vê', quer='caçador de mago; guarda de muralha',
  robo='com mago do outro lado, se lança; na muralha, se anda. A mesa mostra em QUEM ela está apontada, não o que espera', n=dict(pv=.08), cena='arco contra mago; arco contra a espada que chega'),
'besta': dict(nome='À Queima-Roupa', tipo='modo', ordem='gatilho preso | gatilho solto · carregar a besta de NOME', sinal='ele tem o virote pronto, e deixa você chegar',
  faz='CARREGADA, atira também em quem está colado (nenhuma outra arma de tiro o faz) e, a 1 casa ou menos, a proteção conta metade. Gatilho preso: não atira até alguém colar. Quem está colado no besteiro, de mão livre, pode carregá-la por ele (1 ação do ajudante)',
  ruim='um virote só. Com inimigo colado, recarregar custa 2 ações; descarregada, ele luta com a faca que tiver. Guardar é não atirar em quem está longe', resposta='mandar primeiro o de escudo mais grosso, para gastá-lo; ficar longe; bater no ajudante', quer='bandido que ameaça sem querer matar; mercador medroso',
  robo='guarda o virote para o que vem de placa; o bandido o encosta em quem leva a carga e manda parar (a fala é da 11)', n=dict(protecao=.5, recarga=2), cena='besta contra espada que chega'),
}
```
**Os pares que alguém trocaria.** O machado tira a guarda para os OUTROS, e só quando falha; o malho a ignora para si e avisa um turno antes. O martelo quebra a peça pelo resto da luta; o machado a puxa por uma rodada. A alabarda fecha a passagem sozinha e parada; a lança só vive atrás de alguém. O arco interrompe de longe; a besta espera de perto. O montante não é cercado; a alabarda não deixa passar. O **cajado** é foco (6 e 7) e já tem o gesto dele.

## 4. OS 8 TIPOS FINOS
Campo da peça `tipo_fino` (ausente = o feitio comum), escrito em `obra.nasce`. Mão, técnicas, preço, requisito e encomenda são os da família. **O tipo fino troca o jeito da família pelo dele**, menos onde diz. Abre-se com `forjar arma espada Rara tipo=sabre`: 1 bloco a mais e a matéria de `mais`. Sem a página, a tela diz "um feitio que você viu e não sabe: ?" e recusa antes de gastar.
```python
TIPO = {
'quebra-lâmina': dict(nome='quebra-lâmina', familia='adaga', golpe='ponta', perde=True, mais={'metal': 1}, sinal='uma faca com dentes de pente num dos lados',
  faz='ela APARA (o bônus da categoria mais 2, como a espada). A arma de UMA mão, de corte ou ponta, que ela aparou fica presa nos dentes: o inimigo gasta 1 ação em `livrar`, ou a larga. Uma vez por rodada, 3 por luta',
  ruim='fere 1/4 menos; aparar arma pesada ou de duas mãos não prende, e custa 2 de durabilidade', resposta='impacto, dente e garra; arma grande; largar e sacar a outra', quer='duelista; filho de casa rica; nos portos das Marés é o que se usa na cinta', n=dict(dano=.75, luta=3), cena='duelo contra espada'),
'sabre': dict(nome='sabre', familia='espada', golpe='corte', perde=True, mais={}, sinal='uma espada que alguém entortou de propósito',
  faz='CORTA E PASSA (ordem `atravessar` ou `não atravessar`): se o dono andou ao menos 1 casa no turno e o golpe fere, ele atravessa e fica do outro lado do alvo, sem golpe livre. O que ficou no meio de dois conta como cercado para o próximo golpe de um aliado, mesmo que ninguém o tenha batido ainda',
  ruim='do outro lado ele está sozinho no meio deles; parado, é uma espada que não estoca; e não apara arma pesada', resposta='corredor, lama, alguém fincado, a Cancela; dois homens na mesma casa', quer='mensageiro, batedor, gente de cavalo do leste', n=dict(aparo_pesada=0), cena='3 contra 3 com mago atrás'),
'mangual': dict(nome='mangual', familia='maça', golpe='impacto', perde=True, mais={'metal': 1}, sinal='ouve-se a corrente antes do homem',
  faz='a bola DÁ A VOLTA: o escudo não conta contra ela, nem para aparar nem na Defesa (a arma que apara, conta)',
  ruim='quem erra por 8 ou mais, ou tira dois 1, acerta o próprio lado: metade de um golpe seu no aliado colado mais perto ou, sem nenhum, nele mesmo. No corredor de largura 2, -4. E faz barulho: não serve a emboscada', resposta='brigar em lugar apertado; colar nos aliados dele; largar o escudo e lutar com arma na mão', quer='orc e bandido de estrada; a guarda o recolhe em dia de feira', n=dict(erro=8, volta=.5), cena='duelo contra espada e escudo'),
'bico-de-corvo': dict(nome='bico de corvo', familia='martelo', golpe='ponta', perde=True, mais={'metal': 1}, sinal='um martelo com um bico do outro lado, curvo para baixo',
  faz='contra malha, placa e carapaça a proteção conta METADE. Se fere através de metal ou casca, o bico FICA: o alvo golpeia com -2 enquanto o tem (`livrar` tira, e abre um filete de 1/5 do golpe por 2 rodadas)',
  ruim='para bater de novo com ele, o dono gasta 1 ação puxando; ou o deixa lá e saca outra. Contra couro é um martelo pior: não fura mais e não fica', resposta='couro; recuar com o bico dentro: o martelo vai junto, e o dono fica sem ele', quer='Grundar, que o faz melhor; quem caça cavaleiro', n=dict(protecao=.5, pena=-2), cena='duelo contra placa'),
'azagaia': dict(nome='azagaia', familia='lança', golpe='ponta', perde=True, mais={}, sinal='curta demais para lança, comprida demais para flecha',
  faz='`arremessar em NOME`: 1 ação, de 2 a 5 casas, com o acerto da mão de lança (golpe de perto no código, `distancia=False`: por isso se apara, e conta no cerco). APARADA pelo escudo, crava nele: o escudo não conta até ele livrar-se dela ou largá-lo. FERIU, fica na carne: `lento`, renovado a cada turno dele, até `livrar`, que abre um filete de 1/5 do golpe por 3 rodadas. A arma fica onde o alvo está',
  ruim='na mão, alcance 1 e não 2; jogada, ele luta com o que tem na cinta, e o inimigo pode jogá-la de volta', resposta='a 1 casa ou a 6 ela não voa; escudo velho, que se larga', quer='homem-lagarto e gente do brejo; caçador que quer o couro da frente inteiro', n=dict(de=2, ate=5), cena='começo longe contra espada e escudo'),
'gola-de-ronda': dict(nome='gola de ronda', familia='alabarda', golpe='impacto', perde=True, mais={'metal': 1}, sinal='uma argola aberta, com espinhos por dentro, na ponta de uma vara',
  faz='não é para matar. Acertou alguém do tamanho do dono ou menor: 1/3 do dano, e `preso` por até 2 turnos (modo ferro; o corpo aprende, área 2) enquanto o dono gastar 1 ação por turno segurando (`largar NOME` solta). Preso assim e abaixo de metade do PV, testa a moral como quem está cercado, e pode se render; quem ela leva a zero cai vivo e firme, sempre',
  ruim='as duas mãos num homem só: qualquer outro bate à vontade', resposta='`livrar`, só para quem tem mais Força que o dono; um amigo com `soltar NOME`; ferir quem segura em 10% do PV; ser maior; não estar sozinho', quer='toda guarda de cidade; cobrador; Orvália, que não gosta de sangue de lançador; e quem caça gente', n=dict(dano=1/3, turnos=2), cena='dois guardas contra um mais forte, vivo'),
'besta-de-soleira': dict(nome='besta de soleira', familia='besta', golpe='ponta', perde=True, mais={'madeira': 1}, sinal='uma besta sem coronha, com um gancho para o cordão',
  faz='ARMA-SE NUMA CASA: `armar na casa N` (2 ações, até 1 casa do dono): o PRIMEIRO que pisa ali, de qualquer lado, leva o virote com +6. Fora da luta, `armas_var.py arma IID porta|acampamento|cela` (1 bloco) a deixa armada por uma noite: quem entra sem avisar leva o tiro antes de tudo, e todos acordam',
  ruim='na mão, fere 1/5 menos. E ela não conhece ninguém: em cada noite armada em casa, 1 em 40 (`estado.sorte(E, "armas_var|soleira|IID|DIA")`), quem abre a porta é gente sem culpa (menino, freguês, vizinha), e o ferido, a fama e a lei são dele', resposta='tocha acesa e olho no chão (Percepção contra 14 + 3 × categoria); jogar um tronco; a janela', quer='quem dorme sozinho com prata; e o ladrão, para a porta por onde ele mesmo sai', n=dict(acerto=6, dano=.8, noite=40), cena='segurar uma porta'),
'martelo-de-dois-oficios': dict(nome='martelo de dois ofícios', familia='martelo', golpe='impacto', perde=False, mais={'madeira': 1}, sinal='um martelo de forja com o cabo comprido demais',
  faz='é arma E ferramenta. Na luta, malha a peça. Na bancada, conta como martelo de forja de uma categoria abaixo, sem efeito nenhum, se não houver melhor à mão. Na porta da cidade, na mesa do senhor e na revista, é ferramenta: não se deposita, a não ser que o guarda de mão 4 o reconheça',
  ruim='fere 15% menos. E a boca que bateu em elmo marca a obra: depois de luta em que acertou alguém, a próxima obra feita com ele leva -2 na TÉCNICA, até `armas_var.py aplaina IID` (1 bloco)', resposta='o guarda calejado olha a boca do martelo, não o cabo', quer='ferreiro de caravana, amolador, espião com ofício', n=dict(dano=.85, obra=-2), cena='a mesma do martelo; fora: a porta da cidade'),
}
```
- **O couro que sobra.** O pomo, a gola e o martelo batem de impacto: na área 3, dão o couro inteiro. Azagaia e bico, de ponta.
- **O voto da lâmina** olha o `golpe` do TIPO: o bico de corvo, que é martelo, fere o voto. A tela avisa antes de forjar e antes de empunhar. A espada é espada, mesmo de pomo.
- **O freguês.** (NÃO FEITO nesta etapa: a função que existia sem quem a chamasse saiu do código; ver regras/05_armas.md.) A encomenda pede a família e aceita o tipo fino, mas `serve_a(p)` diz se lhe serve (guarda: gola; mensageiro: sabre; quem dorme com prata: soleira). Serve: entra em uso e volta em feito. Não serve: em 28 dias está numa prateleira, com o nome de quem a fez.

## 5. O QUE O INIMIGO FAZ AO RECONHECER A ARMA
### 5.1 `reconhece(S, f, a) → 0..3` (função pura, sem dado)
| grau | quem | o que muda |
|---|---|---|
| 0 | bicho; gente de mão 0; quem está cego, confuso ou no escuro sem luz | vai como sempre |
| 1 a família | mão 2 na arma dele; quem já viu o jeito acontecer nesta luta; bicho de instinto 4 ferido duas vezes por ela | não faz o pior erro |
| 2 o tipo e o sinal | mão 4; lê também o SINAL da essência | usa a resposta, uma vez a cada 2 rodadas |
| 3 o jeito inteiro | mão 6; mão 4 na mesma família; o desafeto que traz lição dela | usa a resposta antes de sofrer, e avisa os dele (os colados sobem um grau até o fim da luta) |

A arma sacada no meio começa em 0 para todos, menos para o grau 3. Arma calada não mostra sinal a ninguém.
### 5.2 O que ele faz, e quanto lhe custa
```python
# (o que NÃO faz a partir do grau 1, o que FAZ a partir do grau 2, o que lhe custa, a frase de luta.ato: singular e plural, com {a} = o dono da arma)
CONTRA = {
'punho':    ('não toma fôlego colado nele', 'laça a arma no pulso', '1 ação; não saca mais', ('amarra a arma no pulso: conhece a mão de {a}', 'amarram as armas no pulso')),
'adaga':    ('não o deixa colar sem ter um aliado ao lado', 'livra-se de quem entrou', '1 ação', ('vai tirar {a} de dentro da guarda', 'vão tirar {a} de cima dele')),
'espada':   ('não confia na placa: sabe que o pomo vem', 'mão na lâmina: ataca de postura agressiva', '-2 na própria Defesa', ('vê a mão na lâmina de {a}, e vai para cima', 'veem a mão na lâmina de {a}, e vão para cima')),
'maça':     ('não disputa fôlego', 'com {a} sem fôlego, recua uma casa e espera', 'o turno, e o chão que perde', ('recua, e deixa {a} se gastar', 'recuam, e deixam {a} se gastar')),
'machado':  ('não põe o escudo na frente dos outros', 'puxado o escudo, larga-o', 'fica sem ele até apanhar (1 ação)', ('solta o escudo preso no machado de {a}', 'soltam os escudos')),
'martelo':  ('não deixa o de placa sozinho com ele', 'todos os que alcançam batem em quem malha, até a peça estar salva', 'largam o alvo que tinham', ('vai em {a}, antes que ele abra a peça', 'vão em {a}, antes que ele abra a peça')),
'lança':    ('não corre para o lanceiro', 'bate no que está na FRENTE dele', 'bate no mais duro', ('quer derrubar quem cobre {a}', 'querem derrubar quem cobre {a}')),
'montante': ('não entra em três onde cabem dois', 'segura a distância e espera quem atira', 'uma rodada parado', ('não entra na roda de {a}', 'não entram na roda de {a}')),
'alabarda': ('não tenta passar correndo', 'manda o mais resistente levar o golpe, e os outros passam atrás', 'o golpe da haste no mandado', ('vai gastar a haste de {a}', 'vão gastar a haste de {a}')),
'malho':    ('não fica encostado na parede', 'malho no alto: sai uma casa; se não pode sair e a conta diz que tira 10%, bate', '1 ação', ('sai de baixo do malho de {a}', 'saem de baixo do malho de {a}')),
'arco':     ('não lança na mira', 'faz o contrário do que a corda pede, ou põe alguém no caminho', 'a jogada que queria', ('não se mexe: a flecha de {a} está nele', 'não se mexem: a flecha de {a} está neles')),
'besta':    ('não cola primeiro, se há outro', 'manda na frente o escudo mais grosso', 'uma rodada', ('empurra outro na frente do virote de {a}', 'empurram outro na frente do virote de {a}')),
}
```
O tipo fino usa a `resposta` dele no lugar desta. **O sinal da essência** (grau 2): ele usa a linha dela na tabela `RESPOSTA` da área 1, se tem com que. Sem ter: contra fogo, veneno, sangue e podridão, o ferido troca de lugar com um inteiro; contra raio e som, os de placa se afastam uns dos outros; contra silêncio e vazio, o mago lança antes, e o melhor. As outras ele aprende apanhando.
**Como o jogador vê:** sempre a frase, ANTES de acontecer. É assim que ele descobre a resposta à própria arma, e pode enganar: erguer o malho só para o homem gastar a ação saindo é jogada. A resposta também é dele: contra a arma do outro, a tela lhe oferece `livrar`, `laçar`, `largar`.
### 5.3 A arma com nome: `S['av_olha'][NOME]`
Só para arma com 3 feitos ou mais (`mundo.oculto.lamina`), com título, Única ou acima; só em quem mora onde a notícia chegou (`nome_lamina.chegou`; bando de estrada, 1 em 2 por `sorte_fixa`). Decide-se em `luta.cenario`; um por pessoa.
| olhar | quem | o que faz | o que custa ao dono |
|---|---|---|---|
| medo | nível menor e coragem abaixo de 0 | `medo_fontes['armas_var'] = 16 + 2 × categoria`, na 1ª rodada | os que fogem contam onde ela está |
| cobiça | chefe de bando, mercenário, rival, com arma pior | escolhe o dono como alvo (`cacado`, se vazio) e tenta tomá-la antes de matar; ganhando o campo, é a primeira coisa que levam | é ele que todos querem |
| respeito | guarda, duelista, mão 6 | não ataca o dono enquanto houver outro; se só resta ele, oferece duelo ou rendição com honra (11) | recusar corre |
| a mão | gente (não bandido de profissão) que veste ou empunha obra de quem está à sua frente, ou o conhece de opinião 2 ou mais | perde a primeira ação olhando a fivela; pedir-lhe que pare vale +4 | matá-lo com a sua malha no corpo anda: opinião −3 nos fregueses daquele lugar |

**Obra sua na mão do inimigo:** a linha dele no quadro diz tudo dela ("a espada é sua: 11 de 30, trinca perto da guarda"), e Malhar a Peça vale pela segunda. **Uma peça, uma martelada por luta:** Malhar, a costura (16) e Eu Sei Onde Quebra (8) dividem um uso só. A primeira que ACERTA fecha as outras duas naquela peça (`S['martelada'][IID] = 'malhar'|'costura'|'onde'`, anotado na volta em `peca/IID.usou`, sem barrar a luta seguinte). Os golpes de Malhar na mesma peça, de qualquer mão, são o mesmo uso.

## 6. AS 24 ESSÊNCIAS NA ARMA
### 6.1 As leis
1. **Só o golpe do dono, no turno dele.** Golpe livre, segundo golpe e contragolpe não disparam nada, salvo onde a regra diz. A flecha da Corda e o golpe do malho erguido são golpe do dono, e falam; o tiro da soleira, não.
2. **Um golpe põe um estado só** (área 2). Com duas essências de matéria na arma (liga, segundo poder) fala a de nível maior; no empate, a do corpo. A outra só `toca` (pode reagir e quebrar). **A essência que vem do NÚCLEO também só toca:** o poder dele é o ligado e o ativo da área 3; sem isto a peça passava do teto. Por isso há dois campos: `w['ess'] = [(e, n)]` (tudo o que toca, já cortado pelo corpo) e `w['ess_fala'] = (e, n)` ou None (a que esta tabela usa, nunca a do núcleo). `casa-oposta` (área 1): só a cara da rodada fala e toca, o corpo na ímpar e a alma na par. Núcleo oposto à matéria, se o dono escolheu o núcleo (área 4): esta tabela se cala. **A voz de fora** (bainha, flecha de nome): antes de ler `w`, pergunta-se `forja_alta.fala_do_golpe(S, f, w)` (4; sem ela, `try/import` que cala). Devolveu `(ess, n)`: naquele golpe este par toma o lugar de `ess_fala` e de `ess`; None, vale o de sempre. A 4 gasta a bainha no `luta.golpeou` dela, que corre antes do daqui: por isso se pergunta em `luta.protecao`, e a resposta fica em `S['gv']['fora']`.
3. **Reagiu, não repete.** Se `reacoes.toca` gastou a essência neste golpe, a regra daqui se cala neste golpe: a reação já foi o prêmio.
4. **A `RESPOSTA` cala o poder** (`reacoes.calada(S, dono, ess, 'arma', alvo)`, antes de cada regra, com o alvo como está naquele instante: em `luta.golpeou`, já com a ferida deste golpe). `elementos.surdo` na casa do dono cala igual. A tela diz a frase curta uma vez por alvo ("água apaga"). O defeito continua.
5. **UM NÍVEL POR VEZ** (o contrato: o de cima toma o lugar do de baixo). A arma fala no mais alto que tem. Onde a regra diz "como na voz", a lei carrega aquilo porque sem isso não teria o que dizer. **Só quando o nível de cima NÃO PODE MAIS falar — a conta da luta acabou, espera a cadência, ou aquele corpo já aprendeu — fala o de baixo no lugar dele.** Guardar a lei cala a voz: é a conta de quem tem uma Lendária na mão.
6. **BAIXAR, CALAR, ACORDAR.** De graça antes da 1ª rodada; depois, 1 ação cada. `baixar a voz`: a arma fala um nível abaixo (o mesmo verbo da veste, área 6). `calar a arma`: some o poder, o defeito e o sinal; ninguém a reconhece; ela deixa de contar nas três vozes e na briga do corpo, e **a que dormia pode acordar** (refaz-se a conta, 6.4). A baixada não a refaz: só fala `n - 1`, e a de nível 1 não se baixa. `acordar a arma`: volta inteira, e o primeiro golpe tem +2, uma vez por luta. Arma de nível 3 não se cala com o dono abaixo de metade do PV: na hora do medo, é ela que manda.
7. **Chamar** é a ordem da área 2: `chamar ESSÊNCIA [em ALVO]`.
8. **Números por categoria:** `n1=(Incomum, Rara)`, `n2=(Épica, Única)`, `n3=(Lendária, Mítica, Primordial)`; um valor só vale para todas.
9. **O defeito da matéria com nome toma o lugar do genérico** (área 1). O `defeito` daqui é o genérico: núcleo e alma do casamento; peça `dada` (área 3) não o tem. No coro daquela essência ele se cala, porque quem cobra é a 6, uma vez por pessoa: aqui nada dobra. Liga com virtude na arma (bronze-tardio, aço-de-neblina, aço-anzol, aço-de-trégua, amieiro-de-parteira) usa a virtude, e a linha daqui dorme.
10. **Arco e besta:** tudo medido do alvo. `terra` e `espinho` só falam a 1 casa: no arco, nunca, e a tela o diz antes de forjar. `vento` 2: o tiro não conta gente nem cobertura no caminho. `passagem` 2: o tiro sai de uma casa vazia a até 2 do dono.
### 6.2 A tabela
`lei`: `sempre` · `luta` (n3 vezes por luta) · `cada` (uma vez a cada n3 rodadas) · `uma` (uma vez por luta; o n3 é outro número). `pts`: a meta em pontos na `cena`, já com o defeito, para (Incomum, Rara), (Épica, Única), (Lendária, Mítica, Primordial); teto 3, 5, 9, 11, 15, 20, 24. `marca`: o que fica na ferida (7.2).
```python
ARMA_ESS = {
'fogo': dict(f1='quem fere, queima: filete de n1 de G por 2 rodadas; não soma, renova', n1=(.12,.15), f2='idem com n2; e uma vez por rodada metade do filete pula para um inimigo colado no alvo', n2=(.20,.24),
  f3='idem com n3 por 3 rodadas, soma até 2; e a casa onde alguém CAI fica acesa 2 rodadas: quem entra ou termina ali leva 5% do PV máximo, seja de quem for', n3=(.25,.30,.35), lei='sempre', defeito='no escuro você é a tocha: ninguém tem pena para acertar você', cena='3x3 colados', pts=((3,4),(8,9),(14,18,22)),
  robo='procura o bando apertado; não insiste no molhado', quer='ferreiros, o culto da brasa; nenhum dono de celeiro', marca='a borda preta e seca, sem sangue'),
'gelo': dict(f1='quem fere deixa `lento` 1 turno; cada alvo, uma vez a cada n1 rodadas', n1=(3,2), f2='o segundo golpe seu que fere o MESMO alvo, nesta rodada ou na seguinte, o deixa `preso` n2 turnos (modo gelo)', n2=2,
  f3='prende como na voz; e o preso no gelo que leva impacto, de QUALQUER um, trinca: `racha` naquela parte por n3 rodadas', n3=(2,3,3), lei='sempre', defeito='o metal frio é frágil: aparar ou ser aparado gasta o dobro da durabilidade', cena='2x2 com malho aliado', pts=((2,4),(7,9),(13,17,20)),
  robo='insiste no mesmo alvo e grita para o do malho', quer='caçador de pele e carniceiro', marca='a carne branca, que não inchou'),
'raio': dict(f1='o crítico salta: n1 de G no inimigo a 1 casa do alvo (prefere metal ou molhado)', n1=(.30,.40), f2='todo golpe que fere salta n2 de G, uma vez por rodada, se alguém a 1 casa do alvo veste metal ou está `encharcado`. Alguém: o seu também', n2=(.20,.25),
  f3='salta como na voz, com n3; e quem leva o golpe larga a arma de metal da mão, uma vez por luta cada um (chefe: só no crítico; apanhar custa 1 ação)', n3=(.30,.35,.40), lei='sempre', defeito='feitiço de raio dói 25% a mais em você; sob temporal, o raio do céu escolhe você primeiro', cena='3x3 de malha', pts=((2,4),(8,10),(14,18,22)),
  robo='bate em quem está ao lado do capitão', quer='capitão que enfrenta linha de placa', marca='um risco em galho, da ferida até o metal mais perto'),
'terra': dict(f1='o primeiro golpe do turno que fere empurra n1 casa, e quem empurrou escolhe para onde (nunca para mais perto)', n1=1, f2='empurra igual; e empurrado contra parede, coisa ou gente, vão ao chão os que se bateram', n2=1,
  f3='`chamar terra`: 1 ação: bate no chão, e todo mundo colado, os seus também, testa a queda (`L._carga` de perna)', n3=(3,3,2), lei='cada', defeito='pesa de ficar: você não salta, e a fuga leva -6 (`f["sola"]`, que só `leitura.fuga` soma)', cena='corredor ou beira', pts=((2,3),(7,9),(13,16,20)),
  robo='só chama com dois inimigos colados e nenhum dos seus', quer='guarda de portão e de ponte', marca='o osso quebrado longe de onde bateu'),
'vento': dict(f1='depois de ferir você pode recuar 1 casa sem golpe livre, n1 vez por turno', n1=1, f2='corta 1 casa mais longe, sem a pena de haste; no golpe a essa distância, +n2 de acerto', n2=(1,2), f3='quem erra você de perto leva um golpe seu na hora, n3 por rodada (golpe `extra`: não dispara essência nem chama outro)', n3=(1,1,2), lei='sempre',
  defeito='leve demais para segurar: apara com -2, e empurrão em você anda 1 casa a mais', cena='duelo contra arma de alcance 1', pts=((2,4),(7,9),(13,17,22)), robo='fere e sai; não se deixa cercar', quer='duelista, mensageiro', marca='corte fino, mais fundo do que devia'),
'peso': dict(f1='contra quem apara (escudo ou arma), +n1 de acerto: a guarda conta menos', n1=(1,2), f2='todo golpe seu que chega ou é aparado gasta +n2 da durabilidade do aço dele', n2=(2,3), f3='quem está no chão e você fere não se levanta no próximo turno; de pé, fica `pesado` n3 turno', n3=(1,1,2), lei='sempre',
  defeito='começa a luta com 1 de fôlego a menos', cena='contra escudo, 6 rodadas ou mais', pts=((3,5),(6,8),(13,17,20)), robo='bate em escudo sem pena: quer a peça, não o homem', quer='quem enfrenta cavaleiro; o saqueador não: ela estraga o despojo', marca='a armadura funda para dentro, e o homem inteiro'),
'água': dict(f1='quem fere deixa `encharcado` n1 turnos', n1=(2,3), f2='o golpe que ele apara escorre: passam n2 de G', n2=(.25,.30), f3='o golpe que fere apaga um estado bom ou encanto aceso (o de prazo maior); a tela diz qual', n3=(2,2,1), lei='cada',
  defeito='o molhado chama: raio dói 25% a mais em você; em estiagem ela é só aço', cena='contra encantador ou escudo alto', pts=((1,3),(7,9),(12,16,20)), robo='molha primeiro se tem raio ou gelo do lado dele', quer='quem luta ao lado de mago de raio', marca='a ferida lavada, sem crosta'),
'sal': dict(f1='morto, espectro e osso sentem como carne: `imaterial` e `ossos` não descontam. Em vivo, nada', n1=1, f2='a ferida que ela abre não fecha com MAGIA nesta luta (feitiço, poção encantada, regeneração mágica: 0). Erva e pano funcionam', n2=1, f3='`chamar sal`: 1 ação: risca uma casa de lado a lado; morto e espírito não a cruzam por 3 rodadas, nem para sair', n3=(1,1,2), lei='luta',
  defeito='arde em você também: toda cura em você rende 20% menos', cena='contra mortos; ou contra quem tem curandeiro', pts=((3,5),(7,9),(13,17,20)), robo='o coveiro risca entre ele e o morto maior; o carrasco fere quem o curandeiro mais ama', quer='santuário, coveiro; o curandeiro a odeia', marca='seca, aberta, com um fio branco na beira'),
'luz': dict(f1='tira n1 da sua pena de escuro (golpe e tiro)', n1=(.5,1), f2='quem fere fica `marcado` n2 turnos: todos o acham', n2=(2,3), f3='o crítico deixa `cego` 1 turno; o primeiro golpe seu que fere cada alvo também, em até n3 alvos por luta', n3=(1,2,3), lei='sempre',
  defeito='brilha: você não faz surpresa e não se esconde com ela na mão', cena='no escuro; na voz, com 2 aliados', pts=((3,5),(7,9),(13,17,20)), robo='o cabo marca, os outros batem no marcado', quer='mineiro, guarda da noite, juiz', marca='a pele clara em volta, como de sol'),
'sombra': dict(f1='o seu primeiro golpe da luta não pode ser aparado e tem +n1 de acerto', n1=(2,4), f2='depois de derrubar alguém você some: ninguém mira em você até a sua próxima ação (área e quem já o agarrou, sim)', n2=1, f3='`chamar sombra em ALVO`: de graça: o golpe bate na sombra dele, e a proteção cai a n3, nunca abaixo de `T.NU`. Uma vez por luta', n3=(1/3,1/4,1/5), lei='uma',
  defeito='sob sol alto, dorme inteira. Gente honesta desconfia: -5 em pedido, com ela à vista', cena='1x3 fracos; na lei, contra placa', pts=((2,4),(6,8),(13,17,21)), robo='abre no mais fraco para sumir, e guarda a sombra para o de placa', quer='assassino; quem é visto comprando também é visto', marca='nenhum furo na roupa sobre a ferida'),
'som': dict(f1='golpe na cabeça, ou aparado por escudo: `_carga` de cabeça de tamanho n1', n1=(3,4), f2='ecoa: um segundo toque de n2 de G que não conta armadura e `toca` como som', n2=(.15,.20), f3='no que é duro (placa, escudo, osso, casca, pedra, gelo) tira +n3 de durabilidade e `racha` uma vez por alvo; porta, vidro e grade partem. No que é mole, fala a voz', n3=(3,4,5), lei='sempre',
  defeito='canta quando sai da bainha: sem emboscada, e quem dorme ao lado acorda', cena='contra placa e escudo', pts=((2,4),(8,10),(14,18,22)), robo='bate no escudo de propósito', quer='mineiro, sapador, quem abre cofre', marca='o osso trincado sob pele inteira'),
'silêncio': dict(f1='quem ela fere não grita, não dá ordem e não chama reforço por n1 rodada', n1=(1,2), f2='quem fere fica `calado` 2 turnos (o corpo aprende); cada alvo, uma vez a cada n2 rodadas', n2=(3,2), f3='quem ela derruba cai sem som: não há alarme, os outros não testam a coragem e só o sabem quando agem. O seu próximo golpe em um deles, até lá, é pelas costas', n3=(1,2,3), lei='luta',
  defeito='pesa na língua: com ela na mão você não dá ordem nem brado', cena='contra conjurador; na lei, em masmorra', pts=((1,2),(8,10),(13,17,20)), robo='vai direto no mago ou no que tem a trompa', quer='caçador de mago, ladrão; as Marés proíbem', marca='não se lê: quem olha diz só "morreu"'),
'vida': dict(f1='derrubar alguém fecha n1 do seu PV máximo (teto de cura do dia)', n1=(.05,.08), f2='cada golpe que fere devolve n2 de durabilidade a ela, e ela não quebra nesta luta: para em 1', n2=(1,2), f3='`chamar vida em ALIADO`: 1 ação: o próximo golpe seu que fere cura nele metade de G e estanca um sangramento', n3=(2,2,3), lei='luta',
  defeito='é viva e quer trato: 7 dias sem uso nem óleo, dorme até a próxima ferida SUA', cena='3x3', pts=((1,3),(4,6),(12,15,19)), robo='fica perto do ferido dos seus', quer='parteira, casa que tem filho na guerra', marca='a beira rosada, de ferida de dias'),
'podridão': dict(f1='o golpe que chega gasta +n1 da armadura daquela parte (couro, madeira e osso: o dobro)', n1=(1,2), f2='por n2 rodadas a ferida não se ata, e toda cura nele, de qualquer tipo, vale metade', n2=(3,4), f3='um efeito da peça atingida apodrece: dorme até ela passar por conserto (nunca apelão)', n3=(1,2,2), lei='luta',
  defeito='cheira: aliado colado em você se cura 25% menos, e comida na mesma mochila estraga', cena='contra couro ou quem se cura', pts=((1,2),(7,9),(12,16,19)), robo='bate na melhor peça que vê', quer='quem quer mal a um nobre; a peça podre dá trabalho a ferreiro', marca='verde na beira, antes da hora'),
'tempo': dict(f1='no seu primeiro turno da luta, +1 ação (não soma com Arrancada). Incomum: só se você andar, e ela entra no primeiro passo (`luta.pisou`)', n1=(0,1), f2='quem ela fere age por último na rodada seguinte; cada alvo, uma rodada sim, outra não', n2=1, f3='`chamar tempo e ORDEM` (`chamar tempo e recuar`): de graça, dito antes, porque o turno corre inteiro. No primeiro golpe seu que errar, aquela ação não houve: voltam a ação e o fôlego, e ele faz a ORDEM no lugar. Só gasta se errou. O uso da técnica e o sangue que o erro custou, ficam', n3=(1,1,2), lei='luta',
  defeito='o que deu ele cobra: no 3º turno, 1 ação a menos (`atordoado`, seção 2)', cena='duelo; na voz, 2x2', pts=((1,4),(6,8),(12,16,20)), robo='gasta a ação de cedo para chegar no mago', quer='duelista, mensageiro; em Quitânia é coisa de templo', marca='o morto esfriou depressa demais: quem lê erra a hora por meio dia'),
'sorte': dict(f1='`chamar sorte`: de graça, n1 por luta, ANTES do golpe: se ele errar, rola de novo. Se acertar, gastou à toa', n1=1, f2='como no sussurro; e `chamar sorte em ALVO`, n2 por luta: o próximo golpe dele que acertar VOCÊ rola de novo, e vale o segundo, melhor ou pior', n2=(1,2), f3='`chamar sorte em ALVO`: o seu último dado, que a tela mostra guardado, vira o do próximo golpe dele, e o dele vira o do seu', n3=(1,1,2), lei='luta',
  defeito='ela se paga: depois de um crítico seu, o próximo golpe tem -4', cena='duelo', pts=((2,3),(6,8),(12,15,19)), robo='aposta no golpe caro; troca quando o último dado dele foi 12 ou menos', quer='jogador, capitão velho', marca='o golpe entrou por onde não devia: fivela aberta, malha furada'),
'passagem': dict(f1='depois de ferir alguém a até 2 casas, você pode aparecer em outra casa colada nele, sem golpe livre, n1 vezes por luta', n1=(2,4), f2='`chamar passagem em ALVO`: 1 ação: atira a arma de perto a até n2 casas, com -2, e ela volta à mão', n2=(4,5), f3='uma vez por rodada um golpe seu alcança quem está a até n3 casas, através de gente, escudo de corpo ou parede (só alvo que você viu nesta luta)', n3=(2,3,4), lei='sempre',
  defeito='abaixo de 1/4 do PV você cai na casa errada: 1 ao lado, na sorte', cena='contra linha com guarda e mago', pts=((2,4),(7,9),(14,18,22)), robo='passa a linha e bate em quem conjura', quer='mensageiro, ladrão; Quitânia taxa', marca='furo de entrada, e nenhum de saída, na frente da porta fechada'),
'espinho': dict(f1='quem se afasta de você leva um golpe mesmo com a sua reação gasta, n1 por rodada', n1=1, f2='quem fere fica `ancorado` 1 turno em você; cada alvo, uma vez a cada n2 rodadas', n2=(3,2), f3='o espinho fica e cresce 3 rodadas: cada casa que ele anda ou é levado tira n3 do PV máximo (no máximo 1/3 de G por turno; `livrar` tira)', n3=(.03,.04,.05), lei='sempre',
  defeito='o cabo também tem: no começo da luta fere você em 2% do PV máximo', cena='contra quem recua ou atira', pts=((1,3),(6,8),(12,16,19)), robo='prende quem leva a carga; depois empurra', quer='caçador de recompensa, guarda de gado', marca='a ferida puxa para fora, com ponta dentro'),
'vazio': dict(f1='quem ela fere perde n1 de mana', n1=(1,2), f2='o golpe que acerta quebra uma proteção mágica (casca, escudo mágico, bênção), n2 por rodada', n2=1, f3='até o próximo turno dele, nenhuma magia sai dele nem entra nele, cura inclusive; nunca dois turnos seguidos no mesmo', n3=(2,3,4), lei='luta',
  defeito='oco dos dois lados: poção e bênção em você valem metade', cena='contra conjurador', pts=((2,4),(8,10),(14,18,22)), robo='procura o benzido e o mago; nunca o ferreiro', quer='caçador de mago; Orvália proíbe, e paga quem entregar o ferreiro', marca='nada em volta: vela acesa ao lado apaga'),
'elo': dict(f1='óleo, dose ou feitiço posto na lâmina dura n1 golpes (ou rodadas) a mais', n1=(1,2), f2='se um aliado feriu o mesmo alvo desde o seu último turno, os dois têm +2 de acerto e +n2 na pilha contra ele', n2=(.08,.12), f3='`chamar elo em ALVO`: 1 ação: sai da arma o último feitiço que feriu você nesta luta, pela metade', n3=(1,1,2), lei='luta',
  defeito='o que cai ao seu lado dói em você: aliado caído, -5% do PV máximo', cena='2x2', pts=((1,3),(7,9),(12,16,20)), robo='o par de irmãos bate sempre no mesmo', quer='irmãos de armas, casal; em Orvália é coisa de templo', marca='dois cortes de armas diferentes que se encontram'),
'veneno': dict(f1='a ferida envenena: n1 de G por 2 rodadas em `e["veneno"]` (com o -2 de acerto de hoje); não soma, vale o maior', n1=(.08,.10), f2='soma: cada ferida põe +n2 de G, até .40, e renova 3 rodadas', n2=(.12,.15), f3='idem com n3, até .60; e o envenenado que cai espalha: quem o acudir (atar, erguer, curar de perto) leva metade. Vale para os seus', n3=(.18,.22,.26), lei='sempre',
  defeito='mão descuidada: na falha total (dois 1), quem se envenena é você', cena='duelo longo', pts=((3,5),(8,10),(14,18,22)), robo='fere, recua e espera; deixa o caído como isca', quer='herdeiro com pressa; o boticário faz a conta de quem compra antídoto', marca='roxa em volta, e a língua escura'),
'sangue': dict(f1='a ferida sangra n1 de G nas próximas 2 rodadas em que ele ANDAR ou BATER; se só apara ou toma fôlego, estanca', n1=(.15,.20), f2='quanto mais ferido você, mais ela corta: +n2 na pilha abaixo de 3/4, o dobro abaixo de 1/2, o triplo abaixo de 1/4. Curou-se neste turno: ela se cala até o próximo', n2=(.08,.10), f3='bebe: n3 do que tirou volta em PV (teto do dia; com Vampira, vale a maior)', n3=(.40,.55,.70), lei='sempre',
  defeito='tem sede: rodada sua sem ferir ninguém tira 1% do seu PV máximo', cena='duelo', pts=((3,5),(8,10),(13,17,21)), robo='ferido, não foge: é quando ele é pior', quer='o culto, quem luta em fúria; o santuário não a benze', marca='sangue demais no chão para o tamanho do corte'),
'fome': dict(f1='uma vez por rodada, quem ela fere perde n1 de fôlego (na Rara, e você ganha)', n1=1, f2='cada um que VOCÊ derruba: +n2 na pilha até o fim da luta, até 3 vezes', n2=(.12,.15), f3='come um efeito que você JÁ VIU na peça atingida (nunca apelão) e o usa até o fim; o dono o tem de volta depois', n3=(1,1,2), lei='luta',
  defeito='da 5ª rodada em diante, rodada sem ferir custa 1 do seu fôlego', cena='1x3; na lei, contra peça Rara ou melhor', pts=((2,4),(7,9),(12,16,20)), robo='começa pelos fracos para engordar', quer='mercenário pago por cabeça', marca='o corpo mirrado, a barriga funda'),
'mente': dict(f1='a tela diz a parte menos coberta de quem você mira; o primeiro golpe da luta em cada alvo (na Rara, o primeiro de cada rodada) cai ali', n1=(0,1), f2='cada golpe que ele escapa ensina: +n2 de acerto contra ELE, até +6; acertou, zera', n2=(2,3), f3='quem fere hesita até o turno dele: fica sem reação (`reac = 0`: nem golpe livre nem contragolpe), e apara você com -n3', n3=(3,4,5), lei='sempre',
  defeito='ela também aprende você: depois de ferida grave ou de matar gente, a noite rende metade do sono', cena='contra Defesa alta', pts=((2,4),(7,9),(13,17,21)), robo='bate no mesmo até aprender', quer='mestre de armas, juiz de duelo', marca='um golpe só, no único lugar possível'),
}
```
### 6.3 Os que alguém poderia trocar, e o que os separa
fogo · sangue · veneno: contra o bando, fogo; contra um que não pode parar, sangue; contra um só, com tempo, veneno (cresce e tira acerto). **sal · podridão:** o sal zera a magia e deixa o pano; a podridão corta tudo ao meio e não deixa atar. **sorte · tempo:** a sorte rola o MESMO golpe, e gasta mesmo se ele acertava; o tempo só gasta no erro, e a ação vira OUTRA coisa. **água 2 · som 2:** o aparado que passa; o acertado que repete. **vento 1 · passagem 1 · espinho 1:** sair, dar a volta, não deixar sair. **silêncio 2 · vazio 3:** o calado não fala a magia, mas a recebe; o vazio não a faz nem a recebe, e a cura do amigo se perde. **peso 2 · podridão 1:** o aço com que ele apara; a roupa que ele veste.
### 6.4 A soma do corpo
Uma conta só, a de `essencias.no_corpo`, escrita na ficha por `essencias.poe_na_ficha(f, pecas, armas, corpo, cara)`: três vozes, briga e coro já vêm cortados. Refaz-se ao abrir a luta, na primeira ação de quem entra depois, em sacar, calar, acordar e quebrar e, para quem leva `casa-oposta`, em cada `luta.rodada` (`cara` 0 na ímpar, 1 na par). A arma calada entra na lista como cópia com `gasto=True`. Quem monta a lista é `vestes.refaz(S, f)`; sem a 6, `armas_var.refaz` faz igual. Só entra a arma que está na mão (`luta.arma_de`), nunca a da cinta: se o motor trocou sozinho (tiro com inimigo colado, arma caída), refaz-se em `luta.turno`. Depois de cada conta, daqui se acerta `w['alcance']` (o vento da voz: +1; o de antes em `w['alc0']`). O coro, com o defeito em dobro, é da 6.
**O exemplo do preço:** espada Épica de fogo com cota Rara de gelo: a espada cai de voz a sussurro. Vestir melhor pode desarmar você, e a tela diz isso ANTES de vestir. Calar a espada devolve a cota.

## 7. Como se descobre, e o que é "?"
### 7.1 As páginas
| página | o que é "?" antes | como abre |
|---|---|---|
| `hab/jeito-FAMILIA` da sua arma | nada, com mão 2: aparece como ordem na primeira parada em que serviria. A RESPOSTA fica "?" | um inimigo a usa, ou um mestre conta |
| `hab/jeito-FAMILIA` das outras | "ele olha para a fivela, não para o homem: ?" | ver duas vezes; perguntar a quem tem mão 4; ou **forjar três armas da família**: quem as faz as entende por dentro, e passa a ver o que o inimigo prepara com elas |
| `hab/tipo-CHAVE` | "um martelo com um bico curvo: ?" | **desmontar** um (1 bloco, perde um terço da durabilidade); um mestre que o faça; um dono que explique. O dois ofícios se descobre sozinho: quem luta uma vez com o martelo de forja na mão, ou forja longe da bancada, tem a ideia |
| `ess/E@arma`, três linhas (cada nível à parte, campo `n`, como na 6) | "a lâmina quer alguma coisa daquele escudo: ?"; a peça diz a essência (área 1), não o que faz | usar: a linha daquele nível, com o número · ver no inimigo · **errar:** bater em quem a RESPOSTA protege escreve a resposta · pessoa: mestre de armas, ferreiro de mão 4 ou o prisioneiro que lutou com ela, por 2 de prata × 3^nível, ou por uma linha que ele não tenha |

A página que mente: quem vende a arma do rival conta o defeito a menos ("dizem que"); o primeiro uso desmente. O erro ensina: a bola no ombro do amigo, a flecha que voltou à aljava, a soleira que ele mesmo pisou.
**Na tela** (`luta.opcoes`): até 3 linhas da área por parada, só o que cabe agora, com custo e chance. `chamar X` só com a página; sem ela, "a arma pede alguma coisa: ?", e a ordem às cegas funciona. Aviso de máquina, sempre: antes de fogo 3, raio 2, terra 3, veneno 3 ou o mangual pegarem um dos seus, "o seu está perto".
### 7.2 A assinatura na ferida
- Todo **morto por gente, com arma de essência acordada**, guarda `mundo.oculto['armas_var/morto/PID'] = dict(ess, nivel, iid, dia, lugar)`. Apaga aos 60 dias, quando se escreve outra. Caça não conta.
- **Ler:** `armas_var.py le CORPO` (1 bloco, até 3 dias da morte). Percepção + mão de forja contra 26. Passou: a `marca`, e a essência se ele tem a página. Por 6: a família da arma. Por 12: a mão que a forjou, se já viu outra peça dela. O silêncio de lei não se lê; o tempo faz errar a hora.
- **O mundo lê igual, e isso é da área 16:** a guarda que lê a ferida abre a volta `juizo` (A que Fala no Juízo) para o ferreiro daquela região que vendeu aquela essência no último ano. Daqui sai `armas_var.quem_faz(E, ess, regiao)` → os ferreiros possíveis, e a prova que o corpo dá. Arma Incomum nunca acusa ninguém. **Sem duplicar:** nenhuma porta própria, nenhum segundo pedido; o ritmo é o de lá.
- **Serve a ele também:** o corpo na estrada diz se foi a espada que ele fez, e quem lha comprou.

## 8. Jeito com essência
No mesmo golpe vale um dos dois, o que está escrito aqui. Par fora da lista: os dois agem, pela lei do estado só.
| encontro | vale |
|---|---|
| espinho em alabarda | um golpe só por saída, agora também a quem sai de colado |
| passagem em azagaia | volta à mão no começo do turno, e deixa a ferida; não há `chamar` de atirar |
| peso em machado ou malho | a guarda já não conta: sobra o gasto do aço |
| gelo com martelo | malhar peça de quem está preso no gelo é o trinco da lei, uma vez só |
| silêncio em malho | da voz em diante, o malho no alto só vira frase para quem tem grau 2 |
| som em mangual | exceção à lei 1: a bola que volta dá a carga de cabeça a quem pegar, uma vez por luta |
| elo em lança | o da frente conta como o aliado da voz, sem ter batido antes |
| vento em sabre | passa mesmo sem ter andado; e não recua no mesmo golpe |
| água em machado | aparado, vale o gancho; não passa dano |
| fogo ou veneno em gola | quem se queria vivo pode morrer: a gola não segura o filete. A tela avisa |

## 9. Os pontos, os pedidos, o mundo
| ponto | o que faz |
|---|---|
| `ficha.peca` | os campos da seção 2; o tipo fino aplicado em `w` (golpe, alcance, aparo, dano) |
| `luta.cenario`, `luta.abre` | `av_olha` · a conta do corpo (6.4); a Cancela já fechada; defeitos de começo |
| `luta.rodada`, `luta.turno`, `luta.fecha_rodada` | ordem e ação do tempo · casa do começo do turno; vencem ponta, pomo, corda, malho; o fôlego e a ação de segurar a gola · prazos, sede, fome, casa acesa |
| `luta.ordem`, `luta.acao` | as ordens das seções 2.1, 3, 4 e 6. Ação: `S['ordens'][NOME] = dict(acao='var', ac=['av', verbo, alvo, extra], diz=...)`; modo devolve texto e não mexe em `S['ordens']`. A ação que golpeia desconta aqui o `w['folego']`: o motor só o cobra no `golpe` dele. O que não é seu: None. `chamar` só com o nome exato de uma das 24; `tomar` só arma, frasco ou dose (o resto é da 11) |
| `luta.fixo`, `luta.pilha`, `luta.protecao`, `luta.dano` | acerto e Defesa (também para menos) · malho, sangue, fome, elo · a regra da menor proteção · pomo, malhar, gola, os tipos que ferem menos |
| `luta.golpeou`, `luta.errou` | primeiro o jeito, depois `armas_var.fala(S, a, e, w, dano, parte)`, porta única das leis 1 a 6; com `ess=(e, n)`, fala essa no lugar da dela (a voz de fora, lei 2; a runa `espera`, que a 4 solta à parte) |
| `luta.dado`, `luta.cura` | a sorte · sal e podridão na ferida, os defeitos que cortam cura |
| `luta.barra`, `luta.pisou`, `luta.bateu`, `luta.caiu` | só RESPONDE, sem bater nem escrever (o motor o chama também como pergunta): a Cancela, o ferido por cima do ombro, o risco de sal · o golpe da Cancela em quem saiu, a corda, a casa armada ou acesa, o espinho · terra · a lança que vinga, a gola que deixa vivo, fogo, sombra, silêncio, vida, veneno, fome |
| `luta.vai_lancar`, `luta.feitico`, `luta.feiticou` | a corda ("a flecha chegou antes"), o vazio · defeitos de raio e água · o feitiço que o elo guarda |
| `luta.decide`, `luta.alvo`, `luta.ato` | `robo`, CONTRA e a frase |
| `luta.opcoes`, `luta.linha`, `luta.esconde` | seção 7 · "malho no alto", "virote pronto", "dentro da guarda de Rui", "peito rachado", "sorte guardada: 31" · apaga na cópia o que a corda dele espera e o que ele não mostrou |
| `luta.volta`, `luta.depois` | durabilidade malhada, o que foi tomado, páginas, cansaço da maça, boca riscada, efeito podre (`armas_var/podre/IID`, que o ponto `conserto` apaga) · a assinatura |
| `obra.recusa`, `obra.nasce`, `obra.valor`, `peca.mostra`, `bloco`, `fala.conta` | a página do tipo · `tipo_fino` · boca riscada, martelo de dois ofícios · jeito, tipo e essência, com "?" · a noite da soleira · a mão reconhecida, a sombra à vista |

**Pedidos ao integrador (linhas `# (variedade)`):**
1. (aceito) `S['gv'] = dict(crit, falha, livre, extra, aparado=False, falta=0)` logo depois do dado, só com `S['var']`; no ramo do erro, `aparado` e `falta` (Defesa menos total); `prot = prot_novo` antes do ponto `luta.protecao`.
2. (aceito) ponto `luta.dado` (`passa`: `j, S, a, e, w, df, bon`), ao lado de `unica_luta.dado`.
3. `luta.arma_de` e `luta.alvos`: a besta carregada de quem tem o jeito fica na mão com inimigo colado. `luta._decide`: a maça que teima não vira `folego`; quem teve a arma tomada só a `pega` na casa onde ela está.
4. `magia.dano_aco`: pular `ossos` e `imaterial` com sal na arma.
5. `reacoes.toca` gravar `S['gv']['rx'] = ess` quando reage (a lei 3 lê dali; nasce limpo a cada golpe), e o golpe dentro de golpe devolver ao de fora o `S['gv']` dele.
6. `oficio`: ler `tipo=` ao forjar, e o dois ofícios em `oficio.ferramentas`. `mercado._feitio` somar `tipo_fino`. `magia_mundo` (voto): o `golpe` do tipo fino.
7. Os verbos novos em `_ACOES` e em `tabelas_palavras.py`: `sacar livrar laçar largar apanhar tomar empunhar teimar respirar malhar erguer esticar gatilho carregar atravessar arremessar armar baixar calar acordar`. (`guardar` e `soltar` já têm dono; `virote` e `lâmina` começam o nome de Artes de hoje, e `luta._sem_fazer` as leria como tal.) `armar na casa 3` chega ao ponto como `armar casa 3`.

**Comandos** (`armas_var.py`, palavra errada sai com `sys.exit`): `arma IID porta|acampamento|cela` · `aplaina IID` · `desmonta IID` · `pergunta PID PÁGINA` · `le CORPO`.
**O mundo com a mesma arma.** Gente de mão 2 usa o jeito; de mão 4, a resposta. O tipo fino das peças novas do mundo sai por `sorte_fixa('armas_var|tipo|IID')`, 1 em 5, entre os que servem ao dono: guarda, gola e soleira; bando, mangual; brejo, azagaia; caravana e batedor, sabre; Marés, quebra-lâmina; Grundar, bico de corvo e dois ofícios; Quitânia, soleira na porta do cobrador. Guarda de portão usa terra e luz; caçador de recompensa, espinho; assassino, sombra e silêncio; carrasco, sal; mercenário, fome e peso. O robô **cala a arma** onde ela é crime e a acorda na metade do PV: é assim que se descobre. Chama no máximo uma vez a cada 2 rodadas. Bicho não tem jeito nem arma; ogro, gigante e orc bruto, que usam malho, erguem. Patrulha com gola tenta prender antes de matar, e o jogador procurado vai conhecê-la por dentro.
**A lei.** (NÃO FEITO nesta etapa: não há porta que reviste arma; a função sem uso saiu do código.) `armas_var.revista(it, guarda)` → `'recolhe'` (mangual e soleira à vista em dia de feira: devolvidos na saída), `'ferramenta'` (o dois ofícios; descoberto, é mentira contada à guarda) ou None; quem revista é a área 12, com `LEI_ESSENCIA`. Arma calada passa na revista comum (Percepção do guarda contra 24) e não passa por mago da casa.

## 10. As ligações
- **Dá.** À 11: `reconhece`, `av_olha`, CONTRA, "quem ameaça com o quê" (o virote encostado, o malho no alto), `calar` (o veterano que cala a arma até a hora). À 14: a mão que se reconhece, quem gosta de qual tipo. Às 2 e 3: `w['ess']`; à 3, o golpe que mata (couro inteiro ou osso) e quem toma vivo. À 12: o que cada porta deixa passar. À 13: a soleira que guarda porta. À 16: `quem_faz`, a ferida lida para o `juizo`, a peça que volta na mão errada. À 6: o escudo que se larga, crava e racha. À 4: o conserto que acorda o efeito podre. À 7: `ARMA_ESS`, para o foco não repetir estes verbos.
- **Recebe.** Da 1: RESPOSTA, sinal, defeito, liga. Da 2: `calada, poe, toca, racha, pode_saltar`, o calejo. Da 3: `feras.toca` e a casca que racha uma vez. Da 4: a matéria `mais` e o bloco. Da 9: O Ferro não Mata o Pai (lê o mesmo `feito_por`). Da 11: parede e beira. O que faltar: `try/import` que cala; sem `reacoes`, os estados não se põem e o resto vale.

## 11. Três cenas
1. **O celeiro.** Dois bandidos têm um menino entre os fardos. A espada é de fogo, de lei: quem cai acende a casa onde cai, e a casa é de palha. Acordada, a luta acaba depressa. Calada, demora, com o companheiro sozinho no outro homem. E se ele descer de metade do PV, já não a cala mais.
2. **A espada é sua.** O salteador saca, e Ferroem conhece a curva da guarda. Sabe onde trinca. Uma martelada, e ela cai. O homem olha a marca, olha para ele: "foi você?" Pode ser rendição. Pode ser que a tenha comprado honestamente.
3. **A porta de noite.** Prata em casa, estranhos na vila. A soleira pega ladrão; e a filha do vizinho às vezes vem buscar brasa antes do sol. Armar, avisar a rua inteira (e então o ladrão também sabe), ou passar a noite em claro.

## 12. A entrada no save (Dia 432, Belogar)
`efeitos_entrada(E)`, por `sorte_fixa`, sem prata nova. **Nada na ficha dele nem nas peças prontas:** sem `materia_de` não há essência, sem `tipo_fino` é feitio comum, e nenhuma página nasce escrita. O malho Raro ganha o Malho Erguido se ele tem mão 2: aparece como ordem, na primeira luta em que serviria.
Nascem quatro coisas à vista, em Vale do Corvo ou na estrada dele, **uma por vez** (`fila.vez(E, 'armas_var')`, e `fila.marca_ef` no mesmo evento): (1) na casa da guarda, uma gola de ronda Incomum, vista na rua com alguém dentro · (2) numa taverna, um bico de corvo Comum na parede, que o dono não vende por prata e deixa examinar · (3) uma arma Incomum ou Rara de essência, na mão de um freguês, guarda ou inimigo: o Mestre mostra o que ela faz, não o que é · (4) numa caravana, um guarda com sabre. O resto, por notícia: "em Várzea da Névoa um menino abriu a porta do padrinho antes do dia, e a besta estava armada."
Mortos de antes do Dia 432 não têm assinatura; peça vendida antes entra como "não se lembra". Sem `S['var']`, a luta é a de hoje, dado por dado.

## 13. A prova (`provas_armas_var.py`, `luta.duelos(..., var=True)`, semente fixa, até 60 s; a grade inteira, por argumento)
| o quê | meta (pontos de vitória) |
|---|---|
| forma | 12, 8 e 24 chaves, as 24 iguais às de `tabelas_essencias.E`; todo dict com defeito, resposta (ou RESPOSTA) e `quer`; `marca` sem repetir; todo ponto em `ganchos.PONTOS` |
| cada jeito, com e sem ele | na `cena` dele, +4 a +10; no duelo comum, −1 a +5; onde não serve, 0 (±1) |
| as famílias entre si, com jeito dos dois lados | cada uma entre 35 e 65%, como hoje; punho e adaga não caem |
| tipo fino contra a mesma arma comum COM jeito | −3 a +3 no duelo neutro; +5 a +10 na cena dele; −5 a −10 na cena ruim |
| a resposta (inimigo de grau 3 contra grau 0) | tira de metade a todo o ganho; nunca deixa a arma pior que sem jeito em mais de 2 |
| cada essência × 7 categorias, na `cena`, níveis 13, 40 e 80 | dentro de 3, 5, 9, 11, 15, 20, 24, com o defeito; cada categoria não menor que a anterior. Na cena errada, −4 a +2 |
| só o defeito, sem o poder · a RESPOSTA | custa 1 a 3 (sono, lei e desconfiança se medem em dias) · derruba o ganho a menos de um terço |
| jeito + essência juntos | até o teto da essência +6; matéria + núcleo + o resto do corpo, até 1,6 da melhor peça |
| guardar a lei, gastá-la cedo, baixar a voz | nenhuma das três é a melhor em todas as cenas (3 pontos ou mais de diferença em alguma) |
| os trocáveis (6.3) | trocar muda a vitória em 3 ou mais em alguma cena; o par que não passar perde o verbo, não ganha número |
| calar | arma calada = a mesma arma sem essência, dado por dado; calar e acordar não rendem mais de 2 em duelo |
| freios | nunca dois estados num golpe; a gola não prende mais que 3 dos 8 primeiros turnos; os dentes tiram até 3 ações por luta; a corda cala 1 feitiço por rodada; vento 3 e tempo 3 sem laço; malhar nunca zera a peça; cura no teto do dia; proteção no piso de 1/4 |
| frequência, 60 lutas do mundo | um jeito em 7 de 10; uma resposta em 3 de 10; arma de fama olhada em menos de 1 em 10; a lei chamada pelo robô, 0,3 a 2 vezes por luta com ela na mão, e nunca com dois dos seus colados |
| a noite da soleira, mil noites | 25 inocentes (±8), e a fama cai |
| mundo sem marco; luta sem `var`; `var` com mão 0 e sem essência | iguais byte a byte (B0, B2, CO2) |

**Provar primeiro, porque é o mais arriscado:** o golpe da corda dentro do `luta.vai_lancar`; a arma tomada com ordem do jogador na fila; a Cancela com o corredor cheio; a volta da ação no tempo de lei. **Ordem de obra:** primeiro as seções 2 a 5, com a prova delas; medidas, as essências (6 e 8); por fim a ferida, as páginas e o mundo.

## 14. Ficou para depois
Tipo fino de machado, montante, malho, arco e punho (o arco de sela, o machado de atirar, a manopla) · árvore do punho e Artes novas por família · uma arma em cada mão · montaria · tipo fino de foco (6 e 7) · o tipo que o aprendiz inventa e batiza (16) · a arma que muda de essência depois de muita morte · leitura de ferida em gente VIVA · duelo judicial decidido pela marca · essência em arma que bicho atira.
