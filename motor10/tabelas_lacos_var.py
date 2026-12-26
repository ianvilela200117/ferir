"""tabelas_lacos_var.py — MOTOR 10, A ETAPA DA VARIEDADE, área 14: OS LAÇOS QUE DURAM (as listas e os números; a conta é do lacos_var.py).

AS CINCO PERGUNTAS (DESENHO, seção 0):
  1. A escolha é difícil porque os dois lados custam? A farpa tem três jeitos e dois são piores do que calar; o favor pede troco; a gratidão se cobra, se perdoa ou se deixa azedar; a trégua magoa
     alguém que você também quer; na traição, perguntar fere um inocente e calar custa o amigo.
  2. O defeito é de verdade? O irmão que entra na frente cai no seu lugar; o favor põe em risco quem o faz; o mestre fecha a porta 91 dias; a trégua falha de 5 a 40 vezes em 100, e o sinal vem antes.
  3. Há resposta e contra-jogo? O inimigo que prende o irmão antes de bater anula a frente dele; quem descobre o jeito certo tira a farpa num ato; dois sinais vistos antes de qualquer traição, e uma saída em cada motivo.
  4. O mundo usa também? O jurado do senhor e o guarda-costas do capitão entram na frente deles; senhor e capitão se traem, com sinal na rua; os casais têm as suas provas; as almas andam sem você; um segredo vaza sozinho.
  5. Alguém quer isto mais do que você, ou não quer? O mandante quer o seu amigo; o rival quer o seu freguês; quem guarda farpa com ele não quer que você perdoe o seu inimigo.
"""

