"""tabelas_essencias.py — MOTOR 10, A ETAPA DA VARIEDADE: AS 24 ESSÊNCIAS (a lista fechada do contrato, projeto/etapa_variedade/CONTRATO.md, seção 1).

Essência é a característica que um material, um núcleo, um bicho, um lugar ou um feitiço carrega. É a mesma palavra em todo o jogo: o que se aprende dela na forja vale na luta,
na estrada e na lei. Ninguém cria a vigésima quinta: o que faltar entra como um jeito novo de uma destas.

NÍVEL (essencias.nivel): Comum 0 (a matéria sem nome não tem essência) · Incomum e Rara 1, o sussurro · Épica e Única 2, a voz · Lendária para cima 3, a lei.
Cada casa da tabela tem os três: (sussurro, voz, lei). O nível de cima NÃO soma com o de baixo: toma o lugar dele, a não ser onde diz "e o de antes".
O texto é a REGRA (o que o jogador faz de diferente); o número é de quem programa, dentro do teto do contrato (seção 3).
"""

# opostas: simétricas (essencias.confere garante). Opostas no mesmo corpo brigam; na mesma liga, só com ofício de Mestre, e nasce coisa instável.
PARES = [('fogo', 'gelo'), ('raio', 'terra'), ('vento', 'peso'), ('água', 'sal'), ('luz', 'sombra'), ('som', 'silêncio'), ('vida', 'podridão'), ('tempo', 'sorte'),
         ('passagem', 'espinho'), ('vazio', 'elo'), ('veneno', 'sangue'), ('fome', 'mente')]
OPOSTA = {**{a: b for a, b in PARES}, **{b: a for a, b in PARES}}

# vizinhas: a mesma família. Vizinhas ligam fácil, e uma puxa o sorteio de efeitos da outra pela metade.
FAMILIAS = {
    'céu': ('vento', 'raio', 'luz', 'som'), 'fundo': ('terra', 'peso', 'sal', 'sorte'), 'brasa': ('fogo', 'sangue', 'vida', 'fome'),
    'brejo': ('água', 'veneno', 'podridão', 'espinho'), 'véu': ('sombra', 'silêncio', 'passagem', 'vazio'), 'fado': ('tempo', 'mente', 'elo', 'gelo'),
}
DA_FAMILIA = {e: f for f, L in FAMILIAS.items() for e in L}

# o que cada uma é: nome (com o artigo), o verbo (uma frase, o que ela FAZ), o sinal (o que se vê antes de saber), o defeito (sempre acompanha), o trato (como se trabalha)
E = {}


def _e(k, nome, verbo, sinal, defeito, trato, arma, veste, ferramenta, foco, magia, coleta):
    E[k] = dict(nome=nome, verbo=verbo, sinal=sinal, defeito=defeito, trato=trato, arma=arma, veste=veste, ferramenta=ferramenta, foco=foco, magia=magia, coleta=coleta)


_e('fogo', 'o fogo', 'pega e se espalha', 'morno ao toque, mesmo no inverno',
   'chuva e água o calam por inteiro; e quem o leva é visto no escuro', 'só amolece no fogo dele mesmo: forja quente, bloco curto, nada de têmpera em água',
   ('o alvo ferido queima', 'e o fogo pula para quem está colado nele', 'e a casa onde o alvo cai fica acesa: ninguém passa sem queimar'),
   ('quem agarra você se queima', 'o fogo não o fere além do primeiro toque', 'fogo que o acerta devolve fôlego em vez de ferir'),
   ('a obra esquenta sem lenha', 'o calor sobra: um bloco de forja conta por dois, uma vez por obra', 'forja em qualquer lugar, sem fornalha'),
   ('feitiço de fogo custa menos', 'o seu fogo não se apaga com água', 'o fogo que você lança obedece: escolhe quem não queima'),
   'queima; acende o que está encharcado de óleo, seca o encharcado de água', ('a brasa espanta bicho no acampamento', 'derrete gelo e abre veio congelado', 'colhe no vulcão sem sufocar'))
