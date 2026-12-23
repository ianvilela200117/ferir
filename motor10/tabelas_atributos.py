"""tabelas_atributos.py — MOTOR 10, A ETAPA DOS ATRIBUTOS: TODOS os números dos doze atributos (o contrato: projeto/etapa_atributos/DESENHO.md; as regras: o capítulo dos atributos).

OS DOZE, em quatro grupos: os seis de antes (Força, Agilidade, Vigor, Vontade, Percepção, Afinidade), na ordem de antes, e os seis novos (Inteligência, Sabedoria, Carisma, Astúcia,
  Empatia, Sorte). Fora da luta e da obra, o atributo vale o bônus 5 + (atributo − 50) ÷ 5 e os dados (1d6 a cada 10 acima de 40: tabelas.PESO_NOVO); na luta, a conta dela; na obra (a Lei do Valor em quatro partes), a régua dela: tabelas_oficio.bonus_parte. Os novos NÃO entram na luta, no PV, no fôlego, na iniciativa, na firmeza nem no preço de tabela.
AS PORTAS NOVAS: onde um atributo novo entra. "Soma por cima" é um termo a mais, (atributo − 50) ÷ 5 para baixo, de −4 a +10: com 50, nada.
O MUNDO DOS DOZE: a regra nova vale no save que passou pela entrada (`atributos.py entrada`; o marco mundo.oculto['entrada/atributos']) e no mundo que o gera.py faz desde já.
  No save de antes (e na vila de teste que os bancos copiam), tudo segue como hoje: os seis novos se leem 50, o ponto do nível vai ao par, ninguém ganha uso.
O CAMINHO LARGO: o ponto do nível vai a um dos TRÊS atributos do caminho do feito que fechou o nível (dentro da metade e do teto 100).
O USO: cada atributo tem um treino (treino_at.X); quem faz, treina; o ponto vem quando o treino chega ao CUSTO do valor de agora, que dobra a cada 10.
  O uso mora à parte (marca.uso), como a subida (marca.postos); os dois contam onde o atributo conta (na obra da forja e do couro também: tabelas_oficio.PARTE_ATRIBUTOS).
Mudar os atributos é mudar esta página e rodar `provas_atributos.py` (o `provas_mundo.py` também o roda).
"""
import math
import tabelas as T

ANTIGOS = list(T.ATRIBUTOS[:6])             # os seis de antes (a luta, a lei, o corpo)
NOVOS = list(T.ATRIBUTOS[6:])               # os seis novos (as portas)
GRUPOS = (('CORPO', ('Força', 'Agilidade', 'Vigor')), ('MENTE', ('Inteligência', 'Sabedoria', 'Percepção')),
          ('PRESENÇA', ('Carisma', 'Astúcia', 'Empatia')), ('ESPÍRITO', ('Vontade', 'Sorte', 'Afinidade')))
PADRAO = 50                 # o valor que se lê de um atributo novo que a pessoa ainda não tem (o save de antes da entrada): o mediano
TETO = 100                  # o teto do atributo (a subida e o uso)
MARCO = 'entrada/atributos'     # o marco no mundo.oculto: o dia em que a regra dos doze passou a valer neste save

# ---------- a soma por cima ----------
MEIO = 50                   # o atributo que não soma nada
PASSO = 10                  # cada 10 acima (ou abaixo) do meio: ±1
POR_CIMA_MIN, POR_CIMA_MAX = -2, 5


def por_cima(v):
    """(atributo − 50) ÷ 5, para baixo, de −4 a +10 (sem o peso novo: ÷ 10, de −2 a +5): o termo que um atributo novo soma por cima do que já existe"""
    if T.PESO_NOVO: return max(2 * POR_CIMA_MIN, min(2 * POR_CIMA_MAX, T.bonus(v) - 5))      # (o peso, turno 41) o dobro: (atributo − 50) ÷ 5, de −4 a +10
    return max(POR_CIMA_MIN, min(POR_CIMA_MAX, math.floor((v - MEIO) / PASSO)))


