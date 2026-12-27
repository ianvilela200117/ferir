"""tabelas_quedas.py — MOTOR 10, A ETAPA DA VARIEDADE, AS TRAMAS (área 15, parte 2): CAIR SEM MORRER. Quem prende, a cela, quem divide a cela, quem visita, o papel e o serviço do credor, o osso torto e o
arrimo, as marcas na pele, a oficina perdida e as voltas dela, o degredo. O desenho: projeto/etapa_variedade/areas/15_tramas.md, seção 7. A regra em texto: projeto/etapa_variedade/regras/15_quedas.md.
Aqui só há números e frases públicas; o que é "?" mora em tabelas_segredo.TRAMAS.

AS CINCO PERGUNTAS (o DESENHO, §0):
  1. O que o jogador faz de diferente? Perdida a luta, ainda joga: diz ou cala quem é, forja para quem o prende (e reencontra a arma na estrada), estuda a guarda, escolhe a quem escrever. Cuida do osso antes que
     feche torto. Escolhe quem guarda a oficina quando vai para o degredo.
  2. Quando é ruim? A carta que chama também mostra quem não veio; a arma que abate o preço fica na mão do bando; o fiador entra na cela no lugar dele; a cinta do tronco rouba metade da noite na estrada; o papel muda de mão.
  3. Quem mais a quer? A gente do mundo cai do mesmo jeito (tramas/caidos), e paga, espera e perde igual; o rancoroso compra o papel dele; o ferreiro da praça entra na oficina vazia.
  4. Com o que combina ou briga? Com a ferida grave e o repouso, o desafeto, a farpa e a trégua, os nós e a lei de cada reino, o jornal e a oficina própria, a luta (acerto, defesa, fôlego, iniciativa).
  5. Que história conta? A do ferreiro que reconheceu o próprio martelado na mão do salteador; a de quem não foi buscar; a da mão que não fecha, e do aro que outro fez para ela."""

# ---------- os freios ----------
FREIO = dict(graves=2, entre=28, mesmo=56, ano=2, dias=28, rito=14, carta=3, tenta=3, mundo=28, vivas=6, multa=60)      # graves: quantas quedas graves cabem juntas; entre/mesmo: os dias entre dois cativeiros, e entre dois do mesmo captor; ano: quantos cativeiros cabem em 364 dias (depois disso, ele já foi vendido demais: só o roubam)
SEM_CATIVO = ('tregua', 'fala', 'guarda', 'bicho')           # a luta que acabou assim não deixa ninguém nas mãos de ninguém; em `objetivo`, só quem ficou caído