_e('gelo', 'o gelo', 'prende e conserva', 'orvalho que não seca',
   'fica quebradiço contra impacto; e o frio cobra fôlego de quem o leva', 'martela-se frio, em golpes curtos; o fogo alto o perde',
   ('o alvo ferido fica lento', 'ferido duas vezes seguidas, fica preso', 'o preso que leva impacto trinca: perde a proteção daquela parte'),
   ('ferida sua não piora', 'quem o golpeia de perto fica lento', 'uma vez por luta, o golpe que o derrubaria congela: você cai uma rodada depois'),
   ('a têmpera não racha', 'a obra parada não esfria nem perde blocos', 'guarda um dia de trabalho inteiro para usar depois'),
   ('feitiço de gelo custa menos', 'um feitiço seu fica suspenso no ar uma rodada', 'congela um feitiço alheio antes de chegar'),
   'prende; congela o encharcado de uma vez, trinca o gelado', ('erva colhida não murcha', 'carne e parte de bicho chegam inteiras', 'atravessa água parada andando'))
_e('raio', 'o raio', 'salta para onde há caminho', 'os pelos do braço se levantam perto dele',
   'metal chama raio: de malha ou placa, você também leva; sob tempestade, é o primeiro alvo', 'forja-se com cabo de madeira seca e sem relógio de chuva: o temporal ajuda e mata',
   ('o golpe crítico salta para o vizinho', 'todo golpe que fere salta, se o vizinho veste metal ou está molhado', 'e o atingido larga o que tem na mão'),
   ('você age antes na primeira rodada', 'quem o fere com metal leva o choque de volta', 'uma vez por luta, age duas vezes seguidas'),
   ('acha o defeito da peça num toque', 'uma falha de forja por obra vira acerto comum', 'desperta a peça adormecida sem ritual'),
   ('feitiço de raio custa menos', 'seu raio escolhe o segundo alvo', 'guarda a tempestade: o céu aberto dobra o alcance'),
   'salta em cadeia pelo molhado e pelo metal; a terra o engole', ('sente o veio pelo formigar', 'atordoa o cardume e o bicho pequeno', 'abre rocha viva sem picareta'))
_e('terra', 'a terra', 'fica onde está', 'pesa na mão mais do que devia',
   'não corre, não salta e não nada: quem a leva não foge', 'pede tempo: a pressa racha; um bloco a mais e nenhuma surpresa',
   ('o golpe empurra', 'quem é empurrado contra parede ou gente vai ao chão', 'bate no chão: quem está colado cai'),
   ('você não é empurrado nem derrubado', 'parado desde o turno passado, a proteção sobe uma categoria', 'enraizado, nada o tira do lugar e ninguém passa por você'),
   ('a ferramenta não gasta', 'a obra não perde matéria por erro', 'conserta pedra, muro e ponte como quem conserta peça'),
   ('feitiço de parede custa menos', 'a parede que você ergue fica até o fim da luta', 'o chão lhe diz quem pisa nele, a um tiro de distância'),
   'ergue, derruba, engole o raio', ('sabe a fundura do veio', 'escora a galeria: não desaba com você dentro', 'chama o veio um palmo para perto'))
_e('vento', 'o vento', 'chega antes', 'nunca está de todo parado',
   'leve demais: aparar com ele é ruim, e empurrão o joga longe', 'forja-se ao ar livre, em dia de vento; fechado, sai mudo',
   ('você golpeia e recua uma casa sem ser punido', 'o golpe corta uma casa mais longe', 'uma vez por rodada, quem erra você leva o golpe de volta'),
   ('a armadura não tira fôlego', 'você anda uma casa a mais', 'flecha e pedra desviam: tiro contra você perde a força'),
   ('o trabalho cansa menos', 'atiça o fogo sem ajudante', 'faz duas obras leves no tempo de uma'),
   ('feitiço de vento custa menos', 'seu feitiço alcança mais longe', 'espalha: um feitiço de um alvo pega os vizinhos, mais fraco'),
   'empurra, apaga chama fraca, espalha fogo forte e névoa', ('ouve a chuva um dia antes', 'colhe na encosta sem corda', 'plana: a queda não o mata'))
_e('peso', 'o peso', 'cai com tudo', 'a balança mente quando ele está no prato',
   'cansa o dobro na estrada e afunda na água', 'exige braço: sem Força, a obra não anda; em troca, não erra a forma',
   ('o golpe quebra a guarda: o escudo conta menos', 'gasta o aço do outro em dobro', 'o que ele acerta não se levanta neste turno'),
   ('golpe fraco não conta', 'quem o agarra ou monta em você se machuca', 'quem luta colado em você luta cansado'),
   ('um bloco de malho vale mais', 'forja peça de placa e malho sem ajudante', 'comprime: a mesma peça com a metade da matéria'),
   ('feitiço de força custa menos', 'seu feitiço derruba', 'dobra o peso de um inimigo: passo de um por turno'),
   'puxa para baixo: voador desce, veloz arrasta', ('acha o ferro enterrado', 'arranca o veio num golpe', 'carrega o dobro num trenó'))