# ---------- o caminho largo: os três de cada caminho (o ponto do nível) ----------
TRIOS = {'fio': ('Agilidade', 'Força', 'Astúcia'), 'haste': ('Força', 'Vigor', 'Percepção'), 'peso': ('Força', 'Vigor', 'Vontade'), 'tiro': ('Agilidade', 'Percepção', 'Vontade'),
         'forja': ('Força', 'Vigor', 'Percepção'), 'couro': ('Agilidade', 'Vigor', 'Percepção'), 'caça': ('Percepção', 'Agilidade', 'Sabedoria'),
         'coleta': ('Percepção', 'Vigor', 'Sabedoria'), 'comércio': ('Carisma', 'Astúcia', 'Percepção'), 'cura': ('Sabedoria', 'Empatia', 'Vontade'),
         'encanto': ('Afinidade', 'Inteligência', 'Vontade'), 'arcano': ('Inteligência', 'Afinidade', 'Vontade'), 'alquimia': ('Inteligência', 'Sabedoria', 'Afinidade'),
         'manha': ('Agilidade', 'Astúcia', 'Percepção'), 'fé': ('Vontade', 'Sabedoria', 'Carisma'), 'verde': ('Sabedoria', 'Vigor', 'Percepção'),
         'pacto': ('Vontade', 'Afinidade', 'Astúcia'), 'estrada': ('Vigor', 'Percepção', 'Sabedoria'), 'luta': ('Força', 'Vigor', 'Vontade')}
PAR_ARMA = {'fio': ('Agilidade', 'Força'), 'haste': ('Força', 'Vigor'), 'peso': ('Força', 'Vigor'), 'tiro': ('Agilidade', 'Percepção')}      # o uso da luta: o par da arma e a Vontade


def trio_luta(caminho):
    """os três que a luta treina: o par da mão da arma e a Vontade (sem arma: Força, Vigor, Vontade)"""
    return PAR_ARMA[caminho] + ('Vontade',) if caminho in PAR_ARMA else TRIOS['luta']


PTS_NOVOS = {'Inteligência': .02, 'Sabedoria': .02, 'Carisma': .02, 'Astúcia': .02, 'Empatia': .02, 'Sorte': 0.0}      # o que cada nível dá aos novos na gente gerada (o molde dos novos);
                            # a Sorte não sobe pelo nível do molde: só pelo uso (o achado), pela missão e pelo cânone
PADRAO_BASE = 45            # o atributo novo da pessoa GERADA para a luta (pessoas.padrao: sem dado), mais os pontos do nível pelo molde dos novos

# ---------- o uso (A2a): o treino de cada atributo e o preço de cada ponto ----------
CUSTO_50 = 60               # o treino que leva de 50 a 51 (afinado pela AT4: o ferreiro de 4 blocos por dia, um ano: a Percepção de 45 chega a 62, a Força de 68 sobe 5)
CUSTO_DOBRA = 10            # o custo dobra a cada tantos pontos (30 em 40, 60 em 50, 120 em 60, 240 em 70, 480 em 80, 960 em 90)


def custo(v):
    """o treino que leva o atributo de v a v + 1 (pelo uso)"""
    return max(1, round(CUSTO_50 * 2 ** ((v - 50) / CUSTO_DOBRA)))


TETO_USO = 100              # o uso não leva atributo acima disto
LUTA_MAX = 6                # a luta treina 1 por rodada em que a pessoa esteve, no máximo isto por luta, em cada um dos três
ESCOLHA = 2                 # escolher um efeito da peça, pôr a receita: Inteligência, 2 por escolha
NEGOCIO = ('Carisma', 'Astúcia')        # vender e comprar: 1 em cada, por dia de negócio (não por peça)
ESTUDO = ('Inteligência', 'Empatia')    # o estudo, o ensino com um mestre
PRECE = ('Sabedoria', 'Vontade')        # a prece, o rito, a cura
FONTES = dict(bancada='a bancada', escolha='a escolha', estrada='a estrada', coleta='a coleta', caça='a caça', luta='a luta', treino='o treino', estudo='o estudo',
              prece='a prece', negocio='o negócio', fala='a conversa', teste='o teste', achado='o achado', retro='os dias vividos')       # de onde veio (a linha da MESA)
MESA_MAIS = 409             # bytes: o máximo que a MESA do personagem ganha com os doze (0,4 KB; a meta AT8 mede no mundo/ depois da entrada)