# ---------- a farpa ----------
FARPA_MAX = 3; PISO = 8; PISO_SANGUE = 30; ERROS = 3; FECHA = 28; DURA = 28; DURA_VE = 3; DURA_UMA = ('esperou',); DURA_JUNTA = 3; DURA_VEZ = ('{}', 'mais um mês, e {}', '{}, e já não é de hoje'); DESAFIO = 0.35; P_DE = (2, 5); PEDIDO_FARPA = -4; PEDIDO_MENTIRA = -2; PEDIDO_IRMAO = -2; IRMAO_PEDE = (91, 280); IRMAO_PARTE = 5
ESPEROU_VENCE = ('{n} pediu a outro, e {z} foi', 'o que {n} esperava de você, {z} fez', '{n} já tem quem faça, e é {z}'); ESPEROU_OUTRO = 'outra pessoa'      # o que se vê quando o prazo de `esperou` acaba
CERTO_LEMBRA = 'veio acertar o que havia entre nós'
MES = 28; VINC_MAX = 40
LINHA_BYTES = 170; FILA_MAX = 8; FILA_DIAS = 28      # a linha da MESA: quantos bytes as da fila dividem; quantas esperam; por quantos dias espera a que não é sinal
# k: (o nome, a frase dela, [(o texto do jeito, o custo)] na ordem CERTO, MEIO, PIOR, o que ela quer (sem a regra), o prazo de quem ninguém tira, o que se vê enquanto dura: três jeitos de dizer, e um para várias pessoas de uma vez)
# o custo: blocos · prata (vai à pessoa; `ao_lugar`, ao lugar) · bem=(BEM, n) · fama · peca='some' (a peça sai do mundo), 'da' (vai à mão dela) · refaz (o mesmo pedido, sem paga) · feito (só vale com o ato já feito em cena)
FARPAS = {
 'mao_armada': ('a mão que você armou', 'a peça era sua, e quem caiu era dos meus',
    [('quebrar diante dela a arma que matou', dict(peca='some')), ('forjar de graça o ferro do túmulo (2 de metal, 4 blocos)', dict(bem=('metal:0', 2), blocos=4)), ('oferecer 10 de prata', dict(prata=10))],
    'ela não quer prata; quer que aquilo não mate mais ninguém', 182, ('{n} diz a quem passa o nome de quem forjou', '{n} mostra onde a ponta entrou, e diz de quem era a peça', '{n} pergunta alto quem é que arma a mão dos outros', 'dizem a quem passa o nome de quem forjou')),
 'esperou': ('esperou, e você não veio', 'eu esperei, e você não veio',
    [('fazer o mesmo pedido, agora sem paga', dict(refaz=True)), ('2 blocos de trabalho ao lado dela', dict(blocos=2)), ('uma desculpa bem falada', dict())],
    'ela não quer ouvir por que você não foi; quer que você vá', 91, ('{n} não pede mais nada a você', '{n} passa por você sem parar', '{n} já não conta com você', 'não pedem mais nada a você')),
 'palavra': ('a palavra que faltou', 'você deu a palavra e não cumpriu',
    [('dizer em público que faltou (fama −2) e cumprir', dict(fama=-2, blocos=1)), ('cumprir calado', dict(blocos=1)), ('prometer coisa maior', dict())],
    'ela quer que alguém ouça você dizer que faltou', 91, ('{n} chama testemunha antes de tratar com você', '{n} quer tudo escrito, quando é com você', '{n} repete a você, devagar, o que ficou combinado', 'chamam testemunha antes de tratar com você')),
 'vergonha': ('você a diminuiu à vista de todos', 'foi na frente de todo mundo',
    [('reconhecer algo dela, na mesma praça (1 bloco)', dict(blocos=1)), ('pedir desculpa a sós', dict()), ('um presente de 5 de prata', dict(prata=5))],
    'o que foi feito na praça se desfaz na praça', 182, ('{n} espera você errar em público', '{n} só fala com você de longe, e alto', '{n} ri um pouco antes de você acabar a frase', 'esperam você errar em público')),
 'mentira': ('a mentira que ela achou', 'o que mais você não me contou?',
    [('contar tudo, também o que ela não descobriu (1 bloco)', dict(blocos=1, abre=True)), ('admitir só o que ela já sabe', dict()), ('negar', dict())],
    'ela já sabe metade; o que dói é a outra metade', 56, ('{n} confere com outra boca o que você diz', '{n} ouve você e olha para quem está ao lado', '{n} pergunta duas vezes a mesma coisa a você', 'conferem com outra boca o que você diz')),
 'segredo_solto': ('o segredo dela na boca dos outros', 'eu só tinha contado a você',
    [('assumir diante de quem mais importa a ela (1 bloco)', dict(blocos=1)), ('ajudar a esconder o que sobrou (2 blocos)', dict(blocos=2)), ('dizer que foi outro', dict())],
    'há uma pessoa que ela não queria que soubesse; é a essa que você deve ir', 28, ('{n} se cala quando você chega', '{n} muda de assunto ao ver você', '{n} fecha a janela quando você passa', 'se calam quando você chega')),
 'outro_lado': ('você serviu ao outro lado', 'e para o outro você fez',
    [('recusar o próximo pedido do outro, e que ele saiba', dict(feito=True)), ('dar a ela uma peça da sua mão', dict(peca='da')), ('dizer que é só negócio', dict())],
    'ela quer ver você dizer não uma vez', 91, ('{n} cobra de você o que o outro faz', '{n} manda recado ao outro por você, sem ninguém pedir', '{n} pergunta de que lado você acordou', 'cobram de você o que o outro faz')),
 'largou': ('você a deixou no perigo', 'você correu, e eu fiquei',
    [('voltar com ela ao mesmo lugar', dict(feito=True)), ('pagar o curandeiro (5 de prata) e velar 2 blocos', dict(prata=5, ao_lugar=True, blocos=2)), ('contar a fuga como esperteza', dict())],
    'ela ainda sonha com aquele lugar, e no sonho está só', 91, ('{n} não anda mais com você', '{n} conta os que voltaram, e olha para você', '{n} escolhe a outra calçada', 'não andam mais com você')),
 'ausente': ('faz tempo que você não vem', 'esta casa ainda é sua?',
    [('ficar 3 blocos, sem outro assunto', dict(blocos=3)), ('uma carta com notícia de verdade (1 bloco)', dict(blocos=1, longe=True)), ('mandar 5 de prata', dict(prata=5, longe=True))],
    'ela não quer saber o que você fez; quer você sentado ali', 28, ('{n} olha a estrada à tarde', '{n} põe um prato a mais, e depois o tira', '{n} pergunta por você a quem chega de fora', 'olham a estrada à tarde')),
 'roubo': ('a coisa dela na sua mão', 'era minha',
    [('devolver a coisa na mão dela', dict(peca='da', a_coisa=True)), ('uma coisa igual, de categoria acima', dict(peca='da', acima=True)), ('pagar 10 de prata', dict(prata=10))],
    'não é o valor: era aquela', 28, ('{n} conta as coisas quando você sai', '{n} guarda a chave no bolso quando você entra', '{n} pôs tranca nova na porta', 'contam as coisas quando você sai')),
 'tomou': ('o que era dela foi para você', 'aquilo era meu',
    [('ceder a próxima do mesmo tipo e dizer por quê', dict(feito=True)), ('dividir a paga (5 de prata)', dict(prata=5)), ('mostrar que você é melhor', dict())],
    'ela não quer a paga; quer ter sido escolhida uma vez', 91, ('{n} mede tudo o que você faz', '{n} pergunta quanto lhe pagaram', '{n} diz que faria melhor, e por menos', 'medem tudo o que você faz')),
 'sangue': ('você matou um dos dela', 'o nome dele eu digo alto',
    [None, ('pagar o preço de sangue (30 de prata)', dict(prata=30)), ('explicar que ele mereceu', dict())],
    'não há o que tire; há o que deixe de crescer', 182, ('{n} reza alto um nome quando você passa', '{n} acende uma vela virada para a sua porta', '{n} para de falar e olha as suas mãos', 'rezam alto um nome quando você passa')),
}
# (pedaço do texto da memória, ou padrão com ^ ou $, → a farpa; lê-se nesta ordem, vale o primeiro que casa)
FARPA_DE = [('armou a mão que matou', 'mao_armada'), ('deixou o pedido de confiança', 'esperou'), ('esperei a obra para', 'esperou'), (', e a resposta foi não', 'esperou'),
            ('com ameaça', 'vergonha'), ('me pôr um pano na cara', 'vergonha'), ('ficou com a prata que era minha', 'roubo'), ('mexeu no que era meu', 'roubo'), ('tentou me roubar', 'roubo'),
            ('gazua que me abriu', 'roubo'), ('fez a gazua do furto', 'outro_lado'), (r'^armou .+ contra mim$', 'outro_lado'), (r'^não pagou', 'palavra'), ('fui embora: não aguentei', 'ausente'),
            ('faltou com a palavra', 'palavra'), ('mentiu para mim', 'mentira'), ('me largou no perigo', 'largou'), ('tomou o que era meu', 'tomou'), (r'^matou ', 'sangue'),
            ('me levou ao altar sem razão', 'vergonha'), ('espalhou o que eu contei', 'segredo_solto'), ('serviu ao meu inimigo', 'outro_lado'), ('me diminuiu na frente dos outros', 'vergonha')]
