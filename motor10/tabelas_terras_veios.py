"""tabelas_terras_veios.py — MOTOR 10, A ETAPA DA VARIEDADE: OS VEIOS, O TETO, QUEM VAI E O QUE A ESTRADA MOSTRA, OS NÚMEROS (área 13; o desenho: projeto/etapa_variedade/areas/13_lugares.md, §5, §6, §9 e §10).
Sem segredo: a contagem de cada veio, as duas verdades de cada achado e o que volta depois moram em tabelas_segredo.TERRAS, e só o terras_veios.py os lê.

AS CINCO PERGUNTAS
  1. O que o jogador faz de diferente?  Na estrada, para e escolhe (a banca sem dono, o homem que ainda respira). Antes de mandar alguém, olha a chance e diz a única frase que vai valer lá longe: volta, insiste ou larga.
     Achado um veio bom, decide com quem fala dele. Ouvido o pó no teto, para e escora, ou aposta.
  2. Quando é ruim?  Mandado morre (4 em 100 por grau de perigo), some e tem seis dias; a família bate à porta. Veio falado perde de um décimo a um quarto por ano, e acaba cercado. O que se deixa na estrada, outro acha.
     A resposta: folha, guia e cura na mão de quem vai; calar o veio, ou pedir o direito de mina antes da paliçada; escorar; olhar o sinal com o olho certo.
  3. Quem mais quer?  QUEM_QUER diz quem disputa cada matéria. As guildas mandam gente às masmorras pela MESMA conta; as minas caem sem ele, e o sino toca.
  4. Com o que combina?  A alma (o medo recusa a ordem, o segredo copia a folha), o contrato (a diária), a folha e o olho, o anão que cava por dois, o céu da essência na hora de cavar. Briga: mandar quem não gosta de você; mentir a quem vai.
  5. Que história isso conta?  A de quem não voltou e a de quem foi buscá-lo. Cada achado tem um fim que chega semanas depois, com o nome dele no meio.
"""
# ---------- mandar alguém (seção 9): os números são os da área 1, quando ela está na cópia ----------
MANDAR = dict(base=.35, mao=.10, guia=.10, mapa=.10, cura=.05, perigo=-.12, cat=-.08, entre=(.10, .80), morre=.04)
ORDEM = {   # dif soma na conta · blocos no lugar · o olho que melhora o que volta · o medo da alma que recusa
 'olhar':   dict(dif=.15, no=1, olho=None, medo=(), traz='o que mudou no lugar, e quem está lá'),
 'riscar':  dict(dif=.05, no=2, olho='letra', medo=(), traz='uma folha do lugar'),
 'buscar':  dict(dif=.0, no=2, olho='pedra', medo=(), traz='1 a 3 do que você pediu'),
 'trazer':  dict(dif=.0, no=1, olho=None, medo=('mortos',), traz='uma pessoa, ou um corpo com o que tinha'),
 'guardar': dict(dif=.10, no=0, olho=None, medo=('escuro',), traz='nada: fica lá, e avisa quem passou'),
 'descer':  dict(dif=-.10, no=2, olho='pedra', medo=('escuro', 'fechado', 'mortos'), traz='as salas do nível, e o que viu na parede'),
}
SE = {   # a única frase que se diz antes de ele sair: o que fazer se der errado
 'volta':   dict(conta=.0, morre=1.0, torto=dict(nada=.60, ferido=.30, sumiu=.10), diz='volta à primeira coisa torta'),
 'insiste': dict(conta=.10, morre=1.5, torto=dict(nada=.20, ferido=.45, sumiu=.35), diz='tenta até conseguir'),
 'larga':   dict(conta=-.05, morre=.5, torto=dict(nada=.80, ferido=.15, sumiu=.05), diz='larga o que levar e corre'),
}
DIZ = {'tudo': dict(conta=.05, aceita=-15, diz='sabe de tudo'), 'pouco': dict(conta=.0, aceita=0, diz='sabe pouco'), 'nada': dict(conta=-.05, aceita=10, diz='não foi avisado de nada')}
META = .25                            # a faixa logo abaixo do acerto: volta com metade, e um dia tarde
FAMILIA = dict(luto=60, soldo=20, vem=(2, 5), prazo=14)      # o soldo de tantos dias; a mágoa de quem ficou à porta
ACEITA, MEDO_CEDE = 20, 60            # o afeto que faz alguém ir; o que faz ir com medo
PREPARO_MAIS, PREPARO_MAX, OLHO_MAIS = .05, 3, .05
MANDADOS, GUARDA, PROCURA, BLOCOS_DIA = 2, 30, 6, 4      # dois fora ao mesmo tempo; o vigia, no máximo; os dias que um sumido aguenta; o que se anda num dia
SEM_GOLPE = ('encruzilhada',)         # o lugar com regra que não bate em ninguém: quem é mandado lá passa pela conta comum
MUNDO_MANDA = 12                      # 1 em 12 por semana
PROCURADO_NO_DIA_7 = .5               # quem ninguém achou: metade morre, metade volta com um medo novo

