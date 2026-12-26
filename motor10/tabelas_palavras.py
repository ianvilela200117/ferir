"""tabelas_palavras.py — O QUE SOBRA NO COMANDO (as pequenas coisas): as palavras e as opções que cada comando do jogador conhece. Quem confere é o sombra.palavras, chamado numa linha no main de cada
script, antes de gastar bloco, prata ou dado: o que o comando não conhece recusa com uma frase (antes, `viagem.py volta volta` e `jeitto=manso` passavam calados).

{script: {comando: (quantas palavras livres leva, as palavras fixas que valem, as opções CHAVE=valor, como se escreve)}}. quem=ID vale em todos.
  '#' nas fixas: um número solto vale. TEXTO nas livres: o comando leva texto livre, ou confere as palavras sozinho (só as opções se conferem aqui). None nas opções: quem confere é o ato.
O que não está aqui confere sozinho, é do Mestre, ou só olha. As da masmorra e da mão na bolsa estão no tabelas_sombra.py; as ordens das únicas, em unica_gente.comando e unica_oficio.ordem."""
TEXTO = 999
_CONTRATA = {'contrata': (1, ('conta',), ('dias', 'jeito'), 'contrata ID dias=N [jeito=] [conta]'), 'favor': (TEXTO, (), ('dias',), 'favor ID dias=N "por quê"')}
_OBRA = ('blocos', 'nucleo', 'molde', 'rancor', 'reforca', 'quarto', 'capricho', 'cobre', 'talhe', 'para', 'fogo', 'runa', 'dente', 'azeda', 'solda', 'carcaca')      # (as cinco últimas: unica_oficio.COM_VALOR)
_z = lambda *cs, **k: {c: (0, k.get('fixas', ()), k.get('ops', ()), c + k.get('uso', '')) for c in cs}
_FALA = ('jeito', 'caminho', 'penhor', 'ate', 'ouvem', 'ensina')

