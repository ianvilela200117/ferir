"""tabelas_fio.py — MOTOR 10, A ETAPA DO PESO: TODOS os números do FIO DO PERSONAGEM (a parte A; o contrato: projeto/etapa_peso/DESENHO.md; a regra: o capítulo 34).

O FIO é o gancho pessoal, tirado da HISTÓRIA DO MUNDO (a crônica): o ANTEPASSADO (para o ferreiro, um dos mestres da crônica; para outro berço, uma lenda morta ou uma casa
  caída), a HERANÇA (a peça alta que ele forjou, onde ela está hoje; ou a bigorna, o túmulo, o selo, guardados numa masmorra do mapa), o ERRO (o que deu errado, de uma tabela que
  casa com o tipo do antepassado) e o HERDEIRO DO ERRO (o inimigo: uma pessoa viva que casa com o erro, ou uma nova, com a força certa; e as CAMADAS DO INIMIGO, de 1 a 3).
AS CINCO CAMADAS: cada uma é um segredo com uma CHAVE que o estado confere (uma pessoa que lembra, uma investigação num lugar certo, um feito, o lugar da herança, a herança
  na mão), e cada uma DÁ alguma coisa de verdade, pelas portas de hoje (a receita, o caminho, o nome, a alcunha, a herança com o legado; com o mestre da crônica, a chave do
  legado do Legatário da Bigorna). Abrem em ordem.
O RELÓGIO DO INIMIGO: uma frente do tipo `fio`, de 6 passos, com dono (o inimigo de agora) e meta. Anda por semana contra a resistência, como as outras (o CONTRA_MAIS, hoje 0,
  é o que se somaria); cada camada aberta tira um passo; o passo 6 é sem volta. Morto o inimigo, a frente seguinte nasce do próximo das camadas do inimigo, se houver.
O fio inteiro é SÓ O MESTRE (mundo.oculto['fio/PID']); o personagem vê a camada aberta e a pista da próxima.
Mudar o fio é mudar esta página e rodar `provas_peso.py`.
"""

MARCO = 'entrada/peso'      # o marco no mundo.oculto: o dia em que a regra do peso passou a valer neste save (o `peso.py entrada`)
CAMADAS = 5

# ---------- o antepassado, pelo berço ----------
DO_BERCO = {'forja': 'mestre', 'nobre': 'casa', 'caça': 'lenda', 'guarda': 'lenda', 'mercador': 'casa', 'templo': 'lenda',
            'torre': 'lenda', 'bruxa': 'lenda', 'druida': 'lenda', 'botica': 'casa', 'rua': 'casa'}      # o tipo do antepassado; sem berço lido: a lenda
TIPO_DIZ = dict(mestre='um mestre ferreiro da crônica', lenda='uma lenda morta', casa='uma casa caída')

# ---------- a herança ----------
HERANCAS = {'mestre': [('peça', 60), ('bigorna', 40)], 'lenda': [('peça', 70), ('tumulo', 30)], 'casa': [('selo', 100)]}
HERANCA_DIZ = {'peça': 'a peça {de}', 'bigorna': 'a bigorna {de}', 'tumulo': 'o túmulo {de} e o que ficou com o corpo', 'selo': 'o selo e os papéis {de}'}      # {de}: "do mestre Guiomar", "da casa dos Falaroz"
GUARDADO = ('bigorna', 'tumulo', 'selo')      # a herança que não é peça: guardada numa masmorra; a chave da quinta camada é a masmorra limpa (com o personagem nela)
BIGORNA_CAT = 3             # a bigorna do mestre: o preparo da bigorna até o Épico, na forja do lugar onde o personagem mora (a porta do preparo: +2 só na obra que ele alcança)
GUARDADO_ONDE = ('ruína', 'cripta', 'mina', 'toca')     # a herança guardada fica numa masmorra destes moldes (pelo dado; a que ninguém limpou)
FAMA_GUARDADO = 6           # o selo e o túmulo na mão: a fama (o nome do sangue volta a correr)