_e('água', 'a água', 'dá a volta', 'a gota escorre sempre para o mesmo lado',
   'conduz raio; e na seca, longe de rio, fica muda', 'têmpera longa, em água corrente e com nome; água parada a estraga',
   ('o alvo fica encharcado', 'o golpe aparado escorre: metade ainda passa', 'arranca do alvo um estado bom ou um encanto aceso'),
   ('o fogo não pega em você', 'você se solta de quem o agarra', 'uma vez por luta, um golpe passa por você como por água'),
   ('a têmpera nunca falha', 'lava um efeito ruim de uma peça', 'desfaz a obra e devolve toda a matéria'),
   ('feitiço de cura e de água custa menos', 'sua cura pega dois', 'apaga um feitiço em curso no campo'),
   'encharca: leva o raio, o gelo e apaga o fogo', ('acha água em qualquer terra', 'respira fundo: mergulha onde ninguém colhe', 'o rio o leva de graça'))
_e('sal', 'o sal', 'seca e guarda', 'racha a pele de quem o segura muito',
   'fere quem está ferido: a cura rende menos em você', 'seco, sem óleo nem água; o suor já o marca',
   ('morto e espectro sentem como carne', 'a ferida que abre não fecha com magia nesta luta', 'risca o chão: morto e espírito não cruzam'),
   ('veneno e doença demoram a pegar', 'maldição escorre: escolhe outro', 'nenhum morto o toca primeiro'),
   ('a peça não enferruja nem apodrece', 'limpa peça maldita sem quebrar', 'sela: a peça não perde efeito, nunca'),
   ('feitiço contra morto custa menos', 'seu feitiço não se rouba nem se copia', 'fecha o lugar: nada chamado entra'),
   'seca, purifica, corta a cura', ('conserva comida de viagem', 'espanta o que sai à noite', 'abre cripta selada sem acordar'))
_e('luz', 'a luz', 'mostra', 'o canto escuro fica um pouco menos escuro',
   'nunca se esconde: quem a leva é achado; e a mentira lhe sai pior', 'ao meio-dia, com o rosto descoberto; de noite ela não aceita forma',
   ('acende: no escuro você luta como de dia', 'o ferido fica marcado: não se esconde nem some', 'o crítico cega'),
   ('ilusão e disfarce falham diante de você', 'quem o ataca de perto no escuro fica cego por um turno', 'nada o surpreende'),
   ('vê o defeito escondido da matéria', 'revela o segundo poder de um material', 'lê a história de uma peça: quem fez, quem matou'),
   ('feitiço de luz custa menos', 'seu feitiço acha quem está escondido', 'desfaz sombra, ilusão e metamorfose à vista'),
   'revela, cega, desfaz a sombra', ('acha a trilha apagada', 'vê a armadilha antes', 'abre a flor que só abre de dia, à noite'))
_e('sombra', 'a sombra', 'esconde', 'você olha para ele e esquece de olhar',
   'ao sol do meio-dia é metal comum; e gente honesta desconfia', 'com uma vela só, e ninguém falando o nome de quem encomendou',
   ('o primeiro golpe da luta conta como surpresa', 'depois de derrubar alguém, você some até agir', 'golpeia a sombra: a armadura não protege, uma vez por luta'),
   ('anda sem ser ouvido', 'o tiro contra você erra mais', 'parado no escuro, ninguém o acha'),
   ('a peça não conta quem a fez', 'esconde um efeito: quem examina não vê', 'forja o que engana: parece Comum'),
   ('feitiço de sombra custa menos', 'seu feitiço não se vê sair', 'troca de lugar com a própria sombra'),
   'esconde, embaralha o alvo, apaga a luz fraca', ('chega perto do bicho', 'passa por guardião que dorme', 'colhe o que some quando se olha'))
_e('som', 'o som', 'atravessa', 'canta baixo quando se bate a unha',
   'não há emboscada: ele soa; e o silêncio o parte', 'afina-se: um golpe errado e a peça desafina para sempre',
   ('bater no escudo ou no elmo atordoa', 'o golpe que acerta ecoa: um segundo toque, mais fraco', 'quebra o que é de pedra, vidro e osso'),
   ('você ouve o que vem: difícil de flanquear', 'o grito, o medo e o canto não o pegam', 'devolve o grito a quem gritou'),
   ('sabe a categoria só de bater', 'o ajudante trabalha no compasso: rende mais', 'a peça avisa o dono do perigo'),
   ('feitiço de voz custa menos', 'ordem e brado alcançam o campo todo', 'cala um feitiço no meio da palavra'),
   'atordoa, estilhaça o rígido, acorda', ('chama e engana o bicho', 'acha galeria vazia pelo eco', 'faz a rocha se abrir no tom certo'))