# ---------- as portas (a seção 2 do desenho) ----------
RECEITA_HOJE = 4            # a receita do jogador (marca.receita) não tinha teto: a etapa põe este para o mediano (a do Ferord tem 3), e a Inteligência mexe nele
RECEITA_PASSO = 20          # a Inteligência: a receita guarda o de hoje mais (Inteligência − 50) ÷ 20 (para cima ou para baixo)...
RECEITA_MIN = 2             # ... e nunca menos que isto
ESTUDO_PCT = 0.02           # o estudo: os blocos caem 2% por ponto de Inteligência acima de 50...
ESTUDO_MAX = 0.40           # ... até 40% (o ensino com um mestre: a Empatia soma por cima no teste e nos blocos)
SONO_PASSO = 20             # a Sabedoria: acampar e dormir no chão tiram 1 de cansaço a mais por bloco a cada 20 acima de 50
ESTRAGA_PASSO = 20          # a Sabedoria: a comida da carga estraga 1% a menos por dia a cada 20 acima de 50
ESTRAGA_PCT = 0.01
VENDA_PASSO = 5             # o Carisma: a loja paga 1% a mais a cada 5 acima de 50...
VENDA_PCT = 0.01
VENDA_MAX, VENDA_MIN = 0.10, -0.05      # ... até +10% (abaixo de 50, a menos, até −5%); a prata sai da loja, nunca nasce
PAGA_PASSO = 10             # o Carisma: a paga que o companheiro pede cai 5% a cada 10 acima de 50 (até −25%)
PAGA_PCT = 0.05
PAGA_MAX = 0.25
FAMA_CARISMA = 70           # o Carisma 70 ou mais: o fato bom que a cena grava pesa +1
COMPRA_PASSO = 5            # a Astúcia: os 10% a mais da loja caem 1% a cada 5 acima de 50 (até 0%)
COMPRA_PCT = 0.01
TRATA_DIA = 0.5             # a Sabedoria de quem trata: cada passo da soma por cima vale meio dia de repouso no tratamento (como o dom da cura: meio por grau)...
TRATA_MIN = 0.5             # ... e o tratamento nunca dá menos que meio dia
CONJURA = {'arcano': 'Inteligência', 'fé': 'Sabedoria', 'verde': 'Sabedoria'}      # a Conjuração FORA DA LUTA: o atributo novo que soma por cima em cada tradição (o pacto, nenhum)
MANHA_ASTUCIA = ('furto', 'engano')       # a Astúcia soma por cima nestes testes da manha (o furto: sombra.py; o engano ainda não existe na manha de hoje: quando entrar, ela já soma)
EMPATIA_QUANTOS = 4         # quantos quereres a Empatia lê na MESA (os outros: "e mais N")
EMPATIA_LE = 70             # a Empatia 70 ou mais: lê o querer da semana de quem está à frente; o fato bom de quem foi ajudado pesa +1
SORTE_ACHADO = (40, 400)    # a Sorte: a coleta que passa rende 1 a mais com chance (Sorte − 40) ÷ 400 por bloco; o tesouro e o despojo, a mesma chance de 1 de matéria a mais
SORTE_RARO = 70             # a Sorte 70 ou mais: a chance do dom que desperta e do dom raro de quem nasce, vezes isto
SORTE_RARO_VEZES = 1.5


def achado(sorte):
    """a chance do achado da Sorte (0 com Sorte 40 ou menos)"""
    return max(0.0, (sorte - SORTE_ACHADO[0]) / SORTE_ACHADO[1])


def venda(v):
    """o Carisma na venda: quanto a loja paga a mais (ou a menos), em fração do que pagaria"""
    return max(VENDA_MIN, min(VENDA_MAX, math.floor((v - MEIO) / VENDA_PASSO) * VENDA_PCT))


def compra(v, mais):
    """a Astúcia na compra: os `mais` (0,10) a mais da loja, menos 1% a cada 5 acima de 50, nunca abaixo de zero (abaixo de 50, não sobe)"""
    return max(0.0, mais - max(0, math.floor((v - MEIO) / COMPRA_PASSO)) * COMPRA_PCT)


def paga(v):
    """o Carisma na paga do companheiro: a fração que cai (até 25%)"""
    return max(0.0, min(PAGA_MAX, math.floor((v - MEIO) / PAGA_PASSO) * PAGA_PCT))


def estudo(v):
    """a Inteligência no estudo: a fração dos blocos que cai (até 40%)"""
    return max(0.0, min(ESTUDO_MAX, (v - MEIO) * ESTUDO_PCT))


