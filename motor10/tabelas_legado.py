#!/usr/bin/env python3
"""tabelas_legado.py — MOTOR 10, A ETAPA DA VARIEDADE, área 16, parte 3: os aprendizes, a escola e a obra pública, a economia e o legado (o código: legado.py).      (variedade)

AS CINCO PERGUNTAS (contrato, §9)
1. O que faz de diferente: quem ele põe para dentro, o que ensina e o que esconde, o que o aprendiz o vê fazer (e repete sozinho depois), o que escreve e a quem deixa antes de morrer,
   a obra que muda um povoado e o preço de praça que ele segura ou sobe.
2. Quando é ruim: o aprendiz aprende o pior dos atos dele; o dia em que passa o mestre custa fama ou o rapaz; a obra cobra de alguém; a peça alta sem cuidado perde a voz; o testamento
   deixa quem ficou de fora magoado; o que ele não escreveu morre com ele.
3. Quem mais quer: o rival que leva quem sai calado, o mercador que estocou antes, os outros mestres que também tomam aprendiz, o herdeiro e os esquecidos.
4. Combina e briga: a lição `nome` abre o dia; vender muito dá conduta `da`/`cobra`; a balança trava o vento; a escola baixa o preço da peça que ele mesmo vende.
5. Que história conta: a de um homem que se reconhece no que o outro faz, e a de quem herdou uma frase que não escolheu.
"""

# ---------- o que ele faz e o aprendiz vê (D15.1). ATO: (a frase que o aprendiz repete · o ditado · quem diz bem · quem diz mal) ----------
ATOS = {
    'da': ('"o ferro é para quem precisa"', 'de graça, só o ferro dele', ('lavrador', 'guarda', 'ancião'), ('mercador',)),
    'cobra': ('"quem quer, paga"', 'barato sai de outra forja', ('nobre', 'mercador'), ('lavrador', 'taverneiro')),
    'recusa': ('"essa eu não faço"', 'nem ele quis fazer', ('sacerdote', 'ancião', 'escriba'), ('capitão', 'senhor')),
    'cala': ('"o que se passa no fole fica no fole"', 'pergunte ao ferreiro, e ouça a chuva', ('ladino', 'bruxa'), ('guarda', 'escriba')),
    'refaz': ('"volta aqui que eu faço de novo"', 'o segundo é que presta', ('ferreiro', 'coureiro', 'aventureiro'), ()),
    'mata': ('"quem pede lâmina sabe para quê"', 'faz a espada e o enterro', ('aventureiro', 'capitão'), ('sacerdote', 'curandeiro')),
}
# os dois que passam por cima de todos (D18.2): quem disse em voz alta, e quem assinou e se soube
ACIMA = {'ensinou': ('ensinou até sobrar', ('ferreiro', 'criança', 'ancião'), ()),
         'olha_mao': ('olha de quem é a mão', (), ('ferreiro', 'coureiro', 'encantador', 'alquimista'))}

# ---------- os sonhos (D15.2) ----------
_SONHO = {'passar': 'passar livro aprender', 'porta': 'oficina terra mesa lucro cargo', 'obra': 'obra saber_morte sepultura cancao', 'nao_quer': 'partir volta livre amor_mudo',
          'ferro_de_matar': 'cair fera muralha capa de_verdade', 'nome_limpo': 'nome_limpo nome_casa verdade coroa', 'ficar': 'casa_cheia quieto dever_nada esperar ensinar ultimo largar',
          'arado': 'bicho_meu de_pe perdao voz_deus'}