# o texto da memória que farpa_ef escreve
FARPA_LEMBRA = dict(mao_armada='armou a mão que matou {quem}', esperou='esperei, e a resposta foi não', palavra='faltou com a palavra', vergonha='me diminuiu na frente dos outros', mentira='mentiu para mim',
                    segredo_solto='espalhou o que eu contei', outro_lado='serviu ao meu inimigo', largou='me largou no perigo', ausente='faz tempo que não vem', roubo='mexeu no que era meu', tomou='tomou o que era meu',
                    sangue='matou {quem}')
# o que a farpa faz a cada DURA dias, além da frase na mesa: boca (um dos conhecidos dela lembra −1 de você), guarda (a guarda ouve, uma vez), nada (só a frase)
FARPA_DURA = dict(mao_armada='boca', palavra='boca', roubo='guarda', sangue='boca', segredo_solto='nada', esperou='nada', vergonha='nada', mentira='nada', outro_lado='nada', largou='nada', ausente='nada', tomou='nada')

# ---------- a gratidão ----------
GRATO_DE = [('devo-lhe a vida', 3), ('me achou no mato', 3), ('trouxe de volta ', 1), (r'^trouxe .+ de volta$', 3), ('não quis prata', 2)]      # só da memória de peso positivo
GRATO_VEM = 91; GRATO_AZEDA = 182

