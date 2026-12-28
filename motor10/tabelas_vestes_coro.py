"""tabelas_vestes_coro.py — MOTOR 10, A ETAPA DA VARIEDADE, área 6, parte 3: o coro, os oito cortes, os sete conjuntos de gente e o que a roupa diz (só tabelas; as contas: vestes_coro.py).
O desenho: projeto/etapa_variedade/areas/06_equipamentos.md, 3.5 a 3.7, 3.9 e 3.10. O jogador só lê o que o caderno abriu."""

# ---------- os 24 coros ----------
# nome, regra e dobro (o que o jogador lê depois que a regra agiu e cobrou), resposta (o que o cala), g (os pontos onde vive), v (o verbo: acao e alvos; só quem pede ordem)
# usos: por luta, em função de n (o nível da terceira peça); None = sem conta
def _c(nome, regra, dobro, resposta, g, v=None, usos=None): return dict(nome=nome, regra=regra, dobro=dobro, resposta=resposta, g=tuple(g.split()), v=v, usos=usos)


_N = lambda n: n
COROS = {
    'fogo': _c('Fogo Mandado', 'o fogo de um corpo em chamas a até 4 casas passa para outro a até 3 casas dele (`coro DE e PARA`)',
               'água ou chuva cala as três pela luta inteira; no escuro, tiro contra você +4', 'encharcar o coro; ninguém em chamas, nada a mandar', 'luta.acao luta.fixo', (0, 2), _N),
    'gelo': _c('Chão de Vidro', 'cada casa que você deixa vira gelo por n+1 rodadas: quem entra nela andando 2 casas ou mais para ali e fica lento',
               'começa a luta com 1 de fôlego a menos (no calor, 2); o golpe de impacto que o acerta tira 2 de durabilidade a mais', 'fogo na casa derrete; o passo de 1 casa não escorrega; quem voa', 'luta.pisou luta.fecha_rodada luta.golpeou'),
    'raio': _c('Fecha o Arco', 'quem você feriu e um amigo seu fere depois, na mesma rodada, não apara nem dá golpe livre até o fim dela',
               'quem luta colado a você leva um quarto do que o raio lhe tira', 'não se juntar; alvo com peça de terra', 'luta.golpeou luta.fecha_rodada'),
    'terra': _c('O Marco', 'quem entra numa casa vizinha sua para ali: por você não se passa', 'anda 1 casa por vez e não foge nunca', 'salto, voo, tiro; empurrar o Marco 1 casa', 'luta.pisou luta.passo luta.recusa luta.quebra'),
    'vento': _c('Carona', 'ao andar, leva junto um amigo vizinho, à mesma distância, sem golpe livre nele nem em você (`coro NOME`); n vezes',
                'jogado contra parede ou gente, perde 5% do PV por casa que faltou; aparar até 1 menor', 'preso ou enraizado, um ou outro', 'luta.acao luta.bateu luta.dado', (0, 1), _N),
    'peso': _c('A Bigorna', 'o golpe que o acerta e não tira nada (ou menos de 3% do PV) tira 2 de fôlego de quem bateu; 2n vezes',
               'cada dia de estrada cansa 2 a mais', 'um golpe grande em vez de muitos pequenos; você com metade do fôlego ou menos', 'luta.golpeou bloco', None, lambda n: 2 * n),
    'água': _c('A Cheia', 'na rodada 4−n, com água por perto ou chuva, o chão a até 3 casas de você enche até o fim da luta: passo 1 e encharcado para quem pisa, menos você',
               'o raio em qualquer um na água alcança você', 'lutar fora do círculo; o calor seca em 2 rodadas', 'luta.fecha_rodada luta.pisou luta.passo'),
    'sal': _c('A Roda de Sal', 'parado, gasta 1 sal e risca a roda (`coro`): sem vida e espírito não entram na sua casa nem nas vizinhas enquanto você não sair',
              'cura e poção rendem metade em você; a ferida arde e cansa 1 a mais', 'chuva ou vento apaga; qualquer vivo pisa na linha e a abre', 'luta.acao luta.barra luta.cura', (1, 0)),
    'luz': _c('O Dedo do Sol', 'uma vez: aponta alguém (`coro NOME`). Até o fim ele fica marcado para todo o seu lado, e você vê uma coisa que ele guarda. Você fica marcado para o lado dele',
              'você não se esconde, e ninguém do seu lado pega de surpresa; mentira sua não passa', 'névoa; apontar o errado (só há um dedo)', 'luta.acao fala.recusa luta.abre', (1, 1), lambda n: 1),
    'sombra': _c('Sombra Comprida', 'de noite e no escuro, ninguém pega o seu grupo de tocaia',
                 'do nascer ao pôr do sol o coro cala; quem fala com você desconfia: 4 abaixo', 'a luz do dia', 'passiva fala.conta'),
    'som': _c('Grito de Obra', 'uma vez por rodada, fora da vez dele, um amigo que o ouve anda até 2 casas agora, sem golpe livre (`coro NOME`); 2n vezes',
              'nada seu é surpresa; calado na luta, cada peça do coro perde 2 de durabilidade', 'calar você, ou estar a mais de 6 casas', 'luta.acao luta.abre luta.fecha_rodada', (0, 1), lambda n: 2 * n),
    'silêncio': _c('Parede Surda', 'na luta, a até 6 casas de você não há brado nem ordem, dos dois lados',
                   'vestido com as três, você não fala: quem o conhece entende o gesto (4 abaixo), o estranho não', 'lutar a mais de 6 casas de quem as veste', 'luta.abre luta.recusa fala.recusa fala.conta'),
    'vida': _c('Seiva Dividida', 'passa até 10%×n do seu PV máximo, e só o que falta a ele, a um amigo vizinho (`coro NOME`), caído também: ele se levanta com o que recebeu',
               'você come por dois', 'você em chamas ou com veneno: a seiva não corre', 'luta.acao comida.racao', (1, 1)),
    'podridão': _c('Ferrugem Vizinha', 'quem termina 4−n rodadas seguidas a 1 casa de você perde, até o fim da luta, um quarto da proteção no lugar mais grosso do corpo, e a peça lasca',
                   '1 de comida sua estraga a cada dia', 'sair e voltar zera a conta; peça de sal; a peça Comum não perde', 'luta.fecha_rodada bloco'),
    'tempo': _c('Dia Emprestado', 'uma vez por luta: um amigo joga outra vez, já (`coro NOME`)',
                'o emprestado volta em dobro: você perde os 2 turnos seguintes', 'aguentar a rodada e vir em quem ficou devendo', 'luta.acao luta.turno', (1, 1), lambda n: 1),
    'sorte': _c('Dobra', 'dito antes do dado (`coro`): se o próximo golpe acertar, é crítico; se errar, o alvo lhe dá um golpe livre crítico; n vezes',
                'cada dado excelente seu deixa um péssimo à espera', 'não estar perto quando ele erra; alvo preso ou rendido não aceita aposta', 'luta.acao luta.dado luta.errou', (0, 0), _N),
    'passagem': _c('De Mão em Mão', 'uma vez por rodada, sem ação e sem distância: a sua arma passa à mão de um amigo (`coro NOME`), ou a dele à sua',
                   '1 em 3 vai à mão de quem estiver mais perto, inimigo também', 'cercar quem recebe; preso ou ancorado, um dos dois', 'luta.acao', (0, 1)),
    'espinho': _c('Cerca Viva', 'ao abrir a luta, planta n+1 casas de sarça entre você e o inimigo: quem pisa fica preso 1 turno, amigo ou não, e a casa se gasta',
                  'quem o cura com a mão se fere no mesmo tanto', 'dar a volta: a sarça se vê; fogo a queima; quem voa', 'luta.abre luta.pisou luta.cura'),
    'vazio': _c('Ar Ralo', 'a até 3 casas de você, toda magia custa o dobro da Mana, dos dois lados',
                'em você, poção e cura de feitiço não fazem nada', 'lançar de longe; ferro não tem Mana', 'luta.vai_lancar luta.cura'),
    'elo': _c('Linha de Casa', 'uma pessoa, escolhida de comum acordo (`vestes.py coro elo NOME`): na luta junto dela, se ela fosse cair, você paga um quarto do seu PV máximo e ela fica de pé com 1; uma vez a cada 84÷n dias',
              'o que fere um tira um quarto do mesmo do outro', 'ligar quem a pessoa não quer; ferir o mais fraco dos dois', 'luta.golpeou'),
    'veneno': _c('Só a Minha Mão', 'o veneno que corre em quem você fere dobra o prazo',
                 'o erro feio envenena os dois mais próximos', 'quem não tem vida não se envenena', 'luta.golpeou luta.errou'),
    'sangue': _c('Paga na Veia', 'antes do golpe, paga 8% do PV máximo (`coro`): aparar e escudo não valem contra ele; n+1 vezes',
                 'do 3º dia sem luta em diante, amanhece 10% abaixo a cada dia, até a metade', 'fazê-lo pagar e recuar', 'luta.acao luta.dado bloco', (0, 0), lambda n: n + 1),
    'fome': _c('Prato Limpo', 'come a arma de ferro de quem caiu no campo (`coro`): some para sempre; a sua peça mais gasta volta inteira e você recupera (2+n)% do PV por categoria do que comeu',
               'come por três', 'arma de madeira, com nome próprio ou Lendária não se engole', 'luta.acao luta.depois comida.racao', (1, 0)),
    'mente': _c('Sonho Trocado', 'sob o mesmo teto que alguém, n vezes por semana, sonha o que a pessoa mais quer ou teme (`vestes.py coro mente NOME`). Ela sonha uma coisa sua',
                'quem você matou volta: 2 de cansaço por morte de gente', 'dormir longe; bicho e sem vida não sonham', 'bloco'),
}