# ---------- quem prende ----------
# n: diárias do preço (None: não é por diária) · palavra: em 6, quantas vezes larga na hora com o preço pago (6: sempre; None: não se compra)
PRENDE = {
 'bando':  dict(nome='os salteadores', quem='salteadores da estrada', n=7, vigia=2, palavra=4, dizem='Rouba e larga. Mas ferreiro eles guardam.', leva='a peça mais cara das mãos ou do corpo'),
 'casa':   dict(nome='os soldados da casa', quem='soldado de casa em guerra', n=14, vigia=5, palavra=6, dizem='Soldado de casa conta cabeça. Vale troca.', leva='as armas, devolvidas na saída'),
 'jurado': dict(nome='quem jurou vingança', quem='o desafeto', n=None, vigia=3, palavra=6, dizem='Esse não quer prata.', leva='nada'),
 'dono':   dict(nome='os homens do credor', quem='capanga de credor ou de cartel', n=None, vigia=4, palavra=5, dizem='Vem buscar, não vem matar.', leva='nada'),
 'culto':  dict(nome='a gente do culto', quem='gente de culto', n=None, vigia=4, palavra=None, dizem='Desses não se volta pela porta.', leva='a peça benta e o remédio'),
}
PRECO = dict(minimo=40, calado=8, rosto=25, oficio=10, a_venda=2, guardam=4, reconhece=(1, 10), dono=1.5, peca=.5)      # rosto: a fama com que ninguém cala; oficio: a fama que mostra o ofício; a_venda: as peças sem uso que o mostram; guardam: de quem só o mostra, eles guardam 1 em 4; dono: a dívida e metade dela
VINGA = dict(rancor=60)                                      # o desafeto que ainda não perdeu para ele duas vezes só leva se o rancor é deste tamanho
CATIVO = {      # verbo: (o que faz, o que custa)
 'diz': ('dizer quem é: comida boa, preço inteiro', 'a vigia sobe 1; só na primeira noite'), 'cala': ('calar quem é: preço de diarista', 'quem o reconhecer dobra o preço; só na primeira noite'),
 'carta': ('pedir o resgate a alguém (`carta PESSOA [nao_venha]`)', 'o que ela pagar vira dívida com ela'), 'forja': ('trabalhar para eles: abate uma diária por dia', 'a cada 3 dias, uma arma a mais na estrada; a ferida não repousa'),
 'torto': ('forjar com o fio rachado por dentro', 'se descobrirem; a chance e o preço, acima'), 'olha': ('aprender o turno da guarda: a fuga fica 3 mais fácil, até 3 dias', 'o dia'),
 'conversa': ('falar com quem o guarda, e saber o que quer em troca', 'o dia'), 'atende': ('dar a quem guarda o que pede: no terceiro dia de conversa vem o sono', 'o que se pede, e o que lhe farão por isso'),
 'foge': ('tentar sair (`foge agilidade|astucia|forca [so]`), uma vez a cada 3 noites', 'se falhar, ferida leve na perna e mais guarda; se sair, a prata, a dívida e a peça tomada ficam para trás'),
 'paga': ('pagar do próprio bolso (`paga N`)', 'a prata'), 'aceita': ('dar o que a jura pede', 'o que se pede'), 'espera': ('deixar passar N dias (`espera N`)', 'os prazos correm'),
}
CARTA = dict(volta=2, paga=30, parte=15, fica=10, nos=91)    # volta: o mínimo de dias; paga: o afeto de quem paga tudo; parte: de quem manda um terço; fica: a prata com que a pessoa sempre fica
FORJA = dict(blocos=3, cada=3, torto=30, mao=3, teto=3)      # torto: a dureza de rachar por dentro sem que vejam; mao: quanto vale cada degrau da mão de forja
FUGA = dict(cd=24, vigia=2, falha=4, olhou=3, forca=10, ferido=5, grilhao=4, gazua=5)
BUSCA = dict(afeto=40, mao=4, cd=30, vigia=3, dias=2, presa=3)      # presa: em quantas falhas, uma em que quem veio também fica
GUARDA_QUER = {      # o que quem guarda quer: (a frase, o que ele faz)
 'anzol': ('um anzol de ferro para o filho, que ninguém ali sabe fazer', 'Do cravo de uma ferradura sai um anzol. Vai para dentro da boina.', '1 de metal e um bloco de forja'),
 'letra': ('uma carta à mãe, e não sabe escrever', 'Dita, para, dita outra coisa. No fim pede que se leia tudo de novo.', 'um dia, e saber escrever; quem se dizia diarista, e escreve, paga o dobro'),
 'nome':  ('aprender a escrever o próprio nome', 'Um graveto, a cinza do chão, e a mesma letra vinte vezes. No fim apaga com o pé, com pena.', 'dois dias; quatro, se você também não sabe as letras'),
}
GUARDA = dict(metal=1, ferro=5, forja=1, licoes=2, juntos=4, volta=28, avisa=182, vigia=1, cobra=20, prazo=56)      # ferro: o que o metal deles põe no preço; volta: em quantos dias se sabe o que houve com quem dormiu; avisa: por quanto tempo aquele captor não deixa a guarda falar; cobra: o que pede quem perdeu o soldo por ele
JURADO = {      # o que o jurado quer, se cabe (sorte fixa)
 'publico': 'que você diga em público que perdeu (−3 de fama)', 'peca': 'a peça de que mais gosta: {peca}', 'forja': 'a peça da desforra: a melhor que a sua mão der, entregue em mãos em 14 dias',
 'assiste': 'nada. Quer que você assista a uma coisa',
}
DESFORRA = 14
JURA_CASA = 91                                               # os dias sem forjar contra a casa que o soltou
OLHA = {      # o que se aprende preso, no segundo dia de olhar (o caderno, capítulo lugar)
 'bando': 'O pouso do bando {em}: por onde se chega sem que o cão ladre, e a hora em que metade dorme.', 'casa': 'A senha do posto {em}: a primeira palavra é sempre o nome de um cavalo.',
 'jurado': 'Onde dorme quem o prendeu {em}, e quem leva a comida.', 'dono': 'O porão da dívida {em}: o que está ali não está em livro nenhum.', 'culto': 'O lugar deles {em}: a porta de trás dá para a água.',
}
GUARDA_BICHO = 'bicho e morto não prendem ninguém'

