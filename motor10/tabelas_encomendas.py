"""tabelas_encomendas.py — MOTOR 10, A ENCOMENDA COM HISTÓRIA: os números e os textos (a regra mora no encomendas.py).
Quem pede é gente do Livro, por um motivo que o estado já guarda (o inimigo dela, a frente que aperta o lugar, o filho que vai para a guarda, o doente de casa, o morto que a família não esquece). A paga sai da bolsa DELA
(prata não nasce), e a peça entregue MUDA alguma coisa: dias depois o dado diz o que ela fez, e a notícia corre com o nome de quem forjou."""

MAO = 2                         # chega a quem tem mão de Iniciante num destes ofícios (a primeira vem logo que a mão sobe)
OFICIOS = ('forja', 'couro', 'alquimia', 'encanto')
INTERVALO = (9, 18)             # os dias entre o fim de uma e o pedido da outra (uma aberta por vez)
PRIMEIRA = (2, 6)               # a primeira, contada da primeira alvorada com a regra (dá 3 a 7 dias depois do nascimento, ou da entrada)
PRAZO = 14                      # os dias para entregar (o modelo que tem pressa diz o dele: `prazo`)
ALCANCE = 3                     # até quantas estradas o recado anda: vale o lugar mais perto em que alguém tenha motivo (em metade dos lugares do mundo não há motivo nenhum à porta de quem forja, costura ou grava)
RESPOSTA = 5                    # os dias para dizer sim ou não na caixa
CHANCE = 0.5                    # a categoria que se pede é a maior em que a mão dele, descansada, acerta pelo menos esta parte das vezes (a mesma régua da "bancada de agora"; a Comum se pede sempre)
PAGA = 0.7                      # a paga da PEÇA: esta parte do valor de tabela (a loja paga de 0,4 a 0,6)
PAGA_BEM = 0.9                  # a paga da poção, do frasco e da pedra (a loja paga de 0,6 a 0,8)
CRIANCA_PEDE = 7                # a criança também pede (pelo doente de casa, e de graça), a partir desta idade, na conta dos humanos: e o pedido diz que é criança
FILHO_ANOS = (14, 30)           # "O filho que vai": a idade de quem sai pela estrada, na conta dos humanos (o elfo de 80 conta 16)
BOLSA = 0.6                     # ninguém gasta mais que esta parte da bolsa numa encomenda: é ela que decide a categoria que a pessoa pede
PAGA_MIN = 0.5                  # se 60% da bolsa não chega nem a esta parte da paga, a pessoa não pede em prata: pede fiado (paga em laço e em memória)
MELHOR = 0.15                   # cada categoria acima da pedida soma isto à chance do desfecho bom (e não à paga)
FIADO = 3                       # de graça: o peso do fato bom na memória de quem recebe (com paga: 1)
FALHA = -2                      # aceitou e não entregou
FAMA = dict(entrega=1, bom=1, luto=1, nome=1, furto=2)      # a fama: ao entregar; ao desfecho bom; a mais no luto e na peça com o nome dele; e a que se PERDE se a guarda acha a peça do furto
NOME_FAMA = 10                  # "A peça com o seu nome": chega com esta fama, ou com uma receita própria que já corre o mundo (a 5ª obra dela)
FIM_NA_MESA = 7                 # por quantos dias a mesa ainda conta o último desfecho