# o sinal que se escreve ao vestir a terceira peça, antes de o jogador saber o que é (sem número, sem nome de regra)
# os números que a medida desceu (provas_vestes_coro.py); o texto de COROS diz o mesmo
NUM = dict(gelo=1, gelo_calor=2, vento_aparo=1, bigorna=2, podre_rodadas=4, pessimos=1, sorte_robo=.75, podre_rd=.75, raiz_ferrugem=4)

AVISO = {'fogo': 'o suor secou de uma vez, e olharam para você', 'gelo': 'o couro estalou como açude', 'raio': 'os pelos do braço apontaram para o céu', 'terra': 'o pé demorou a sair do chão',
         'vento': 'a porta bateu, e você foi junto', 'peso': 'a tábua reclamou', 'água': 'a boca encheu; a sede não passou', 'sal': 'o corte velho ardeu', 'luz': 'a sua sombra sumiu',
         'sombra': 'o cachorro não o reconheceu', 'som': 'três notas, e a casa inteira ouviu', 'silêncio': 'você falou, e ninguém virou', 'vida': 'deu fome de chuva', 'podridão': 'a maçã da mesa murchou',
         'tempo': 'o sino bateu uma a mais', 'sorte': 'a moeda caiu em pé', 'passagem': 'a porta por onde entrou parecia outra', 'espinho': 'a fivela mordeu', 'vazio': 'a vela baixou quando você chegou',
         'elo': 'doeu, e não foi em você', 'veneno': 'a mosca pousou e ficou', 'sangue': 'o pulso bateu nas três ao mesmo tempo', 'fome': 'o pão não bastou', 'mente': 'ouviu o próprio nome, de dentro'}