SONHO_DE = {q: s for s, L in _SONHO.items() for q in L.split()}      # as 36 chaves de `quer` da alma, cada uma uma vez
# sonho: (o sinal, antes do "?" sair · o que pede · rótulo do sim · rótulo do não)
SONHOS = {
    'passar': ('mede a peça dele contra a sua, de noite', 'que o senhor olhe a obra dele e diga a verdade', 'dizer a verdade: ele ganha um passo, e em paz', 'dizer que está boa: ele começa a errar de propósito (8 semanas sem render)'),
    'porta': ('desenha uma placa na cinza', '150 de prata emprestados, para abrir porta', 'emprestar 150 de prata (voltam em um ano, se ele os tiver); ele pode abrir porta quando você quiser', 'não emprestar: ele vai embora com quem emprestar'),
    'obra': ('guarda um ferro velho num pano', 'refazer, com o senhor, a peça de quem morreu (9 blocos e 1 metal Raro)', 'refazer com ele (1 metal Raro agora, e depois 9 blocos pesados dos dois): feita, ele fica até você o mandar embora', 'deixar que ele faça sozinho: queima os braços, e passa 4 semanas sem render'),
    'nao_quer': ('trabalha bem, sem olhar', 'que o senhor diga à família que ele não serve', 'dizer: ele vai embora ser outra coisa, e volta um dia', 'calar: ele fica, leva a mal, vira ferreiro ruim e homem amargo (não aprende mais)'),
    'ferro_de_matar': ('pergunta onde a malha é fraca', 'que a primeira arma seja dele, afiada', 'deixar (2 de metal comum da sua carga): ele leva; em 28 dias alguém morre, ou ele volta ferido e leva a mal', 'negar: ele faz assim mesmo, às escondidas, se houver 2 de metal comum na sua carga, e o cabo mostra a sua mão (fama -1); sem o metal, ele leva a mal'),
    'nome_limpo': ('assina com um nome que não é o dele', 'que a peça da feira leve o nome de verdade da família', 'pôr o nome: metade de quem está aqui vira a cara para ele, a outra metade passa a gostar mais dele', 'negar: assina assim mesmo, com o seu sinal embaixo (fama -1)'),
    'ficar': ('arruma a sua cama', None, None, None),
    'arado': ('some quando a obra é arma', 'não fazer arma nunca', 'aceitar: só fará ferramenta, e a vila come melhor (2% a mais)', 'obrigar: ele faz uma, sem defeito (se houver 2 de metal comum na sua carga), e vai embora no dia seguinte'),
}
SINAL_VIU = 2          # o "?" do sonho sai quando o sinal já apareceu duas vezes

# ---------- as lições (D15.3): (nome na tela, o que ele passa a fazer, o que custa ao mestre) ----------
LICOES = {
    'fogo': ('o fogo', 'aprende mais depressa (mais 2 de prática por semana)', 'nada além dos blocos'),
    'malho': ('o malho', 'faz uma peça Comum por semana, com 2 de metal comum da sua carga (arma; ou ferramenta, se não quer fazer arma); mostra o talento dele', 'o metal'),
    'segredo': ('o segredo', 'recebe uma página do seu caderno, e aprende mais depressa', 'a página passa a ter dois donos'),
    'balança': ('a balança', 'atende o balcão com você fora, sem paga de caixeiro', 'ele aprende quanto você ganha: com o balcão de pé, 3 de prata por mês para ele, ou mágoa'),
    'nao': ('o não', 'o curioso que quer copiar uma página não passa do balcão com ele em casa', 'um dia ele diz não a uma ordem sua, na frente do freguês'),
    'erro': ('o erro', 'não herda o seu vício de ofício, e a obra dele não sai tosca', 'você conta a peça que mais lamenta, e ela fica no caderno dele'),
    'nome': ('o nome (só depois de três)', 'assina a própria obra (o sinal na peça é o dele, e não o seu)', 'abre o dia em que ele passa o mestre'),
}
NUM_PERTO = ('um freguês pede "o rapaz", e não você', 'ele corrige o seu fogo sem perceber', 'ele esconde uma peça quando você entra')

# ---------- o dia em que ele passa (D15.4) ----------
DIA = {
    'a': 'levantar o pano na praça e dizer que é melhor: fama -2; ele ensina você de volta (20 de prática, e uma página se ele tiver alguma nova); abre o quinto nível da casa',
    'b': '"está boa, faz outra": nada agora; ele leva a mal, e em 28 a 91 dias vai embora',
    'c': 'pôr o seu sinal na peça dele: fama +3, a peça é sua; ninguém mais sabe. Se um dia se souber (2% por semana, e certo quando ele tiver nome): até -6 de fama, ele leva a mal, os aprendizes vão embora, e a casa não chega mais ao quinto nível',
    'd': 'os dois, a mesma peça, à vista de todos (4 metal comum): quem perder entrega a melhor ferramenta; se for você, {aposta}fama -2',
}
PANO = 'há uma peça na bancada, com um pano por cima, e ele varre o que já está varrido'