# ---------- a amizade, o favor e o troco ----------
CADA = {'amigo': 91, 'amigo do peito': 56}; IRMAO_AFETO = 85; IRMAOS = 2; TROCO = (28, 91); NAO_PEDIDO = 0.6
DE_PAPEL = {'guarda': 'ronda', 'capitão': 'ronda', 'taverneiro': 'ouvido', 'mercador': 'fundo_da_loja', 'barqueiro': 'ouvido', 'ancião': 'memoria_certa', 'escriba': 'memoria_certa', 'bardo': 'minha_versao',
            'curandeiro': 'leito_calado', 'benzedeira': 'leito_calado', 'sacerdote': 'pergunta_no_altar', 'caçador': 'trilha', 'lenhador': 'trilha', 'druida': 'trilha', 'mineiro': 'trilha', 'ferreiro': 'mao_na_bancada',
            'coureiro': 'mao_na_bancada', 'alquimista': 'mao_na_bancada', 'mago': 'olho_sem_paga', 'encantador': 'olho_sem_paga', 'ladino': 'traz_de_volta', 'senhor': 'carta_de_nome', 'nobre': 'carta_de_nome',
            'mestre de guilda': 'carta_de_nome', 'aventureiro': 'sem_soldo', 'lavrador': 'palheiro', 'pescador': 'palheiro', 'criança': 'olho_de_rua', 'aprendiz': 'olho_de_rua', 'bruxa': 'le_a_magoa'}
# k: (o que faz, o que se diz junto do nome, o risco de quem faz)
FAVORES = {
 'ronda': ('patrulha nesta semana a estrada que você escolher', 'em=ESTRADA', '1 em 8 volta ferido'),
 'ouvido': ('diz quem perguntou por você, e se um sinal que você viu é de verdade', '', '1 em 6 o citado sabe de quem saiu'),
 'fundo_da_loja': ('separa até 4 de um bem por 14 dias, ao preço de hoje', 'bem=BEM n=1 a 4 (depois: `busca`)', 'perde a venda se você não buscar'),
 'memoria_certa': ('confirma uma notícia', 'noticia=ID', 'conta a sua pergunta a um amigo'),
 'minha_versao': ('leva a sua versão de uma notícia por 4 estradas, sem trocar de boca', 'noticia=ID de=maior|outro|culpa|calo', 'se era falsa e cai, cai com você'),
 'leito_calado': ('trata as suas feridas sem prata, e por 7 dias ninguém sabe onde você está', '', 'gasta a erva dela'),
 'pergunta_no_altar': ('chama alguém do lugar ao santuário e faz a sua pergunta (metade das vezes a pessoa se cala; há quem ali nunca se cale)', 'a=PESSOA "a pergunta" [inocente]', 'o chamado lembra de você'),
 'trilha': ('diz os bichos e o que há para tirar num ermo, hoje', 'em=ERMO', 'espera parte da caça'),
 'mao_na_bancada': ('trabalha ao seu lado numa obra: o preparo do ajudante, sem a paga', '', 'vê a sua liga, e passa a sabê-la'),
 'olho_sem_paga': ('abre um "?" de matéria ou de núcleo posto na mesa', 'peca=ITEM', 'guarda uma lasca'),
 'traz_de_volta': ('busca uma peça que era sua e saiu da sua mão sem você querer, em 7 dias e mais 2 por estrada (50% de trazer, mais 5% por mão de manha, até 85%)', 'peca=ITEM', 'se falha, a guarda o pega'),
 'carta_de_nome': ('uma carta: +6 num pedido a quem o respeita, em 28 dias', '', 'se você ofende lá, a vergonha é dele'),
 'sem_soldo': ('vai com você até 4 dias, de graça', 'dias=1 a 4', 'adia o plano dele'),
 'palheiro': ('esconde uma peça sua por 28 dias: ladrão, penhora e busca não a acham', 'peca=ITEM', '1 em 10 acham o esconderijo: a peça volta a você, e fica uma farpa'),
 'olho_de_rua': ('segue alguém por 3 dias: com quem fala, a quem deve', 'a=PESSOA', '1 em 6 é pego'),
 'le_a_magoa': ('diz o jeito certo de uma farpa, de qualquer pessoa', 'a=PESSOA', 'quer saber um segredo seu'),
}
# o que a história de uma peça diz da mão do personagem (EU é o nome dele; as linhas são as do motor): TEVE_A, foi dele; LARGOU_A, saiu porque ele quis, ou ele só a guardava (vale a última)
_PERDA = r'[^:]*:(?: *(?:roubad|tomad|furtad|levad|perdid)[ao]\b|.*(?<!que )\b(?:foi (?:roubad|tomad|furtad|levad|perdid)[ao]|roubou|roubaram|tomou|tomaram|furtou|furtaram|levaram|perdeu)\b)'      # o texto livre do Mestre (`itens.py dono`): a perda se diz logo depois dos dois pontos (roubada na estrada), ou com o verbo (os salteadores levaram)
TEVE_A = (r'\bEU (?:a |o )?(?:achou|comprou|recolheu|levou|tirou|ganhou|tomou|forjou|fez|costurou|fica com|ficou com|arrematou)\b', r'\b(?:para|passa a|volta a|a) EU(?:[:.,;]|$)', r'\b(?:por|à mão de|deu a|vendeu a|devolveu a|dada a|leilão da capital a) EU\b', r'\b(?:tomada|tomado|tirada|ganhou|tomou) (?:do corpo )?de EU\b', r'\bde EU para ' + _PERDA)
LARGOU_A = (r'\bEU (?:a |o )?(?:vendeu|deu a|entregou|devolveu|deixou)\b', r'\bEU a deu\b', r'\bguarda para\b', r'\bde EU para (?!' + _PERDA + ')', r'\bEU forjou para (?!EU\b)', r'\bprometida a (?!EU\b)', r'\bpag[ao] uma? (?:favor|letra) de EU\b', r'\b(?:serviço pago|dada a(?! EU\b)|a Torre comprou|arrematada por(?! EU\b)|vendida no leilão da capital a(?! EU\b))')
BANDO_RONDA = 3; RONDA_FERE = 8; OUVIDO_SABE = 6; RUA_PEGO = 6; LOJA = (4, 14); ESCONDE = 7; TRAZ = (0.5, 0.05, 0.85, 7); TRAZ_ESTRADA = 2; PALHEIRO = (28, 10); CARTA = (6, 28); SOLDO = 4; RUA = 3
# os trocos: (o que ele pede, o que custa a você)
TROCOS = {'conserto': ('que você conserte uma peça dele, sem paga', '1 de metal ou de couro'), 'companhia': ('que você vá com ele até onde ele teme ir', 'cansaço'), 'calar': ('que você cale uma coisa que preferia contar', 'fama −1'),
          'ficar_ao_lado': ('que você fique ao lado dele, à vista de quem não gosta', 'alguém do lugar lembra −1'), 'emprestimo': ('um empréstimo de {n} de prata, por 28 dias', 'a prata, até ela voltar'),
          'receber': ('que você receba alguém dele por 7 dias', '3 de prata de comida'), 'erva': ('que você reponha a erva que gastou', '1 de remédio')}