VERBOS = {'coro': dict(uso='coro', ess=None, n=1, alvos=0, acao=0), 'larga capa': dict(uso='capa', ess=None, n=1, alvos=0, acao=0),
          'oferece braço': dict(uso='corte', ess=None, n=1, alvos=0, acao=0), 'soltar manga': dict(uso='corte', ess=None, n=1, alvos=0, acao=0)}
VEZ = {}      # o coro conta por f['vs_coro']; nada a juntar na VEZ das vozes

# ---------- os oito cortes ----------
# tipo: 'armadura' (corta-se a peça: protege uma categoria abaixo, a essência fala inteira) ou 'por_cima' (uma por pessoa, sem defesa, sem efeito, sem essência que conte)
def _v(nome, tipo, parte, faz, defeito, resposta, copia=False): return dict(nome=nome, tipo=tipo, parte=parte, faz=faz, defeito=defeito, resposta=resposta, copia=copia, onde=parte or 'por cima')      # copia: vê-se na rua, e qualquer mão a copia; as outras, só com quem as corta (vestes_coro.c_aprende)


CORTES = {
    'legua': _v('Capa de Légua', 'por_cima', None, 'a chuva e o frio não cobram no caminho; cobre o tronco e os braços: ninguém vê a peça, a essência nem o brasão debaixo dela', 'o que ela cobre dorme (essência e coro; a proteção não); largá-la na luta custa a ação', 'na luta, quem a usa escolhe: a capa, ou o que está debaixo dela', True),
    'avental': _v('Avental de Brasa', 'por_cima', None, 'diz "este trabalha" sem uma palavra: bem visto na aldeia e em Grundar (+2 na fala); o calor não cobra no caminho', 'na corte e no quartel é mal visto (-2 na fala)', 'tirar antes de entrar', True),
    'fole': _v('Luva de Fole', 'armadura', 'braços', 'forra a mão: o ferro-ouriço se cuida sem gastar a luva de couro; no Lume de Baixo o vidreiro gosta (+3 na fala)', 'mão grossa: abrir fechadura e desarmar, 2 abaixo', 'tirar a luva', True),
    'morder': _v('Manga de Morder', 'armadura', 'braços', 'oferecido o braço (`chamar oferece braço`), o próximo bote de bicho vai nele: metade do dano, e a boca fica presa na manga', 'enquanto a boca está presa, o bicho e o braço ficam atados (`chamar soltar manga`)', 'o segundo bicho; a peçonha passa pelo couro'),
    'prego': _v('Bota de Prego', 'armadura', 'pernas', 'não escorrega nem cai: quem estava de pé continua de pé; a penha não cobra no caminho', 'ouve-se: escondido 3 abaixo, e não há passo mudo', 'esperar por ele: ouve-se de longe', True),
    'feltro': _v('Bota de Feltro', 'armadura', 'pernas', 'o passo não soa: 2 a mais no escondido, e ninguém o pega de tocaia', 'molhou, vira pedra: na chuva e na água anda 1 casa a menos', 'água e chuva'),
    'bico': _v('Máscara de Bico', 'armadura', 'cabeça', 'o ar ruim não cobra no caminho; na luta, a baforada vale metade', 'não se entende o que diz: fala 3 abaixo', 'tirar a máscara para falar'),
    'fenda': _v('Máscara de Fenda', 'armadura', 'cabeça', 'o branco de neve e sal não cobra no caminho, e na luta a luz da peça do outro não o cega', 'vê por uma risca: quem chega de lado conta como pelas costas', 'dois contra um'),
}
MASCARAS = ('bico', 'fenda')
SEM_EFEITO = 'não leva efeito nem encanto, e matéria melhor não a melhora'
def sem_efeito(it): return (CORTES.get((it or {}).get('corte')) or {}).get('tipo') == 'por_cima'      # a peça de por cima (ou a obra dela): nela nenhum efeito agiria
MAO_CORTE = 2                      # a mão de quem corta
AULA = 2                           # blocos de lição para aprender um corte, a salário de quem ensina
for _x in COROS.values(): _x['regra'] = _x['regra'].replace('`coro', '`chamar coro')      # a ordem inteira, como se digita
AULA_SERVICO = 2                   # blocos de serviço que valem pela prata da lição
BOCA_PRESA = 2                     # casas do preso da Manga