# ---------- a cela ----------
CELA_DIAS = {2: 7, 3: 28}                                    # Belogar; fora dele, a tabela da área 12 (tabelas_reinos_vida.DETIDO)
CELA = {      # k: (o que é, o que fica, só no grau 3?)
 'cumpre': ('os dias inteiros', 'nada na pele', False), 'fiador': ('alguém com cargo, ou com 100 de prata e que lhe queira bem, responde por você: sai hoje (`fiador PESSOA`)', 'um favor devido; preso de novo em 182 dias, é ela quem entra', False),
 'obra': ('forjar de dia para a guarda: a peça Comum abate 2 dias, a Incomum 5 (`obra [incomum]`)', 'a guarda conhece a sua mão', False), 'ferro': ('a marca na mão, e sai hoje', 'a marca do ferro não sai', True),
 'troca': ('a pena vira degredo, com 7 dias para arrumar a casa', '364 dias fora daqui', True), 'nomeia': ('dar o nome de quem esconde um crime que você conhece: metade da pena cai (`nomeia PESSOA`)', 'ele entra, e a família dele não esquece', False),
}
CELA_REINO = {'r_quitania': ('obra', 'fiador'), 'r_grundar': ('cumpre', 'ferro'), 'r_mares': ('cumpre', 'troca'), 'r_orvalia': ('fiador', 'cumpre')}      # a oferta que cabe na lei de cada um (cumprir, sempre se pode)
FIADOR = dict(prata=100, afeto=20, dias=182, cargos=('senhor', 'nobre', 'capitão', 'sacerdote', 'escriba', 'ancião'))
OBRA_CELA = {'comum': dict(dias=2, abate=2, metal=1, mao=0), 'incomum': dict(dias=3, abate=5, metal=2, mao=4)}
FUGA_CELA = dict(cd=34, guarda=10, forca=10, olhou=3, gazua=5, dias=7)
PORTARIA = dict(rancor=20, sorte=(1, 6), leva=5)
CEPOS = dict(vezes=3, dias=364)                              # o terceiro cepo na mesma vila, dentro de um ano, já vem como cela
COMPANHIA = {      # quem divide a cela. abre: em quantos dias de conversa · pag: a página que fica
 'selador':  dict(nome='falsário de selos, dedos manchados', papel='ladino', abre=3, pede='um buril, escondido no pão', da='ensina a ver selo falso', pag=('hab/selo-falso', 'O selo falso tem a cera de duas cores por baixo. Ele mostrou onde olhar.')),
 'desertor': dict(nome='soldado que largou a fila', papel='guarda', abre=3, pede='que não diga onde ele dorme', da='o caminho da patrulha: 56 dias sem encontro de guarda na estrada', pag=('hab/patrulha', 'A patrulha troca no segundo sino, e quem troca olha para os pés.')),
 'devedora': dict(nome='assinou pelo irmão', papel='camponês', abre=3, pede='20 de prata para o irmão', da='lê papel: a letra miúda de cada nó seu', pag=('hab/letra-miuda', 'O que se deve está escrito em cima. O que se entrega, embaixo, e menor.')),
 'barbeiro': dict(nome='cortou quem não devia', papel='curandeiro', abre=3, pede='uma lâmina boa, quando sair', da='trata um preso por dia, sem remédio; em 7 dias de cela, ensina a quebrar o osso torto e fechá-lo reto', pag=('hab/requebra', 'O osso torto se quebra no mesmo lugar, de um golpe só, e fica quieto 21 dias.')),
 'velho':    dict(nome='está ali há onze anos, e ninguém lembra por quê', papel='ancião', abre=3, pede='que alguém pergunte ao senhor o nome dele', da='uma história do lugar que não está no livro', pag=None),
 'calada':   dict(nome='não diz o nome', papel='camponês', abre=9, pede='nada', da='nada', pag=None),
}
BARBEIRO_DIAS = 7; PATRULHA_DIAS = 56
VISITA = dict(cada=2, grato=30, rancor=20, oficina=5, marco=7, prazo=14)
VISITA_DIZ = {
 'sangue': '{n} traz comida de casa e a notícia de lá, a verdadeira.', 'grato': '{n} traz o que faltava.{x}', 'credor': '{n} oferece pagar a fiança ({v} de prata) e somar ao que você deve (`tramas.py cela aceita`). Recusar não ofende.',
 'fregues': '{n} pergunta da encomenda. A verdade ou a desculpa? (`tramas.py cela verdade` · `cela desculpa`: as duas dão {v} dias)', 'rival': '{n} senta e olha. Diz o que vai fazer com a sua freguesia. É a única hora em que responde UMA pergunta com a verdade.',
 'ninguem': 'Dois dias. Ninguém perguntou por você. O carcereiro divide o fumo.',
}