# ---------- a disputa de um veio (seção 5) ----------
DISPUTA = dict(dias=7, mentir=21, pega=.5, tira=1, fica=.25, gente=(6, 10), nivel=(8, 14), quinto=5, ano=364, multa=20, fama=-2, paga=40)
GRAUS = {1: 'boato', 2: 'enviado', 3: 'acampamento', 4: 'cerca'}
QUEM_QUER = {   # matéria: (o papel de quem vem, quem é, o outro caminho)
 'fio-de-trovão': (('mago', 'caçador'), 'gente que compra o fio inteiro', 'esperar descer quem sobe primeiro'), 'ouro-dalva': (('sacerdote', 'ladino'), 'o santuário, que o quer de volta', 'devolver: o favor vale mais'),
 'prata-viúva': (('capitão', 'guarda'), 'o capitão, atrás de um ladrão que não há', 'comprar de herdeiro que quer se ver livre'), 'chumbo-mudo': (('nobre', 'ladino'), 'quem precisa de uma sala onde não se ouve', 'o sacerdote que o tem no confessionário'),
 'azougue-velho': (('escriba', 'ladino'), 'juiz e espião', 'o espião vende, e lembra de você'), 'ferro-cego': (('mago', 'capitão'), 'os magos e as coroas', 'trocar com a coroa por uma peça'),
 'flor-da-geada': (('curandeiro', 'nobre'), 'as casas com doente', 'o curandeiro que reparte com quem salvou um dele'), 'osso-de-gigante': (('capitão', 'ferreiro'), 'o mestre de cerco, com carroça', 'conversar com o dono'),
 'candeia-de-cova': (('sacerdote', 'ancião'), 'quem vela os mortos dali', 'deixar uma vela no lugar'), 'pele-da-corça-branca': (('caçador', 'nobre'), 'a noiva nobre, que paga caçador', 'a mecha no espinheiro'),
 'erva-andeja': (('ladino', 'barqueiro'), 'o contrabandista', 'nenhum: ela vem'), 'chapéu-de-coveiro': (('curandeiro', 'alquimista'), 'quem quer adoecer um acampamento', 'não precisar dele'),
 'ferro-da-outra-margem': (('capitão', 'mercador'), 'o capitão e o contrabandista', 'duas pessoas, duas bocas'), 'ferro-de-amanhã': (('mago', 'mercador'), 'quem empresta a juro', 'esperar: cresce uma por estação'),
 'cobre-irmão': (('bardo', 'nobre'), 'o dono da outra metade', 'juntar as duas, a meias'), 'ouro-de-tolo': (('ladino', 'mineiro'), 'a vila inteira, depois do primeiro achado', 'pagar criança para cavar, e ela conta'),
 'lírio-cego': (('mago', 'curandeiro'), 'os magos, que queimam o campo', 'o fugido dali, que troca por comida'), 'vespeiro-azul': (('alquimista', 'ladino'), 'o boticário', 'no inverno, dormindo'),
 'roseira-da-penha': (('ancião', 'sacerdote'), 'o povoado, que a vela', 'ouvir o ancião até o fim'), 'ferro-de-estrela': (('capitão', 'mago'), 'os que chegam', 'ser o ferreiro de quem o tem'),
 'bronze-da-maré': (('barqueiro', 'mercador'), 'a Mesa e o fundidor', 'um por vez, na mão de quem não diz de onde'), 'âmbar-de-véspera': (('mercador', 'nobre'), 'a casa que quer mais um ano', 'o mercador de porto, uma vez'),
 'osso-de-alba': (('sacerdote', 'nobre'), 'o santuário', 'serviço à casa que o guarda'), 'avô-da-mata': (('druida', 'escriba'), 'o druida, e quem escreve história', 'contar-lhe uma coisa nova'),
 'cobre-de-brasa': (('ferreiro', 'mercador'), 'os ferreiros', 'a feira de nome'), 'aço-da-geada': (('ferreiro', 'mercador'), 'os açougues e as forjas', 'a feira de nome'), 'ferro-de-ceifa': (('capitão', 'guarda'), 'o capitão', 'a feira de nome'),
 'prata-de-salina': (('curandeiro', 'mercador'), 'as boticas', 'a feira de nome'),
}
RAROS = ('cobre-de-brasa', 'aço-da-geada', 'ferro-de-ceifa', 'prata-de-salina')      # os quatro Raros de lugar; o resto da tabela é de Épico para cima