# ---------- o erro (casa com o tipo do antepassado) ----------
ERROS = {
    'aprendiz': dict(tipos=('mestre',), diz='o aprendiz que traiu: levou a matriz e o nome do mestre, e a obra dele seguiu torta nas mãos de quem veio depois',
                     papeis=('ferreiro', 'mestre de guilda', 'aventureiro'), frentes=('guilda', 'cartel'), camadas=('o oficial da oficina roubada', 'o herdeiro do aprendiz', 'o aprendiz do mestre, que ainda vive pelo que roubou')),
    'pacto':    dict(tipos=('mestre', 'lenda'), diz='o pacto: a peça foi feita com o que mora embaixo, e o que mora embaixo cobra do sangue',
                     papeis=('mago', 'bruxa', 'sacerdote', 'escriba'), frentes=('culto', 'luzes'), camadas=('o devoto que paga a conta', 'o sacerdote do pacto', 'a voz do que mora embaixo')),
    'divida':   dict(tipos=('mestre', 'casa', 'lenda'), diz='a dívida: a casa de crédito que pagou o metal cobra do sangue, com juros de séculos',
                     papeis=('mercador', 'senhor', 'nobre'), frentes=('cartel',), camadas=('o agiota', 'o banqueiro', 'o forjador de dívida primário')),
    'guerra':   dict(tipos=('mestre', 'lenda', 'casa'), diz='a guerra que a peça causou: a casa que perdeu quer o sangue de quem a fez',
                     papeis=('senhor', 'nobre', 'capitão'), frentes=('trono',), camadas=('o capitão da casa', 'o senhor que guarda o rancor', 'o velho que jurou a vingança')),
    'prende':   dict(tipos=('mestre',), diz='a peça prende alguma coisa, e quem a quer quer o que ela prende solto',
                     papeis=('mago', 'bruxa', 'aventureiro'), frentes=('luzes', 'culto', 'mortos'), camadas=('o ladrão contratado', 'o mago que estuda a prisão', 'o que quer abrir a porta')),
    'traicao':  dict(tipos=('lenda', 'casa'), diz='a traição: um parente vendeu a lenda, e o sangue do traidor ainda manda e não quer a história contada',
                     papeis=('senhor', 'nobre', 'mercador'), frentes=('trono', 'cartel'), camadas=('o filho do traidor', 'o senhor da casa do traidor', 'o velho que fez a venda')),
}
INIMIGO_CAMADAS = [(1, 3), (2, 4), (3, 3)]     # (quantas camadas do inimigo, peso): de 1 a 3

# ---------- o inimigo: a força ----------
def forca_alvo(nivel, i, n):
    """o nível que a camada i (0: a primeira que se enfrenta) de n pede: de (nível + 10) até (nível × 3 + 20), a mais funda a mais forte ("alguém muito forte")"""
    a, b = nivel + 10, nivel * 3 + 20
    return b if n == 1 else round(a + (b - a) * i / (n - 1))
FAIXA = (0.75, 1.6)         # quem já existe serve se o nível dele cai nesta faixa do alvo
PRATA_NOVO = (0.10, 60)     # o inimigo novo leva esta fração da prata do lugar onde nasce, até este teto (a prata nunca nasce)

# ---------- as cinco camadas: a chave e o que dá ----------
LEMBRA_PAPEIS = ('ancião', 'escriba', 'bardo', 'sacerdote', 'curandeiro', 'ferreiro')     # quem lembra (a pessoa da primeira camada), nesta ordem de preferência
LEMBRA_OPINIAO = 0          # ela conta se a opinião dela sobre o personagem for isto ou mais
INVESTIGA_CONTRA = 24       # a investigação num lugar certo: Percepção contra isto (1 bloco)
LUGAR_CONTRA = 22           # o lugar da herança: Percepção contra isto (1 bloco)
FEITO_CAT = 2               # o feito do ferreiro: forjar uma peça desta categoria ou melhor, depois da segunda camada
RECEITA_CAT = 2             # a primeira camada do ferreiro: o preparo da receita até o Raro (a receita do mestre)
FAMA_CAMADA = 3             # o que a primeira camada dá a quem não forja: a fama (os da casa contam a história)
FAMA_DESFEITO = 10          # o erro desfeito (todas as camadas do inimigo mortas): a fama
LEGADO_TECNICA = 'roda'     # o dom que só o fio acorda: a peça do antepassado leva o legado da Roda (a porta de hoje: 5 lutas de verdade com a peça)
DA = ['o antepassado e o erro (e a receita do mestre)', 'o caminho até a herança', 'o nome do inimigo', 'uma alcunha', 'a herança na mão']

# ---------- o relógio do inimigo (a frente do tipo fio) ----------
FORCA = (3, 5)              # a força da frente do fio (mais a camada do inimigo: a mais funda anda mais); a das outras frentes é de 2 a 5 (tabelas_regiao.FRENTE_ROLA)
CONTRA_MAIS = 0             # o fio anda "como as outras" (o DESENHO): o contra de todas, mais isto. Com 4, num lugar de resistência 5 ele não andava nunca (2d10 + 3 contra 24)
COMPRA = 0.5                # o passo 1: o inimigo compra esta fração do metal do lugar do personagem (paga ao lugar)
PRECO_BANDO = 2             # o passo 3: o preço na cabeça põe tantos capangas na estrada do personagem
PRECO_PRATA = 20            # ... e o inimigo paga isto a eles (vai à estrada)
DESFECHO_FAMA = 5           # o passo 6: o inimigo ganha esta fama
FRENTE = ('fio', 'o herdeiro do erro', 'fechar o que o antepassado abriu, e tomar a herança',
          ['alguém compra todo o metal da praça', 'um aprendiz some da oficina', 'há preço na cabeça de alguém do lugar', 'um amigo some sem deixar recado',
           'a herança muda de mão', 'o erro se fecha sobre o sangue: não tem volta'],
          [[('fio', 'compra')], [('fio', 'aprendiz')], [('fio', 'preco')], [('fio', 'amigo')], [('fio', 'toma')], [('fio', 'fecha')]], 'matar', 'dono')