# ---------- a dívida em Belogar ----------
NO = dict(chama=28, adia=28, recusas=2, muda=(1, 8), muda_dias=28, venda=.8, pobre=20, teto=28, rancor=20, amigo=40, mercado=.9, fianca_grau=30)
PAPEL = {      # a quem o papel vai: a primeira linha que existe, com prata
 'rancor': ('quem lhe quer mal', 'só aceita a prata inteira, ou o serviço da vergonha', ('vergonha', 'calar')), 'casa': ('o senhor ou o nobre do lugar', 'pede arma ou voto; prata, só depois de 28 dias', ('lamina', 'voto')),
 'ofício': ('gente do ofício', 'pede ensino ou mão', ('ensina', 'mao_livre')), 'mercado': ('mercador', 'aceita bem no lugar da prata, a 90% do preço', ('leva', 'cobra')), 'amigo': ('quem lhe quer bem', 'rasga, ou guarda calado', ()),
}
SERVICOS = {      # abate: a prata que sai da dívida (None: a conta está no código) · pede: os papéis do credor que o pedem
 'mao_livre': dict(o_que='3 dias na bancada de quem tem o papel, sem paga (9 blocos)', pede=('ferreiro', 'aprendiz'), abate=None, custo='as peças saem com o nome do outro'), 'lamina': dict(o_que='uma arma sua, para alguém que você não conhece (`servico NÓ ITEM`)', pede=('senhor', 'ladino', 'capitão', 'nobre'), abate=None, custo='para quem: ?'),
 'ensina': dict(o_que='mostrar uma liga ou uma combinação do caderno (`servico NÓ PÁGINA`)', pede=('ferreiro',), abate=80, custo='deixa de ser só sua'), 'leva': dict(o_que='entregar um pacote fechado em outro povoado, sem abrir', pede=('mercador', 'ladino'), abate=60, custo='pode abrir (`servico NÓ abre`): o selo quebrado se nota'),
 'cobra': dict(o_que='cobrar de outro devedor (`servico NÓ PESSOA`)', pede=('mercador', 'taverneiro'), abate=None, custo='o outro lembra de você, não do credor'), 'calar': dict(o_que='não falar de uma coisa que viu, por 91 dias', pede=('sacerdote', 'escriba', 'capitão'), abate=100, custo='o segredo passa a ter você dentro'),
 'voto': dict(o_que='ficar do mesmo lado numa causa da praça', pede=('senhor', 'nobre', 'ancião'), abate=80, custo='quem perde a causa lembra'), 'vergonha': dict(o_que='servir à mesa de quem tem o papel, na taverna, uma noite', pede=(), abate=10 ** 6, custo='−3 de fama, e o lugar todo vê'),
}
SERVICO = dict(mao=9, diarias=3, cobra=(30, 60), cobra_cd=27, calar=91, ensina=(40, 80, 140, 200), lamina=28)