def receita(hoje, v):
    """quantos efeitos a receita guarda: o de hoje mais (Inteligência − 50) ÷ 20, cortado na direção do zero (sobe com 70, desce com 30), nunca menos que 2 (nem que o de hoje, se
    o de hoje já é menos que 2)"""
    return max(min(RECEITA_MIN, hoje), hoje + int((v - MEIO) / RECEITA_PASSO))


def sono(v):
    """a Sabedoria na estrada: o cansaço a mais que o bloco de acampar ou de dormir no chão tira"""
    return max(0, math.floor((v - MEIO) / SONO_PASSO))


def estraga(v):
    """a Sabedoria na carga: quanto a menos (fração) a comida estraga por dia"""
    return max(0, math.floor((v - MEIO) / ESTRAGA_PASSO)) * ESTRAGA_PCT


# ---------- o nascer (a entrada e quem nasce no mundo dos doze) ----------
NASCE_BASE = 34             # os seis novos: 34 + 2d10 (de 36 a 54, em volta de 45), pelo dado do mundo, chave por pessoa
NASCE_DADOS = (2, 10)
PAPEL_SOBE = 10             # o papel puxa: os dois do papel nascem com isto a mais
PAPEL = {'senhor': ('Carisma', 'Astúcia'), 'capitão': ('Carisma', 'Sabedoria'), 'guarda': ('Astúcia', 'Sabedoria'), 'ferreiro': ('Inteligência', 'Sabedoria'),
         'coureiro': ('Inteligência', 'Sabedoria'), 'mercador': ('Astúcia', 'Carisma'), 'taverneiro': ('Carisma', 'Empatia'), 'curandeiro': ('Sabedoria', 'Empatia'),
         'sacerdote': ('Sabedoria', 'Empatia'), 'mago': ('Inteligência', 'Sabedoria'), 'bruxa': ('Astúcia', 'Inteligência'), 'druida': ('Sabedoria', 'Empatia'),
         'ladino': ('Astúcia', 'Sorte'), 'escriba': ('Inteligência', 'Sabedoria'), 'bardo': ('Carisma', 'Empatia'), 'mestre de guilda': ('Carisma', 'Astúcia'),
         'caçador': ('Sabedoria', 'Astúcia'), 'lenhador': ('Sabedoria', 'Sorte'), 'mineiro': ('Sabedoria', 'Sorte'), 'lavrador': ('Sabedoria', 'Empatia'),
         'pescador': ('Sabedoria', 'Sorte'), 'ancião': ('Sabedoria', 'Inteligência'), 'aprendiz': ('Inteligência', 'Empatia'), 'criança': ('Sorte', 'Empatia'),
         'nobre': ('Carisma', 'Inteligência'), 'aventureiro': ('Astúcia', 'Sorte'),
         'alquimista': ('Inteligência', 'Sabedoria'), 'encantador': ('Inteligência', 'Astúcia'), 'benzedeira': ('Sabedoria', 'Empatia')}      # (a etapa do Dia 310)

# ---------- o uso retroativo do personagem (a entrada): o que o registro de eventos deixa ler ----------
RETRO_ESTRADA = ('anda ', 'vai ao ermo', 'volta do ermo', 'vai à ', 'vai ao ', 'volta d')     # o bloco de estrada (a viagem; a ida e a volta do ermo e da descida)
RETRO_ESCOLHA = ('escolhe o efeito', 'põe a receita')      # a escolha da peça e a receita: Inteligência
RETRO_ESTUDO = ('estuda', 'ensina')                         # o estudo e o ensino (quem aprende)
RETRO_PRECE = ('rito', 'reza', 'trata as feridas', 'ferro em brasa', 'benze')       # a prece, o rito, a cura
RETRO_TESTE = {'tira madeira': 'Força', 'tira minério': 'Força', 'tira erva': 'Percepção', 'procura rastro': 'Percepção', 'forja ': 'Afinidade', 'curte ': 'Afinidade',
               'pede a ': 'Vontade'}         # os testes que o registro não guardou, contados pelo ato que sempre rola um (o bloco de coleta, o rastro, a obra que fecha, o pedido)
RETRO_RODADAS = 3           # a luta sem o número de rodadas no texto: a do meio do banco