PALAVRAS = {
    'viagem': dict(_z('ver', 'pagar', 'segue', 'volta'), ir=(TEXTO, (), ('com',), 'ir DESTINO [com=ID,ID] [devagar]'), atacar=(0, (), ('inicio',), 'atacar [inicio=longe|perto|colado]'),
                   fugir=(0, ('quebra',), (), 'fugir [quebra]'), acampa=(1, (), ('manto',), 'acampa N [manto=ID,ID]')),
    'ato': dict(_z('pecas'), comer=(TEXTO, (), (), 'comer [carga|PRATO]'), dormir=(1, ('chao',), (), 'dormir N [chao]'), trabalhar=(1, (), (), 'trabalhar N'), treinar=(2, (), (), 'treinar N ARMA'),
                descansar=(1, (), (), 'descansar N'), esperar=(1, (), (), 'esperar N'), vestir=(2, ('mesmo',), (), 'vestir ITEM [arma|arma2|escudo]'), tirar=(1, (), (), 'tirar ITEM')),
    'caca': dict(_z('ver', 'sangue', 'deixar', 'segue', 'volta'), sair=(TEXTO, (), ('alvo', 'blocos', 'com'), 'sair [ERMO] [alvo=BICHO] [blocos=N] [com=ID,ID]'), atacar=(0, (), ('inicio', 'vantagem'), 'atacar [inicio=longe|perto|colado]'),
                 coletar=(TEXTO, (), ('blocos', 'com', 'tira'), 'coletar MATÉRIA [ERMO] [blocos=N] [com=ID,ID] [tira=ID]'), fugir=(0, ('quebra',), (), 'fugir [quebra]'), conta=(1, (), (), 'conta [LUGAR]'), **_CONTRATA),
    'contrato': dict(_z('ver', 'pega'), coletor=(2, ('conta',), ('ermo',), 'coletor ID MATÉRIA [ermo=ERMO] [conta]'), **_CONTRATA),
    'mercado': dict(_z('ver'), preco=(2, (), (), 'preco BEM [N]'), comprar=(2, (), (), 'comprar BEM N (ou o id de uma peça)'), vender=(2, ('quebra',), (), 'vender BEM N|tudo (ou o id de uma peça)')),
    'oficio': dict(_z('ver'), pede=(TEXTO, (), _OBRA, 'pede PEÇA CATEGORIA [EFEITO]'), forjar=(TEXTO, (), _OBRA, 'forjar PEÇA CATEGORIA [EFEITO] [blocos=N] [nucleo=ID]'), **{'continua': (1, ('vigilia',), ('blocos', 'junto'), 'continua [OBRA] [blocos=N] [junto=ID]')},
                   larga=(1, (), (), 'larga OBRA'), consertar=(1, ('pago', 'pedra'), ('pontos', 'junto'), 'consertar ITEM [pago] [pontos=N]'), ajustar=(1, (), ('para', 'blocos'), 'ajustar ITEM [para=ID]'),
                   jornal=(1, (), ('oficio', 'junto'), 'jornal N [oficio=]'), efeito=(2, ('cheio', 'emprestado', 'perde', 'vidro'), ('contra', 'valor'), 'efeito ITEM EFEITO [cheio] [contra=]'), receita=(2, (), (), 'receita [ITEM] [EFEITO]'),
                   fecha=(1, (), (), 'fecha [OBRA]')),
    'magia_mundo': dict(_z('pacto', 'prece'), ver=(1, (), (), 'ver [PESSOA]'), estudar=(1, ('santuario', 'ermo', '#'), ('com', 'escrito', 'tumulo', 'blocos'), 'estudar FEITIÇO [com=ID|escrito=ITEM|santuario|ermo] [blocos=N]'),
                        voto=(1, (), (), 'voto VOTO'), laco=(1, (), (), 'laco ERMO'), licao=(1, (), (), 'licao FEITIÇO'), paga=(2, (), (), 'paga N [pv]'), divida=(2, (), (), 'divida N [pv]'),
                        lancar=(1, (), ('alvo', 'paga', 'com', 'pergunta', 'coisa'), 'lancar FEITIÇO [alvo=ID]'), ler=(2, (), ('paga',), 'ler O_QUÊ [ALVO]'), praga=(2, (), ('tipo',), 'praga PESSOA ["o nome"] [tipo=]'),
                        agua=(1, (), (), 'agua N'), benzer=(1, (), ('paga',), 'benzer ITEM'), tratar=(1, (), ('paga', 'e'), 'tratar PESSOA [e=OUTRA]'), jornal=(1, (), (), 'jornal N'), compra=(2, (), ('de', 'preco'), 'compra BEM N de=ID [preco=N]'),
                        improviso=(TEXTO, (), ('em', 'contra'), 'improviso COISA TAMANHO PARA "o que ele faz"')),
    'alquimia': dict(_z('ver'), pede=(TEXTO, (), ('jura', 'dono', 'fio', 'fogo'), 'pede POÇÃO CATEGORIA [fogo=]'), fazer=(TEXTO, (), ('blocos', 'nucleo', 'fogo', 'jura', 'dono', 'fio'), 'fazer POÇÃO CATEGORIA [blocos=N] [fogo=]'),
                     **{'continua': (1, (), ('blocos',), 'continua [OBRA] [blocos=N]')}, larga=(1, (), (), 'larga OBRA'), beber=(1, (), ('alvo', 'maldicao', 'atributo'), 'beber POÇÃO [alvo=ID]'), lamina=(1, (), ('cat', 'dono'), 'lamina [ITEM]'),
                     oleo=(TEXTO, (), ('cat',), 'oleo ÓLEO [ARMA]'), jornal=(1, (), (), 'jornal N')),
    'encanto': dict(_z('ver'), pede=(TEXTO, (), ('fogo',), 'pede foco FORMA CATEGORIA (ou amuleto CATEGORIA)'), fazer=(TEXTO, (), ('blocos', 'nucleo', 'reforca', 'fogo'), 'fazer foco FORMA CATEGORIA (ou amuleto CATEGORIA) [blocos=N]'),
                    gravar=(TEXTO, (), ('para', 'com', 'conta', 'blocos', 'nucleo', 'jura', 'dono', 'fio', 'fogo'), 'gravar ITEM FEITIÇO [com=ID] [conta]'), pedra=(2, ('conta',), ('com', 'blocos', 'fogo', 'conta'), 'pedra FEITIÇO CATEGORIA [conta]'),
                    runa=(2, ('conta',), ('blocos', 'fogo'), 'runa ITEM EFEITO [conta]'), **{'continua': (1, (), ('blocos',), 'continua [OBRA] [blocos=N]')}, larga=(1, (), (), 'larga OBRA'), jornal=(1, (), (), 'jornal N')),
    'tempero': dict(_z('ver'), faz=(4, (), ('blocos', 'larga'), 'faz FEITIÇO GANHO PERDA "o nome"')),
    'maldicao': dict(ver=(1, (), (), 'ver [PESSOA]'), rito=(2, (), ('paga',), 'rito PESSOA [MALDIÇÃO] [quem=ID]'), devolver=(1, (), (), 'devolver ITEM'), perdoa=(2, (), (), 'perdoa PESSOA MALDIÇÃO')),
    'fala': dict(conta=(TEXTO, (), _FALA, 'conta PESSOA DEGRAU [jeito=] [caminho=]'), pede=(TEXTO, (), _FALA, 'pede PESSOA DEGRAU "o quê" [jeito=] [caminho=]'), regateia=(TEXTO, (), ('passos', 'jeito'), 'regateia BEM|ITEM [passos=1|2|3] [jeito=] [conta]'),
                 caixa=(TEXTO, (), ('jeito',), 'caixa PEDIDO prazo|paga [DEGRAU] [jeito=] [conta]'), missao=(TEXTO, (), ('jeito',), 'missao MISSÃO [jeito=] [conta]')),
    'habilidade': dict(_z('mao', 'sobe'), copia=(TEXTO, (), ('de',), 'copia HABILIDADE de=ID [chance]'), ensina=(TEXTO, (), ('blocos',), 'ensina HABILIDADE PESSOA [blocos=N]'), talho=(TEXTO, (), ('efeito',), 'talho PEÇA [efeito=] [chance]'),
                       **{k: (TEXTO, (), (), f'{k} HABILIDADE') for k in ('esquece', 'ferro', 'licao', 'estuda')}),
    'arvore': dict(_z('pontos', 'cruzamentos'), ver=(1, (), (), 'ver [CAMINHO]'), poe=(1, ('mesmo',), (), 'poe NÓ [mesmo]')),
    'classe': dict(_z('ver', 'reconhece'), ficha=(1, (), ('mestre',), 'ficha CHAVE'), aceita=(1, (), ('voto',), 'aceita CHAVE [voto=]'), recusa=(1, (), (), 'recusa CHAVE'), prova=(1, (), (), 'prova CHAVE'), exame=(1, (), ('com',), 'exame CHAVE com=ID'),
                   segredo=(1, (), ('com',), 'segredo CHAVE com=ID'), missao=(2, (), (), 'missao [cumpre ID]'), cadeia=(0, (), ('obra',), 'cadeia obra=ITEM')),
    'dons': dict(_z('ver'), jura=(1, (), ('testemunha',), 'jura CHAVE testemunha=ID'), desfaz=(TEXTO, (), ('nucleo',), 'desfaz ano (ou nucleo=ITEM)'), vicio=(1, (), (), 'vicio CHAVE,CHAVE')),
    'evolui': dict(_z('ver', 'larga'), cumpre=(0, (), ('nome',), 'cumpre [nome="o nome"]'), treina=(0, (), ('blocos',), 'treina [blocos=N]'), volta=(TEXTO, (), ('com', 'blocos'), 'volta TÉCNICA com=ID [blocos=N]')),
    'manha': dict(ver=(1, (), (), 'ver [PESSOA]'), chance=(2, (), (), 'chance TESTE CATEGORIA'), treinar=(1, (), (), 'treinar N')),
    'missoes': {k: (TEXTO, (), (), f'{k} MISSÃO') for k in ('toma', 'entrega', 'larga')},
    'reinos': dict(_z('brasa'), ver=(TEXTO, (), (), 'ver [REINO]'), servico=(TEXTO, (), (), 'servico [PALAVRAS]'), quebrou=(TEXTO, (), (), 'quebrou N PESSOA'), regente=(TEXTO, (), (), 'regente [pede|entrega ITEM]'), anel=(1, (), (), 'anel [guarda|mostra]'), trato=(1, (), (), 'trato [paga]')),      # (variedade) os outros comandos das terras de fora conferem as palavras deles
    'reacoes': dict(_z('marcas'), **{c: (n, (), (), c + ' ' + u) for c, n, u in (      # (variedade) os efeitos e as marcas das peças
        ('ver', 1, 'IID'), ('enxerta', 2, 'DE PARA'), ('mao', 3, 'OBRA PID EFEITO'), ('terra', 1, 'IID'), ('segredo', 3, 'IID PID ["o que ele contou"]'), ('trinca', 1, 'IID'), ('paga', 1, 'IID'), ('dose', 1, 'PID'), ('raspas', 1, 'PID'), ('junta', 1, 'IID|pedra'),
        ('acorda', 1, 'IID'), ('pergunta', 1, 'PID'), ('raspa', 1, 'IID'), ('decreta', 1, 'IID'), ('presenca', TEXTO, 'IID [o que ela pede]'), ('quebrou', 1, 'PID'), ('poupa', 2, 'IID PID'), ('abre', 2, 'IID [SALA|guardado|cela|"o que é"]'), ('reparte', 1, 'IID'),
        ('escuta', 2, 'IID ["a frase"]'), ('segura', 2, 'IID PID'), ('aponta', 1, 'IID'), ('enterra', 2, 'IID MORTO (na masmorra, numa sala limpa: enterra IID)'), ('devolve', 1, 'IID'), ('nome', 2, 'IID "O NOME"'))},
        lembra=(1, ('sim', 'nao'), (), 'lembra IID sim|nao'), fiado=(3, ('segredo',), (), 'fiado IID PID VALOR [segredo]')),      # (variedade)
    'nivel': _z('ver'), 'porta': _z('ver', 'larga'), 'fio': _z('investigar'), 'cura': _z('ver'), 'bancada': dict(_z('agora'), larga=(1, (), (), 'larga [OBRA]')),
    'alma': dict(pergunta=(2, ('conta',), ('de', 'jeito'), 'pergunta PESSOA quer|nunca|deve|teme|esconde|voz [de=ALVO] [jeito=] [conta]'), olha=(3, (), (), 'olha PESSOA [conta | prova "como"]'), acusa=(2, (), (), 'acusa PESSOA [SEGREDO]'), toca=(2, (), (), 'toca PESSOA quer|teme|esconde|nada'),      # (variedade)
                 cala=(1, (), (), 'cala PESSOA'), solta=(2, ('conta',), (), 'solta PESSOA A_QUEM [conta]'), compra=(1, (), (), 'compra PESSOA'), papel=(3, (), (), 'papel PESSOA cobra|rasga|usa "o pedido"'), entre=(1, (), (), 'entre PESSOA'),      # (variedade)
                 recebe=(1, ('volta',), ('peca', 'ensina', 'n', 'a', 'em', 'bem', 'noticia', 'de', 'dias'), 'recebe PESSOA [peca=ITEM] [ensina=O_QUÊ] [n=PRATA] [a=PESSOA] [volta]'), repara=(TEXTO, (), ('k', 'peca'), 'repara PESSOA [1|2|3] [k=FARPA] [peca=ITEM] [feito]'),      # (variedade)
                 **{k: (TEXTO, (), ('em', 'bem', 'n', 'noticia', 'de', 'a', 'peca', 'dias'), f'{k} PESSOA [o que o favor pede]') for k in ('favor', 'cobra')}, descobre=(TEXTO, (), ('de', 'k'), 'descobre PESSOA [de=QUEM] [k=FARPA]'), perdoa=(1, (), (), 'perdoa PESSOA'),      # (variedade)
                 irmao=(2, (), (), 'irmao PESSOA ["o feito"]'), mestre=(TEXTO, (), ('peca',), 'mestre PESSOA [ganhou|paga|mao|nega] [peca=ITEM]'), tregua=(1, ('sim',), ('dias',), 'tregua PESSOA [dias=7 a 28] [sim]'), ama=(2, (), (), 'ama PESSOA sim|nao'),      # (variedade)
                 sonda=(TEXTO, (), (), 'sonda PESSOA pergunta|segue|isca [por=AMIGO]'), posta=(2, (), (), 'posta sinal|farpa PESSOA|pedido ID'), bocas=(1, (), (), 'bocas [NOTÍCIA]'), versao=(2, ('conta',), ('outro', 'culpa'), 'versao NOTÍCIA maior|outro=PESSOA|culpa=PESSOA|calo [conta]')),      # (variedade)
}
PALAVRAS['nucleos'] = dict({c: (1, (), (), f'{c} ID') for c in ('ver', 'olha', 'abre', 'desfaz', 'oferece', 'devolve', 'arranca', 'quebrou')}, vende=(2, ('#',), (), 'vende ID N'), da=(2, (), (), 'da ID [LUGAR]'), acorda=(2, (), (), 'acorda PEÇA [PEÇA]'), pergunta=(TEXTO, (), (), 'pergunta PESSOA ESPÉCIE'), jura=(2, (), (), 'jura PEÇA PESSOA'),      # (variedade)
                          alimenta=(TEXTO, (), (), 'alimenta PEÇA [o que ela pede]'), usa=(3, (), (), 'usa PEÇA [ALVO] [A QUEM]'), volta=(TEXTO, (), (), 'volta ESPÉCIE "o que houve"'), mestre=(0, (), (), 'mestre'))      # (variedade)
PALAVRAS['chefes'] = dict({c: (TEXTO, (), (), f'{c} K') for c in ('chefe', 'seguir', 'enganar', 'curar', 'aliar', 'rematar', 'soltar')}, chefes=(0, (), (), 'chefes'), ouvir=(TEXTO, (), (), 'ouvir PESSOA K'), coisa=(TEXTO, (), ('de',), 'coisa K [de=FERREIRO]'), enfrentar=(TEXTO, ('correia',), ('com',), 'enfrentar K [com=ID,ID] [correia]'),      # (variedade)
                          tirar=(TEXTO, ('sal',), ('de', 'com'), 'tirar PARTE [de=K] [com=ID] [sal]'), paga=(TEXTO, (), (), 'paga K [ITEM]'), tempera=(TEXTO, ('sal',), (), 'tempera K [sal]'), febre=(1, (), (), 'febre PESSOA'), ontem=(0, (), (), 'ontem'), mestre=(0, (), (), 'mestre'))      # (variedade)