# ---------- a sequela e o arrimo ----------
PARTES = ('braços', 'pernas', 'tronco', 'cabeça')
ZONZO = 2        # o zumbido: até que rodada o acerto sofre (a iniciativa sozinha não pesava nada: +0,1 em 14 mil lutas)
MOLA = 2         # o fôlego que a perna de mola cobra quando segura (com 1, quem a usa ganhava 1,3 ponto no duelo de iguais: coxo, melhor que são)
SEQUELA = {
 'braços': dict(nome='a mão que não fecha', sinal='larga o copo', num=('acerto', -1), arrimo='luva de aro', materia={'metal:1': 2, 'couro:1': 1}, com='nada desarma a mão: a arma está presa a ela', custa='cada vez que segura, custa 1 de fôlego'),
 'pernas': dict(nome='a perna dura', sinal='desce a escada de lado', num=('defesa', -1), arrimo='perna de mola', materia={'metal:1': 2, 'couro:1': 1}, com='a primeira queda de cada luta não o derruba', custa='quando segura, custa 2 de fôlego; e range: −3 no andar escondido'),
 'tronco': dict(nome='a costela mal colada', sinal='respira curto antes da chuva', num=('folego', -2), arrimo='cinta de lâminas', materia={'metal:1': 2, 'couro:1': 1}, com='a primeira ferida grave no tronco, por luta, sai leve', custa='no chão se dorme vestido: a noite na estrada descansa metade'),
 'cabeça': dict(nome='o zumbido', sinal='vira a cara para ouvir', num=('iniciativa', -2), arrimo='aro de testa', materia={'metal:1': 1, 'pano': 1, 'couro:1': 1}, com='o grito e o canto que assustam ou calam não pegam nele', custa='ferro na cabeça: o raio nele, +10%'),
}
TORTO = dict(avisa=3, talvez=4, certo=7, sorte=(1, 4))       # os dias de esforço com a ferida grave aberta
ARRIMO = dict(blocos=4, mao=4, mede=3, afeto=10, preco=60, memoria=4, favor=2)
REQUEBRA = dict(mao=6)
MARCAS = {
 'ferro':   dict(nome='a mão ferrada', fecha='guarda, escriba e mercador do reino pedem mais', abre='ladino, contrabandista e preso não recusam o primeiro pedido', sai='o perdão em público do senhor que marcou, ou outra ferida grave nos braços que feche torta por cima'),
 'grilhao': dict(nome='a argola no pulso', fecha='diante do mesmo tipo de captor, coragem −2 na primeira rodada, até você soltar alguém', abre='quem já foi preso o reconhece', sai='não sai'),
}
MARCA_N = dict(ferro_mal=-6, ferro_bem=6, grilhao=-2)        # o que a marca põe na conta do pedido (um degrau é 6), e na coragem