# o que cada história pede, por ofício: ('peca', molde do oficio.molde), ('bem', nome, quantos), ou ('pedra', os feitiços que servem, do melhor para o pior): a pedra é do primeiro que a pessoa SABE e que cabe na
# categoria; quem não sabe nenhum deles recebe pedido de amuleto (ninguém pede o que a mão dele não faz). A categoria vem da bolsa de quem pede e da mão de quem faz
PEDE = {
    'vinganca': dict(forja=('peca', dict(tipo='arma')), couro=('peca', dict(tipo='armadura', material='couro', cobre=['tronco'])), alquimia=('bem', 'brasa', 2), encanto=('pedra', ('seta', 'lança-de-fogo', 'raio', 'bola-de-fogo', 'prender', 'medo'))),
    'guarda':   dict(forja=('peca', dict(tipo='escudo')), couro=('peca', dict(tipo='armadura', material='couro', cobre=['tronco', 'braços', 'pernas'])), alquimia=('bem', 'cura', 3), encanto=('pedra', ('escudo', 'guarda', 'bênção', 'prender', 'seta', 'lança-de-fogo', 'raio', 'bola-de-fogo', 'medo'))),
    'filho':    dict(forja=('peca', dict(tipo='armadura', material='malha', cobre=['cabeça'])), couro=('peca', dict(tipo='armadura', material='couro', cobre=['tronco'])), alquimia=('bem', 'cura', 2), encanto=('pedra', ('escudo', 'guarda', 'bênção', 'medo'))),
    'doente':   dict(alquimia=('bem', 'cura', 2)),
    'gazua':    dict(forja=('peca', dict(tipo='gazua')), alquimia=('bem', 'fumo', 2)),
    'luto':     dict(forja=('peca', dict(tipo='arma')), couro=('peca', dict(tipo='armadura', material='couro', cobre=['tronco'])), encanto=('pedra', ('bênção',))),
    'lado':     dict(forja=('peca', dict(tipo='arma')), couro=('peca', dict(tipo='armadura', material='couro', cobre=['tronco']))),      # (variedade)
    'nome':     dict(forja=('peca', dict(tipo='arma')), couro=('peca', dict(tipo='armadura', material='couro', cobre=['tronco'])), alquimia=('bem', 'fogo', 2), encanto=('pedra', ('seta', 'escudo', 'lança-de-fogo', 'raio', 'bola-de-fogo', 'prender', 'medo', 'bênção', 'guarda'))),
}
# peso: a chance relativa quando o motivo existe · base: a chance do desfecho bom com a peça pedida · sem: a mesma sem peça nenhuma (recusou, ou passou o prazo) · dias: quando o desfecho cai · prazo: os dias para entregar, se não forem os PRAZO
MODELOS = {
    'vinganca': dict(peso=3, dias=(3, 7), titulo='A lâmina da conta velha', pede='uma peça para acertar contas com {alvo}',
                     conta='"{fato}": é o que {de} conta de {alvo}, e cansou de esperar pela guarda'),
    'guarda':   dict(peso=3, dias=(3, 6), base=0.55, sem=0.25, titulo='A guarda sem escudo', pede='equipar a patrulha contra {frente}', conta='a patrulha de {de} sai contra {frente}, e metade vai de pau na mão'),
    'filho':    dict(peso=2, dias=(8, 16), base=0.90, sem=0.70, titulo='O filho que vai', pede='uma proteção para {alvo}, que sai pela estrada', conta='{alvo} sai com quem for, com peça ou sem peça; {de} não dorme'),
    'doente':   dict(peso=2, dias=(1, 2), prazo=5, base=0.95, sem=0.55, titulo='A febre de casa', pede='remédio de verdade para {alvo}', conta='{alvo} não levanta da cama desde ontem'),
    'luto':     dict(peso=2, dias=(3, 8), base=0.65, sem=1.0, titulo='O nome do morto', pede='uma peça com o nome de {alvo}', conta='{alvo} morreu, e {de} não quer que o nome suma'),
    'gazua':    dict(peso=1, dias=(4, 9), base=0.70, sem=1.0, titulo='A chave perdida', pede='abrir a própria casa, porque perdeu a chave', conta='diz que perdeu a chave de casa'),
    'nome':     dict(peso=1, dias=(5, 12), base=0.60, sem=1.0, titulo='A peça com o seu nome', pede='ter uma peça da sua mão', conta='ouviu falar do seu nome, e quer a estrada sabendo quem fez a peça'),
    'lado':     dict(peso=1, dias=(5, 12), base=0.60, sem=1.0, titulo='A peça de um jeito próprio', pede='uma peça para quem {fato}', conta='alguém que {fato} bate à porta'),      # (variedade)
}
PRESO = 0.35                    # na história da gazua, a chance de a guarda achar a peça e saber de quem é a mão
FURTO = (0.25, 150)             # o que o ladrão leva da vítima: esta parte da bolsa, até tanto (sai de uma bolsa e entra na outra: prata não nasce)
MARCA_OLHAR = 60                # com Empatia ou Percepção disto para cima, o pedido traz o que o rosto disse (a mentira aparece antes de aceitar)