TROCOS_SORTE = ('conserto', 'companhia', 'calar', 'ficar_ao_lado', 'emprestimo', 'receber'); EMPRESTA = (10, 20, 28, 5)

# ---------- o amor ----------
MUDO = 6; MUDO_VAI = 91; MUDO_NAO = -10; MESA_POSTA = 28; PROVA_CADA = 91
# k: (o que pede, o que o sim custa, o que o não custa)
PROVAS = {
 'a_noite': ('que você fique 3 dias em casa, sem sair', 'sim, fico (3 dias seguidos aqui, nos próximos 10; se eu faltar, farpa)', 'não posso agora (farpa)'),
 'o_que_esconde': ('a verdade sobre o que há entre você e {z}', 'conto tudo (e ele espera que eu acerte isso com {z} em 56 dias; se não, farpa)', 'não é nada (farpa)'),
 'sangue_dela': ('uma arma da sua mão para {z}, que vai usá-la mal', 'faço (5 de prata em matéria; a arma sai com o seu nome, e o que ela fizer também)', 'não faço ({z} guarda isso)'),
 'outra_terra': ('que vocês vão morar em outro lugar, longe de {lugar}', 'vamos (em até 182 dias, 14 dias seguidos morando os dois noutra terra; se não, farpa)', 'a minha vida é aqui (afeto −12)'),
 'a_crianca': ('criar um órfão do lugar', 'fica conosco (2 de prata por semana)', 'não podemos'),
 'quem_veio_antes': ('que você não mande embora quem ele amou antes', 'que fique na cidade (um dia, à mesa, a resposta dele sai torta)', 'que vá (91 dias sem conversa à mesa)'),
}
NOITE = (3, 10); TERRA = (14, 182); ACERTA = 56; MAU_USO = (14, 42); PROVA_METAL = 3      # (os dias, o prazo); o prazo do acerto; quando o parente usa mal a arma; a matéria de uma peça
CRIANCA_PRATA = 2; OUTRA_TERRA = -12; MESA_FECHA = 91