# ---------- sem oficina ----------
FOGO = dict(blocos=6, prata=60, dias=28)
OCUPA = dict(dias=7, prata=100, rancor=1, semana=5, janela=14)
ACHA = {'encomenda': 'a encomenda pela metade', 'rascunho': 'o rascunho de uma liga, e a aprende', 'marca': 'a sua marca na bigorna'}
VOLTA_OFICINA = {
 'compra': '150 {dono} e {s} das semanas atrasadas ao lugar, {t} ao todo (`compra`)', 'desafio': '14 dias, uma peça de cada um, a de maior valor fica (`desafio`, e depois `desafio ITEM`)',
 'metade': '28 blocos de trabalho para quem entrou, em 91 dias: sócio, dois nomes na porta (`metade N`)', 'pergunta': 'esta conta não bate: 2 blocos a perguntar quem ganhou com ela, uma vez por semana ({c}% de achar quem viu); falhou, ele fica sabendo (`pergunta`)', 'prova': 'a página que mostra como a perda foi feita, diante de quem manda (`prova`): a porta volta, e quem fez não esquece', 'espera': 'quem entrou cai, morre ou muda: a porta abre 14 dias a quem pagar as semanas, que somam {s} (`espera`)',
 'refaz': 'só depois do fogo: 6 blocos e 60 de prata, em 28 dias (`refaz`)', 'outra': 'erguer nova: `oficina_propria.py ergue`',
}
VOLTA_FIADO = '; ou fiado, em 91 dias, com a oficina de penhor (`compra fiado`)'      # só aparece se quem está lá dentro aceita
SOCIO = dict(parte=.25, diz='Um quarto')                     # dois nomes na porta: o que cada venda dele deixa ao sócio, e como a tela o diz
VOLTA = dict(pergunta=2, pergunta_cd=26, rancor=30, mesa=5, compra=150, desafio=14, oficial=56, metade=28, metade_dias=91, alheia=10)

# ---------- o degredo ----------
DEGREDO = {
 'tempo': 'a data', 'perdao': 'alguém com cargo pede ao senhor por você (`degredo perdao PESSOA`): fica um favor devido', 'feito': 'cumprir de fora uma missão do lugar, com a notícia na boca de outro', 'senhor_novo': 'quem baniu caiu: os banidos voltam no mesmo mês',
 'culpa': 'outro assume a culpa (`degredo culpa PESSOA`): é crime, funciona, e quem assume sai pela porta',
}
BANE = dict(troca=364, sai=7, guarda=20, entra=22, abre=30, olha=7, culpa=60, avisa=3, folga=3)      # sai: os dias para arrumar a casa; folga: os dias de quem é solto dentro do muro que o baniu; entra: a dureza do muro à noite; abre: o afeto de quem abre a porta
ACOLHE = dict(estradas=3, bancada=56)
ACOLHIDA = {'bancada': 'a oficina dele por 56 dias, sem pagar, e um pedido depois', 'cor': 'a casa dele: e o degredo não tem mais data enquanto você a vestir'}
MUNDO_QUEDA = dict(perigo=3, paga=30, pobre=5)               # o bando que prende o mercador; o afeto de quem paga; a prata com que o ferreiro fecha a porta


def confere():
    """a tabela contra ela mesma: devolve a lista dos problemas (vazia: tudo certo)"""
    P = []
    for k, r in PRENDE.items():
        if not {'nome', 'n', 'vigia', 'palavra', 'dizem'} <= set(r): P.append(f'PRENDE {k}: falta coluna')
        if k not in OLHA: P.append(f'OLHA: falta {k}')
    for k, r in PAPEL.items():
        P += [f'PAPEL {k}: serviço {s} não existe' for s in r[2] if s not in SERVICOS]
    P += [f'CELA_REINO {r}: {k} não existe' for r, L in CELA_REINO.items() for k in L if k not in CELA]
    P += [f'SEQUELA: falta {k}' for k in PARTES if k not in SEQUELA]
    return P