_e('silêncio', 'o silêncio', 'cala', 'o martelo bate e não se ouve',
   'cala você também: não dá ordem, não pede ajuda, não negocia bem', 'sem falar do começo ao fim da obra; uma palavra e perde o bloco',
   ('o ferido não grita nem chama ajuda', 'o ferido não lança feitiço no turno dele', 'mata sem que ninguém saiba até ver'),
   ('passo mudo', 'medo e brado não o alcançam', 'uma vez por luta, um feitiço contra você simplesmente não acontece'),
   ('a oficina trabalha de noite sem vizinho saber', 'a peça não aceita marca nem imitação', 'forja um segredo: só o dono lê'),
   ('feitiço sem palavra: não se interrompe', 'cala um lançador por um turno', 'abre um lugar sem som: ninguém lança ali, nem você'),
   'cala: sem voz não há feitiço de palavra', ('não espanta a caça', 'não acorda a toca', 'colhe a raiz que mata quem a ouve gritar'))
_e('vida', 'a vida', 'cresce', 'tem veio como folha, e às vezes muda de lugar',
   'quer cuidado: sem água, sol ou sangue, adoece e dorme', 'não se bate: conduz-se; ela escolhe parte da forma',
   ('derrubar um inimigo fecha um pouco a sua ferida', 'a arma se conserta sozinha', 'o golpe pode ser dado para curar um dos seus'),
   ('você sara mais depressa', 'o sangramento estanca sozinho', 'uma vez por luta, levanta-se do chão sem ajuda'),
   ('a peça cresce com o dono', 'conserta sem matéria', 'a peça aceita um efeito a mais, anos depois'),
   ('cura custa menos', 'sua cura fecha ferida, e não só PV', 'devolve quem caiu nesta rodada'),
   'cura, faz crescer, prende com raiz', ('a planta colhida rebrota', 'o bicho manso ajuda', 'acorda a floresta a seu favor'))
_e('podridão', 'a podridão', 'desfaz', 'cheira doce demais',
   'estraga a comida e afasta gente; o ferido perto de você piora', 'com luva e janela aberta; o que sobra dela não se guarda em casa',
   ('gasta a armadura do alvo mais depressa', 'a ferida não fecha sem cura de verdade', 'a peça do inimigo perde um efeito até ser consertada'),
   ('bicho não quer mordê-lo', 'quem o fere com carne nua adoece', 'você ignora a primeira ferida grave'),
   ('desmancha peça velha e salva a matéria', 'tira um efeito indesejado de uma peça', 'transforma uma peça morta em semente de outra'),
   ('feitiço de maldição custa menos', 'sua maldição passa para o vizinho', 'ergue o que morreu nesta luta, por uma cena'),
   'corrói proteção, piora ferida, alimenta-se de cadáver', ('acha cogumelo e osso', 'passa pelo miasma', 'faz o adubo que nasce erva Épica'))
_e('tempo', 'o tempo', 'atrasa e adianta', 'a areia perto dele cai devagar',
   'cobra depois: o que adianta hoje falta amanhã', 'a obra leva o tempo que ela quer; aceita-se ou larga-se',
   ('na sua primeira ação da luta, uma ação a mais', 'o ferido age por último na rodada seguinte', 'uma vez por luta, refaz a sua última ação como se não tivesse sido'),
   ('veneno, fogo e sangue pegam um turno depois', 'uma vez por luta, o golpe que o atingiu volta atrás', 'uma vez na vida da peça, o dia volta a amanhecer'),
   ('um bloco por obra não cansa', 'envelhece a peça: ela nasce com feitos de um ano', 'forja hoje com a mão que terá em um ano, uma vez'),
   ('o feitiço demora a acabar', 'guarda um feitiço para sair sozinho', 'repete o último feitiço de qualquer um'),
   'atrasa, apressa, repete', ('sabe a hora exata da flor', 'colhe a que ainda não abriu', 'anda um dia de estrada numa hora, e dorme dois'))