# ---------- soterrado (seção 6) ----------
SOTERRA = dict(erro=10, agilidade=32, golpe=.40, meio=.5, folego=12, falta=9, cavam=4, anao=2, cai=1 / 6, mais=2, vale=7, ajuda=2, preco=30)
GESTO = {   # de dentro: (o que tira do entulho, o fôlego que gasta, o que se vê)
 'bate':  (2, 1.0, 'Dois toques, dois toques.'),
 'cava':  (1, 2.0, 'As mãos no escuro, pedra por pedra.'),
 'cala':  (0, .5, 'Ninguém fala. O peito aprende a pedir menos.'),
}
MINA = dict(gente=(3, 6), blocos=12, salva=.5, vale=.5, fama=4)       # uma vez por ano, com nomes; ele tem dois dias

# ---------- os achados de estrada (seção 10) ----------
ACHADO = dict(chance=.10, vao=5, some=7, volta=(14, 60), preco=.0)
PRIMEIRO = 'bigorna'
# nome · onde (a condição do trecho) · olho (quem nota o sinal) · cena · op = [(o que se faz, o que custa, {o que o código cobra e dá})]
#   blocos, dorme: o tempo · paga: prata que fica na próxima vila · recebe: prata que sai dela · da/gasta: bens · exige: o que é preciso ter · teste: (atributo, número, o que se perde) · cansa · deixa: quem vier depois acha · outra: abre a segunda pergunta
ACHADOS = {
 'banca':     dict(nome='a banca sem dono', onde='perigo<=2', olho='letra', cena='Uma banca de estrada com pão, corda e um prato de moedas. Ninguém. O pão é de hoje.', op=[
     ('pagar e levar', '4 de prata: 3 de comida e a corda', dict(paga=4, da={'comida': 3, 'corda': 1}, faz='As moedas batem no prato. O pão ainda está morno.')),
     ('levar sem pagar', 'nada', dict(da={'comida': 3, 'corda': 1}, faz='O pão ainda está morno. O prato fica para trás, do jeito que estava.')),
     ('esperar o dono', '1 bloco', dict(blocos=1)), ('seguir', 'nada', dict(deixa=1, faz='A banca fica para trás.'))]),
 'cavalo':    dict(nome='o cavalo selado', onde='longe>=3', olho='caça', cena='Um cavalo selado, sangue seco na sela, uma carta no alforje com o lacre inteiro.', op=[
     ('abrir a carta', 'o lacre: quem a esperava vai saber', dict()), ('entregar fechada', 'a carta vai com você até a próxima vila', dict(faz='Você amarra o cavalo atrás e guarda a carta como estava.')),
     ('ficar com o cavalo', 'é de alguém', dict(faz='Ele vem sem puxar a rédea. É bicho ensinado: sente-se na boca.')), ('soltar', 'nada', dict(deixa=1, faz='Você tira a sela e bate na anca dele. Ele anda vinte passos e fica olhando.'))]),
 'enforcado': dict(nome='o enforcado que respira', onde='perigo>=2', olho='osso', cena='Um homem na corda, com tabuleta no peito. O pé ainda mexe.', op=[
     ('cortar a corda', 'uma cura, ou mão firme (Sabedoria contra 31); quem o pendurou está perto', dict(cura=('Sabedoria', 31))), ('ler a tabuleta primeiro', 'ele tem menos tempo', dict(outra='tabuleta')),
     ('seguir', 'ouve-se até a curva', dict(deixa=1, faz='A corda range. Range até a curva.'))]),
 'ponte':     dict(nome='a ponte que alguém cortou', onde='longe>=3', olho='forja', cena='A ponte está no riacho, cortada a serra. Do outro lado, uma menina: "não conserta, moço".', op=[
     ('consertar', '1 bloco e 2 de madeira', dict(blocos=1, gasta={'madeira': 2}, faz='Duas vigas atravessadas, cravo e corda. A menina não agradece: sai correndo.')),
     ('passar pela água', 'Vigor contra 28, ou 1 bloco e o frio nos ossos', dict(teste=('Vigor', 28, dict(blocos=1, pv=.08)), outra='outro_lado')),
     ('perguntar por quê', 'ela só diz se você largar a arma no chão', dict(outra='outro_lado')), ('dar a volta', '2 blocos', dict(blocos=2, deixa=1, faz='A volta é comprida, e passa longe de casa.'))]),
 'eixo':      dict(nome='a carga coberta', onde='perigo<=2', olho='forja', cena='Uma carroça com o eixo partido, quatro guardas e uma lona amarrada com nó demais. Pagam bem, e pedem que não olhe.', op=[
     ('consertar sem olhar', '1 bloco; pagam 14 de prata', dict(blocos=1, recebe=14, faz='O eixo leva cinta e cravo. Os quatro só respiram quando a roda gira.')),
     ('consertar e olhar', 'igual, e Astúcia contra 27: se virem, você corre', dict(blocos=1, recebe=14, teste=('Astúcia', 27, dict(cansa=2, pv=.10, recebe=0)), outra='lona')),
     ('recusar', 'eles lembram do seu rosto', dict(deixa=1, faz='"Então não esteve aqui", diz o mais velho. Nenhum deles tira os olhos de você até a curva.'))]),
 'meio_mapa': dict(nome='o meio mapa', onde='*', olho='letra', cena='Uma bota velha com metade de uma folha dentro. O corte é de faca, não de rasgo.', op=[
     ('guardar', 'quem tem a outra metade procura esta', dict(faz='A metade cabe dobrada na palma. A bota fica.')), ('perguntar em voz alta no próximo povoado', 'ela aparece mais depressa, com dono', dict(faz='Você guarda a metade, e a pergunta.')),
     ('queimar', 'acaba aqui', dict(deixa=1, faz='A folha encolhe e vira traço preto. O vento leva.'))]),
 'fogueiras': dict(nome='as duas fogueiras', onde='longe>=3', olho='caça', cena='Noite. Dois acampamentos à vista um do outro. De cada um vem alguém: "não durma lá, são ladrões".', op=[
     ('dormir no da direita', 'a noite', dict(dorme=2, deixa=1, faz='Dão-lhe um lugar perto do fogo, e ninguém ali dorme de costas para o outro lado.')), ('dormir no da esquerda', 'a noite', dict(dorme=2, deixa=1, faz='Dividem o caldo. Contam quantos são os do outro lado, duas vezes.')),
     ('juntar os dois numa roda', 'Carisma contra 28; se falhar, você fica no meio', dict(teste=('Carisma', 28, dict(pv=.12)), so_se=1, dorme=2)), ('andar de noite', 'a estrada no escuro tem mais encontro', dict(deixa=1, encontro=.5, cansa=1, faz='As duas luzes ficam para trás, uma ao lado da outra.'))]),
 'crianca':   dict(nome='a criança que vende', onde='perigo<=2', olho='pedra', cena='Uma criança à beira da estrada vende uma pedra embrulhada em pano por dois pães. "Tem mais em casa."', op=[
     ('pagar os dois pães', '2 de comida', dict(gasta={'comida': 2}, faz='Ela morde o pão antes de largar a pedra.')), ('pagar o que vale', '{preco} de prata, o preço da praça', dict(paga='preco', faz='Ela conta as moedas três vezes, e na terceira sai correndo.')),
     ('perguntar onde', 'ela conta; a mãe não queria', dict()), ('dizer que esconda', 'nada', dict(deixa=1, faz='Ela embrulha a pedra outra vez, mais apertado.'))]),
 'cova':      dict(nome='a cova com nome de vivo', onde='*', olho='fé', cena='Uma cova fresca com o nome de {conhecido}, que você cumprimentou este mês.', op=[
     ('cavar', '1 bloco e o luto de quem vir', dict(blocos=1)), ('avisar a pessoa', 'ela não vai rir', dict(faz='Você decora a letra da tábua, para contar direito.')),
     ('apagar o nome', 'quem escreveu volta para ver', dict(faz='A faca raspa a tábua até a madeira ficar branca.')), ('seguir', 'nada', dict(deixa=1, faz='A terra ainda está solta. O nome fica olhando a estrada.'))]),
 'trocador':  dict(nome='o velho dos caminhos', onde='longe>=3', olho='letra', cena='Um velho sentado num marco troca folha por folha. "Uma sua, uma minha. Não olho antes; você também não."', op=[
     ('trocar uma folha sua', 'a folha some da sua mão e entra no saco dele', dict(exige='folha')), ('trocar por um segredo contado', 'uma página do seu caderno, que ele passa adiante', dict(exige='pagina', faz='Ele ouve de olhos fechados e repete uma vez, sem errar.')),
     ('recusar', 'ele agradece', dict(deixa=1, faz='"Também se vive disso", diz o velho, e puxa o chapéu para os olhos.'))]),
 'fumaca':    dict(nome='a fumaça onde não há casa', onde='perigo>=2', olho='caça', cena='Fumaça de cozinha num vale que ninguém nunca lhe disse que era habitado.', op=[
     ('descer sozinho e sem arma', 'Vontade contra 26: a perna tem de obedecer', dict(teste=('Vontade', 26, dict()), so_se=1)), ('descer armado', 'eles fogem', dict()),
     ('desenhar a fumaça', 'fica no papel, e papel anda', dict(faz='Três traços: o vale, a pedra redonda, a fumaça.')), ('não ter visto', 'nada', dict(deixa=1, faz='Você olha para o outro lado, e anda.'))]),
 'bigorna':   dict(nome='a bigorna no mato', onde='*', olho='forja', cena='Uma bigorna boa, inteira, jogada barranco abaixo. Ninguém joga fora uma bigorna.', op=[
     ('levar', 'pesa 8; o próximo bloco custa 2', dict(blocos=1, cansa=2, bigorna=1, faz='Você a rola barranco acima e a amarra nas costas. O caminho fica mais comprido.')), ('bater nela uma vez', 'o som corre longe', dict(faz='Uma pancada só. O som sai limpo, atravessa o vale, e algum cachorro responde.', deixa=1)),
     ('procurar de quem é', '1 bloco', dict(blocos=1)), ('deixar', 'nada', dict(deixa=1, faz='Ela fica no mato, com o mato já subindo por ela.'))]),
 'pegada':    dict(nome='a sua própria pegada', onde='andou', olho='caça', cena='Na lama, à frente, a marca da sua bota: o mesmo cravo torto. Vai no seu rumo, e é de hoje.', op=[
     ('seguir a pegada', '1 bloco', dict(blocos=1)), ('apressar para alcançar', 'cansaço 2', dict(cansa=2)), ('mudar de cravo e de caminho', '1 de metal e 1 bloco', dict(gasta={'metal': 1}, blocos=1, deixa=1, faz='Cravo novo, trilha de cabra. A pegada segue sozinha pela estrada.'))]),
 'procissao': dict(nome='a gente de lanterna coberta', onde='noite', olho='fé', cena='Uma fila atravessa a estrada no escuro, lanternas cobertas, sem falar. A última carrega uma cadeira vazia.', op=[
     ('entrar no fim da fila', 'a noite inteira: 2 blocos', dict(blocos=2)), ('perguntar a quem vai', 'só um responde', dict()), ('apagar a sua luz e esperar', 'nada: ficam os passos', dict(faz='Você cobre a sua luz. Passam quarenta pares de pés, e a cadeira.')),
     ('seguir', 'nada', dict(deixa=1, faz='A fila fica para trás, sem um som.'))]),
}
OLHO = {   # quem lê (a mesma tabela da folha, §7.1; vale a de lá, quando está): maestria, papel, povo: basta um
 'forja': dict(maestria=('forja', 2), papel=('ferreiro', 'aprendiz'), povo=('anão',)), 'pedra': dict(maestria=('coleta', 3), papel=('mineiro',), povo=('anão',)),
 'osso': dict(maestria=('cura', 2), papel=('curandeiro', 'benzedeira', 'bruxa', 'druida'), povo=()), 'letra': dict(maestria=('arcano', 2), papel=('escriba', 'mago', 'sacerdote', 'ancião', 'nobre'), povo=()),
 'fé': dict(maestria=('fé', 2), papel=('sacerdote', 'benzedeira'), povo=()), 'caça': dict(maestria=('caça', 2), papel=('caçador', 'druida'), povo=('orc', 'meio-orc', 'goblin')),
 'manha': dict(maestria=('manha', 2), papel=('ladino',), povo=('pequenino',)),
}