# ---------- o mestre ----------
DEGRAUS = ('à porta', 'no banco', 'na mão', 'no segredo', 'passou'); MESTRE_CADA = 28; MESTRE_FECHA = 91; MESTRE_AFETO = 20
OFICIO_DE = {'ferreiro': 'forja', 'coureiro': 'couro', 'alquimista': 'alquimia', 'encantador': 'encanto', 'curandeiro': 'cura', 'caçador': 'caça', 'mineiro': 'coleta', 'lenhador': 'coleta', 'druida': 'coleta'}
BANCO_TREINO = 6; MESTRE_TERMO = 60
COBRANCAS = {      # k: (o texto, o custo como o das farpas)
 'sem_nome': ('a melhor peça do mês sai com o nome dele, e não com o seu', dict(fama=-1, feito=True)), 'quebra': ('partir uma obra sua e dizer onde está o erro', dict(peca='some')),
 'calado': ('um ano sem ensinar a ninguém o que ele lhe mostrou', dict()), 'o_outro': ('vencer, numa obra comparada, o outro aluno, que depende disso', dict(feito=True, blocos=2)),
 'o_recado': ('levar um pedido de perdão a quem ele feriu', dict(feito=True)), 'a_vigilia': ('3 dias cuidando dele ou do fogo dele', dict(blocos=9)),
 'a_recusa': ('dizer não ao freguês mais rico que bater à sua porta', dict(feito=True)), 'a_volta': ('ensinar de graça alguém que você não escolheria (3 blocos)', dict(blocos=3, feito=True))}

# ---------- o rival ----------
RIVAL_DIA = 28; RIVAL_CADA = 28; RIVAL_LONGE = 4; RIVAL_FAIXA = (3, 6); RIVAL_FATIA = 0.5
ATOS = ('mede', 'copia', 'passa', 'cai', 'fim')
RIVAL = {      # ato: (o que se pede ou se conta, {letra: o texto}, {letra: marca3})
 'mede': ('comprar uma peça sua, para abrir e ver por dentro', {'a': 'vendo', 'b': 'não vendo', 'c': 'abrimos juntos'}, {'a': 0, 'b': -1, 'c': 1}),
 'copia': ('nada: pôs à venda, na sua praça, {peca}, do feitio de {minha}, por {n} de prata ({menos} mais barata), até você responder. O que você faz', {'a': 'baixo o meu preço (fama −1; ele recolhe a dele)', 'b': 'mudo o meu jeito (cansaço; fama +1; ele recolhe a dele)', 'c': 'provo a cópia na praça (ela se parte; ele não esquece)'}, {'a': 0, 'b': 1, 'c': -1}),
 'passa': ('nada: ofereceu-se a {freg} para fazer o que {freg} pediu a você. O que você faz', {'a': 'deixo (o pedido e a paga vão com ele)', 'b': 'disputo a obra diante de {freg} (cansaço; {ch} de ficar com ela e ganhar fama +1; senão, o pedido e a fama vão com ele)', 'c': 'aviso {freg} do defeito dele (fico com o pedido; ele guarda isso)'}, {'a': 1, 'b': 0, 'c': -1}),
 'cai': ('nada, e não vai pedir: está devendo e com a porta fechada. O que você faz', {'a': 'levanto (10 de prata)', 'b': 'compro barato {peca} (10 de prata)', 'c': 'não vejo'}, {'a': 1, 'b': -1, 'c': 0}),
}
RIVAL_PRATA = 10; RIVAL_ESPERA = 112; DISPUTA = 0.5; COPIA = 0.8      # os dias que um ato espera ter com o quê; a chance de ficar com a obra; a fração do preço da cópia