_e('sorte', 'a sorte', 'vira', 'cai sempre do mesmo lado, até não cair',
   'vira contra: todo dado muito bom deixa um muito ruim guardado', 'não se mede: joga-se; o mestre que calcula demais a perde',
   ('uma vez por luta, rola de novo um golpe seu', 'e obriga o inimigo a rolar de novo um dele', 'troca o seu dado pelo dele'),
   ('uma vez por luta, o crítico contra você é golpe comum', 'o golpe mortal erra: uma vez por semana', 'a desgraça cai no vizinho'),
   ('rola dois sorteios de efeito e escolhe', 'a falha de forja vira peça estranha, não perda', 'a obra pode sair uma categoria acima, ou abaixo'),
   ('seu feitiço pode dobrar ou falhar: você decide arriscar', 'rouba a sorte de um alvo por uma luta', 'escolhe o resultado de um dado por dia'),
   'dobra ou falha', ('acha o que não procurava', 'a armadilha emperra', 'uma vez por mês, o que você procura está ali'))
_e('passagem', 'a passagem', 'está em outro lugar', 'a mão erra a distância ao pegá-lo',
   'não obedece sempre: sob pressa, sai a uma casa de onde você quis', 'forja-se em dois lugares: começa numa oficina e termina noutra',
   ('você aparece ao lado de quem acabou de ferir, até duas casas', 'atira-se e volta à mão', 'atravessa: golpeia alguém a que não alcança, uma vez por rodada'),
   ('solta-se de laço, teia e abraço', 'uma vez por luta, some do golpe e surge três casas longe', 'nenhuma parede, porta ou cela o prende por uma noite'),
   ('guarda matéria na peça: cabe mais do que parece', 'busca de casa uma ferramenta esquecida', 'abre a porta da sua oficina de onde você estiver, uma vez por mês'),
   ('feitiço de salto custa menos', 'leva um companheiro junto', 'abre caminho entre dois lugares que você já pisou'),
   'desloca: some, troca de lugar, fura cerco', ('corta caminho de um bloco', 'entra na masmorra por outra boca', 'colhe do outro lado da parede'))
_e('espinho', 'o espinho', 'segura e devolve', 'arranha quem o elogia',
   'arranha o dono também: vestir e tirar custa, e quem o abraça se fere', 'de luva; a peça só aceita ser fechada com o sangue de quem forja',
   ('quem foge de você leva um golpe', 'o ferido não recua nem salta', 'cresce no ferido: cada passo dele dói'),
   ('quem o golpeia de perto se fere', 'quem o agarra fica preso em você', 'a casa à sua volta é difícil de cruzar'),
   ('ladrão não leva a peça', 'a peça só serve a quem ela conhece', 'a oficina se defende sozinha'),
   ('feitiço de prender custa menos', 'seu feitiço ancora: ninguém salta nem some por perto', 'cerca o campo: quem entrou não sai'),
   'prende, ancora, impede salto e fuga', ('abre mato fechado', 'arma laço que segura bicho grande', 'a cerca viva guarda o acampamento'))
_e('vazio', 'o vazio', 'apaga magia', 'nada brilha perto dele, nem o que devia',
   'apaga a sua também: poção, bênção e foco perto dele rendem menos', 'frio, sem fundente encantado, longe de mago; runa não pega nele',
   ('o ferido perde mana', 'quebra a proteção mágica que tocar', 'o ferido não lança nem se beneficia de magia até o seu próximo turno'),
   ('feitiço contra você perde força', 'engole um feitiço por luta', 'magia nenhuma o toca, nem a boa'),
   ('tira encanto de peça alheia', 'forja peça que mago não acha nem enxerga', 'desfaz uma maldição de lugar'),
   ('contra-feitiço custa menos', 'o que você cancela lhe devolve mana', 'abre um lugar sem magia'),
   'cancela, seca a mana', ('atravessa barreira de runa', 'desarma armadilha mágica', 'colhe onde a magia mata'))
_e('elo', 'o elo', 'liga e amplia', 'zumbe perto de outro igual',
   'o que fere um lado, fere o outro; e chama a atenção de quem caça magia', 'forja-se aos pares, ou pensando em alguém pelo nome',
   ('o feitiço posto na lâmina dura mais', 'você e um aliado contra o mesmo alvo: os dois batem melhor', 'solta pela arma um feitiço que levou nesta luta'),
   ('bênção e poção rendem mais em você', 'divide o dano com um aliado que aceitou', 'nenhum dos seus cai enquanto você está de pé, uma vez'),
   ('ajudante rende mais', 'as peças do mesmo conjunto despertam mais cedo', 'copia um efeito de uma peça sua para outra'),
   ('todo feitiço amigo custa menos', 'seu feitiço alcança também um ligado', 'dois lançam um só, maior'),
   'amplia, reparte, conduz', ('o bicho manso obedece de longe', 'sente onde estão os companheiros', 'chama por ajuda, e ela ouve'))