# ---------- os sete conjuntos de gente (o primeiro da ordem que se reconhece) ----------
CONJUNTOS_GENTE = (
    ('morto', dict(nome='O Morto Inteiro', regra='quem vê reconhece as peças de um morto: peça de defunto', defeito='na guerra e na estrada é mal visto (-2 na fala)', resposta='separar as peças')),
    ('farda', dict(nome='A Farda', regra='capitão, guarda e soldado o tratam como um deles (+2 na fala, na corte e no quartel)', defeito='na aldeia o brasão é mal visto (-2 na fala)', resposta='cobrir o brasão')),
    ('mao', dict(nome='De Uma Mão Só', regra='encaixam: no fim da rodada, a peça quase rachada toma da mais inteira um décimo da durabilidade, uma vez por luta', defeito='a que empresta fica com a falta', resposta='separar as peças')),
    ('enxoval', dict(nome='O Enxoval', regra='o que é dado segura: +8 na coragem, e a coragem quebrada não o faz fugir', defeito='vender uma: quem deu sabe', resposta='tirar uma das três')),
    ('parelhos', dict(nome='Os Parelhos', regra='lado a lado, nenhum dos dois é flanqueado', defeito='um cai, o outro fica confuso', resposta='separá-los 2 casas')),
    ('ermo', dict(nome='Pele da Terra', regra='os bichos daquele ermo não atacam primeiro: rodeiam e medem', defeito='noutro ermo não valem nada', resposta='outro ermo')),
    ('remendado', dict(nome='O Remendado', regra='ninguém o acha digno de roubo: ladrão de estrada passa por ele', defeito='com uma peça Rara no corpo, nada disso vale', resposta='uma peça boa à mostra estraga tudo')),
)
CONJ = dict(CONJUNTOS_GENTE)

# ---------- o que a roupa diz ----------
# cada linha: terra, bem vista, mal vista, sinais = [(sinal, n, papéis que o dizem ou (), motivo)]
_T = ('capitão', 'guarda', 'soldado', 'nobre', 'senhor', 'senhora')