# ---------- a trégua ----------
PORTAS = {'poupado': 'você o soltou podendo matar', 'terceiro': 'o mesmo perigo quer os dois', 'o_filho': 'alguém dele vive por causa de você', 'era_falso': 'a ofensa era mentira de outro', 'cansou': 'ele cansou de perder'}
TREGUA_DIAS = (7, 28); FALHA = (0.05, 0.40, 200); MAGOA_TREGUA = -2; CANSOU = 3; IDADE_CANSA = 60; JURA_DE = ('poupado', 'o_filho'); PERDAO_R = 20

# ---------- a traição ----------
TRAI_ENTRE = 182; TRAI_PASSO = (14, 21); TRAI_VISTOS = 2; TRAI_SEMANA = 0.04; TRAI_DEPOIS = (14, 56); FALSO_CADA = 56; TRAI_ENTRADA = 60; TRAI_LONGE = 56; ISCA_DIAS = 14; SONDA_LEAL = 40; OBRAS_SEM_NOME = 3
# k: ([três sinais, nesta ordem], a saída, o ato, o depois)
TRAICAO = {
 'preso_na_divida': (['{n} vendeu uma coisa de que gostava', '{n} pagou a rodada em moeda nova', '{n} perguntou quanto vale o que você guarda'], 'quitar a dívida dele, assumi-la, ou enfrentar o credor',
                     'levou a quem lhe cobrava o que podia levar', '{n} mandou de volta metade, com uma carta'),
 'tem_um_dos_meus': (['{n} não fala mais dos seus', '{n} chegou tarde, e limpo', '{n} pediu que você não vá a um lugar, e não disse por quê'], 'buscar quem levaram', 'disse a alguém onde você estaria', '{n} apareceu, parado, para apanhar'),
 'sem_meu_nome': (['{n} corrigiu quem o elogiava por sua causa', '{n} assinou uma peça escondido', '{n} contou a sua história com ele no meio'], 'dar-lhe o nome, em público', 'levou o freguês e a obra',
                  '{n} abriu porta própria, e ainda usa o seu jeito'),
 'nao_posso_mais': (['{n} calou à mesa', '{n} devolveu um presente', '{n} foi ao altar sem dizer a ninguém'], 'parar o que você faz, ou explicar tudo', 'contou o que você fez a quem de direito', '{n} não pede perdão: pergunta se você parou'),
 'para_te_salvar': (['{n} perguntou por onde se foge daqui', '{n} escondeu uma arma sua', '{n} falou com quem lhe quer mal, às claras'], 'contar-lhe o plano, ou aceitar ajuda', 'pôs você na mão da guarda, vivo', '{n} estava certo em parte: havia gente na estrada'),
 'do_outro_lado': (['{n} tinha na bota lama de outro lugar', '{n} defendeu quem ninguém citou', '{n} pediu um dia, sempre o mesmo'], 'receber os dois, ou soltá-lo do que jurou', 'avisou o outro a tempo', '{n} manda dizer que vai se casar, e que você vá'),
 'preco_melhor': (['{n} comparou em voz alta o que você paga', '{n} tem uma peça que não explica', '{n} já não faz planos com você'], 'cobrir a oferta, ou despedi-lo com honra', 'foi embora por prata melhor', 'o novo patrão trata {n} pior'),
}
JEITOS_SONDA = ('pergunta', 'segue', 'isca')
MUNDO_TRAI = {'vende': (['{n}, {o} de {c}, anda com roupa nova em {l}', 'alguém viu {n} à noite na porta errada, em {l}'], '{n} virou as costas a {c}: {l} acordou sem {o}'),
              'cansou': (['{n} e {c} já não comem à mesma mesa em {l}', '{n} mandou a família embora de {l}'], '{n} largou {c} no meio da semana, e levou os papéis')}

# ---------- as almas andam (§5) ----------
ALMA_PRECO = (3, 10); ALMA_DECIDE = (0.5, 0.3); VAZA = ((61, 85), 2)      # (os dias entre um segredo que sai sozinho e o seguinte: 4 a 6 em qualquer ano, o peso mínimo)
# ---------- os casais do mundo ----------
CASAL = {'separa': 0.12, 'briga': 0.45}      # o resto se acerta
# ---------- a luta ----------
FRENTE_CASAS = 2; LARGOU_MEDO = -2