_e('veneno', 'o veneno', 'espera', 'a mosca pousa e não levanta',
   'erra de dono: descuido no trato, e quem adoece é você', 'mistura-se por último e nunca se prova',
   ('a ferida envenena', 'o veneno soma até derrubar', 'o envenenado que cai espalha para quem o acudir'),
   ('você resiste a veneno', 'sangue seu envenena quem o fez correr', 'veneno o alimenta'),
   ('a dose de lâmina dura mais', 'a peça guarda uma dose sempre pronta', 'faz antídoto de qualquer coisa que o tenha ferido'),
   ('feitiço de veneno custa menos', 'seu veneno entra sem ferida', 'envenena uma magia: quem a lançar adoece'),
   'soma aos poucos; o fogo o faz estourar', ('colhe erva brava sem perigo', 'isca que mata a toca', 'acha o contraveneno onde está o veneno'))
_e('sangue', 'o sangue', 'cobra e paga', 'mais escuro depois de uma briga',
   'pede: dias demais sem luta e ele tira de você', 'a primeira têmpera é em sangue: de quem, é escolha sua',
   ('o ferido sangra', 'quanto mais ferido você está, mais forte bate', 'bebe: o que fere, volta em PV'),
   ('sangramento seu fecha logo', 'ferido, você não sente medo nem dor', 'abaixo de um quarto, ninguém o derruba num golpe só'),
   ('paga blocos com PV', 'a peça reconhece a sua linhagem', 'prende um juramento: quem o quebra, sangra'),
   ('paga feitiço com PV', 'seu feitiço segue o sangue do alvo', 'liga dois corpos: um sente o que o outro leva'),
   'sangra, cobra PV, segue o rastro', ('segue o ferido sem errar', 'chama o predador para onde você quer', 'acha parente seu, vivo ou morto'))
_e('fome', 'a fome', 'come', 'some um pouco do que estiver perto',
   'quer comer: sem presa, come a sua comida, depois a sua força', 'alimenta-se durante a obra: leva mais matéria do que devia',
   ('come o fôlego do ferido', 'mata e fica mais forte até o fim da luta', 'come um efeito da peça do inimigo e o usa até o fim da luta'),
   ('come o primeiro dano de cada luta', 'come veneno, fogo e sangue antes de você', 'come a arma que o fere: ela perde o fio'),
   ('come peça velha e se conserta', 'dá de comer a uma peça: ela cresce', 'guarda o que comeu e devolve um, uma vez'),
   ('seu feitiço rouba fôlego', 'rouba um estado bom do alvo', 'come um feitiço e o cospe depois'),
   'rouba, devora, cresce ao matar', ('uma refeição vale por duas', 'o bicho faminto o segue', 'come pedra: abre caminho'))
_e('mente', 'a mente', 'entende', 'parece prestar atenção',
   'lembra demais: guarda medo e mágoa do dono e os devolve em sonho', 'conta-se a ela para que serve; se for mentira, ela sabe',
   ('sabe onde o outro é fraco: mostra a parte menos coberta', 'cada golpe que erra, ensina o próximo', 'o inimigo hesita: perde a reação contra você'),
   ('medo e encanto demoram a pegar', 'você lê a intenção de um inimigo por rodada', 'nada entra na sua cabeça sem licença'),
   ('aprende: o segundo igual sai melhor', 'a peça guarda uma técnica do dono e a empresta', 'a peça fala'),
   ('feitiço de mente custa menos', 'seu feitiço convence em vez de ferir', 'aprende um feitiço que viu lançarem'),
   'confunde, acalma, lê', ('entende o hábito do bicho', 'lembra todo caminho andado', 'conversa com o guardião que não é monstro'))

USOS = ('arma', 'veste', 'ferramenta', 'foco')          # veste: armadura, escudo e amuleto. A casa 'coleta' é da ferramenta de ofício do mato; 'magia' é o elemento do feitiço e do sopro
E_ORDEM = list(E)                                         # a ordem fixa (os sorteios por essência usam esta)

PROCESSO_TETO = (-8, 12)      # o que trato, fogo, liga e passiva somam no Processo da obra, TUDO JUNTO (áreas 1, 4 e 9)