# o sinal que só a essência mostra: sem a página dela o motivo é "algo na roupa" (o número é o mesmo)
SINAL_ESS = dict(soa=('som', 'luz'), elo=('elo',), mudo=('silêncio',))
ALGO = 'algo na roupa'


def _d(terra, bem, mal, *sinais): return dict(terra=terra, bem=bem, mal=mal, sinais=sinais)


DIZ = {
    'aldeia': _d('Belogar, aldeia e vila', 'remendo, avental, couro', 'placa, elmo fechado, brasão', ('remendo', 1, (), 'o remendo'), ('avental', 2, (), 'o avental'), ('couro', 1, (), 'o couro'), ('placa', -2, (), 'a placa'), ('elmo', -1, (), 'o elmo fechado'), ('brasao', -2, (), 'o brasão')),
    'corte': _d('Belogar, corte e quartel', 'placa, farda', 'avental, lama, remendo', ('placa', 1, (), 'a placa'), ('farda', 2, _T, 'a farda'), ('brasao', 1, _T, 'o brasão'), ('avental', -2, _T, 'o avental'), ('remendo', -2, _T, 'o remendo')),
    'orvalia': _d('Orvália, no alto', 'peça que soa ou alumia, elo à mostra', 'metal mudo e pesado, placa, silêncio', ('soa', 3, (), 'a peça que soa e alumia'), ('elo', 2, ('sacerdote', 'monge'), 'o elo à mostra'), ('placa', -2, (), 'o metal mudo'), ('mudo', -2, (), 'o silêncio que ela faz')),
    'lume': _d('Orvália, Lume de Baixo', 'Luva de Fole, máscara, mão queimada', 'seda, joia, capa sem furo', ('fole', 3, ('vidreiro', 'artesão'), 'a luva de fole'), ('mascara', 2, (), 'a máscara'), ('capa_limpa', -2, (), 'a capa sem um furo')),
    'quitania': _d('Quitânia', 'peça com autor, De Uma Mão Só', 'peça dada', ('autor', 1, (), 'a peça com nó de autoria'), ('mao', 2, ('mercador', 'mercadora'), 'as três de uma mão só'), ('dada', -1, (), 'a peça de graça')),
    'penhor': _d('Quitânia, Penhor da Ribeira', 'O Remendado', '', ('remendado', 2, (), 'o remendado')),
    'grundar': _d('Grundar', 'obra da própria mão, avental queimado', 'capa limpa, peça sem autor', ('propria', 3, (), 'a obra da própria mão'), ('avental', 2, (), 'o avental queimado'), ('capa_limpa', -2, (), 'a capa limpa'), ('sem_autor', -2, (), 'a peça sem autor')),
    'mina': _d('Grundar, túnel e mina', 'coro que se ouve', 'couro só, capa dentro do túnel', ('coro_fundo', 3, (), 'o que se ouve em você'), ('so_couro', -1, (), 'só couro no corpo'), ('capa', -2, (), 'a capa dentro do túnel')),
    'mares': _d('Ilhas das Marés', 'corda, pé no chão', 'brasão, placa', ('corda', 2, (), 'a corda'), ('descalco', 2, (), 'o pé no chão'), ('brasao', -3, (), 'o brasão'), ('placa', -3, (), 'o peso que não nada')),
    'guerra': _d('Guerra e estrada', 'a sua gente vestida igual', 'peça de defunto', ('igual', 1, _T, 'a sua gente vestida igual'), ('defunto', -2, (), 'a peça de defunto')),
}


def dito(t, n=None):
    """a frase do coro como o jogador a lê: a fórmula vira o número do nível n; sem nível, por palavras"""
    k = n if isinstance(n, int) and n > 0 else None
    pares = (('10%×n', f'{10 * k}%' if k else 'um décimo por nível'), ('(2+n)%', f'{2 + k}%' if k else '3 a 5%'), ('84÷n', f'{84 // k}' if k else '28 a 84'),
             ('4−n rodadas seguidas', ('1 rodada' if k == 3 else f'{4 - k} rodadas seguidas') if k else 'algumas rodadas seguidas'), ('4−n', f'{4 - k}' if k else 'que o nível apressa'), ('n+1', f'{k + 1}' if k else 'algumas'),
             ('2n vezes', f'{2 * k} vezes' if k else 'algumas vezes'), ('n vezes', ('1 vez' if k == 1 else f'{k} vezes') if k else 'algumas vezes'))
    for a, b in pares: t = t.replace(a, b)
    return t if k else t.replace('na rodada que o nível apressa', 'numa das primeiras rodadas')