# ---------- a escola (D16) ----------
LEIS = {'entra': ('paga', 'precisa'), 'ensina': ('tudo', 'porta'), 'jura': ('nada', 'casa')}
LEIS_DIZ = {'paga': 'quem paga entra (20 de prata por aluno)', 'precisa': 'quem precisa entra (3 de prata por semana de pão, por aluno)',
            'tudo': 'ensina-se tudo (saem com mão de Treinado)', 'porta': 'ensina-se até a porta (saem com mão de Iniciante)', 'nada': 'não se jura nada (saem para quem pagar: na guerra, cada turma arma o lado mais rico com três lanças)',
            'casa': 'jura-se a frase da casa (a cada turma, a praça diz que você responde; e 1 vez em 4 alguém quebra a jura, e vêm cobrar de você: fama -1)'}
ESCOLA = dict(prata=600, blocos=30, turma=182, alunos=3, mao=4, paga=20, pao=3, por_formados=6, passo=.05, teto=.15, sem_mestre=28, quebra=.25)

# ---------- a obra pública (D16). nome, prata, matéria, blocos, o que muda, quem perde ----------
PUBLICA = {
    'poco': ('o Poço de Ferro', 200, {'metal:0': 6, 'madeira:0': 4}, 14, 'a comida dali rende 8% a mais, e a fome e a seca de lá andam menos', 'o taverneiro dali, que vendia água'),
    'ponte': ('a Ponte Ferrada', 500, {'metal:0': 10, 'madeira:1': 12}, 30, 'uma estrada dali com 1 bloco a menos, que chuva e frente não fecham', 'a guerra dali passa por ela'),
    'portao': ('o Portão', 300, {'metal:1': 8}, 20, 'o lugar resiste 1 a mais', 'quem vier tomá-lo'),
    'balanca': ('a Balança da Praça', 120, {'metal:1': 2}, 8, 'naquela praça nenhum bem passa de 1,7 nem cai de 0,6 vezes a base', 'os mercadores dali'),
    'forja_povo': ('a Forja do Povo', 250, {'metal:0': 6, 'madeira:0': 4}, 18, 'o lugar ganha 1 nível de oficina (até o 2)', 'você: todo ferreiro dali passa a ter a mesma bancada'),
    'muro': ('o Muro dos Nomes', 60, {'metal:0': 3}, 10, 'os mortos pela sua arma e os que ela salvou, no mesmo muro', 'você: fama -2'),
}
POR_BLOCO = 6; LUGAR_PAGA = .7

# ---------- os ventos (D17.3): nome, o que o mundo vê (o preço), a resposta ----------
VENTOS = {
    'fome_de_ferro': ('o metal subiu', 'metal', 1.25),
    'carvao_caro': ('o carvão sumiu do balcão', 'carvão', 1.5),
    'sucata': ('há ferro velho demais à venda', 'metal:0', .7),
    'moda': ('todo mundo quer o mesmo corte', None, 1.0),
    'requisicao': ('o senhor manda buscar metal', None, 1.0),
}
RESPOSTAS_VENTO = {'fome_de_ferro': ('segurar', 'acompanhar', 'subir'), 'requisicao': ('entregar', 'esconder', 'forjado')}

# ---------- o testamento e a lei da terra (D18.1) ----------
TESTA = {'oficina': 'a casa', 'livro': 'o livro (as páginas escritas)', 'martelo': 'o martelo'}
LEI_DA_TERRA = {'r_hoje': 'parente', 'r_quitania': 'parente', 'r_grundar': 'mao', 'r_mares': 'presente', 'r_orvalia': 'parente'}

NUM = dict(blocos_semana=8, por_bloco=2, licao=6, obra=9, max_licoes=5, perto=14, dia=.04, segredo=.02, fama=10, cuidado=182, aviso=14, sono=(3, .1), acorda=182, vento=(.6, 1.8), ventos=2,
           vento_dias=56, segura=28, viu=5, ouve=20, pede=91, fogo_novo=40, paginas=4, arca=50, fim_perto=3)

NUM_FORJA = 3     # os blocos pesados de entregar o metal já batido
CUSTA_VENTO = {'segurar': 'o preço velho por 28 dias: ganha menos, e a praça lembra bem', 'acompanhar': 'o preço dos outros', 'subir': 'mais 15% no que vende, e a praça lembra mal'}
NUM_ACHA = .2      # a chance de acharem o metal escondido (a tela a diz antes)
