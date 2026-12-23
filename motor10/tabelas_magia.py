"""tabelas_magia.py — MOTOR 10, ETAPA DA MAGIA: OS NÚMEROS DA MAGIA NA LUTA (a frente da luta; a regra mora no magia.py e no luta.py).

A base comum (os nomes, as tradições, os graus e o custo dos feitiços; o foco, a guarda, a Firmeza, a Mana, a cura) mora no tabelas.py e não se redefine aqui.
Aqui moram os números de LUTA: o alcance, contra o quê, o dado e o que cada feitiço põe; o tempo de lançar; a concentração; os estados com prazo; a poção
bebida na luta; o encanto de peça; os nove traços novos; as fases do chefe; e a regra curta de quem o jogador não comanda (magia.escolhe).

A CONTA (a do aço, linha por linha):
  Conjuração = mão da tradição + dom nela + bônus do atributo dela ÷ 2 + bônus do foco (sem foco: Comum, −4; foco de outra tradição: uma categoria abaixo)
  o que voa (seta, lança de fogo, raio...) vai contra a Defesa inteira, como um tiro; a área (bola de fogo), contra a Defesa sem escudo e sem arma;
  o que prende, assusta ou amaldiçoa, contra a Firmeza (mais o calejo)
  dano = dado × K × valor do foco ÷ guarda × força do feitiço (1 + 0,03 por ponto de bônus do atributo da tradição); o crítico dobra os dados e corta a guarda pela metade
"""
import tabelas as T

K = 4.0                     # o tamanho do feitiço entre iguais: o mesmo K do aço (tabelas.K_DANO)
CALEJO = 4                  # cada controle que pega soma isto na Firmeza do alvo até o fim da luta (ninguém fica preso a luta inteira)
MANA_LUTA = 1               # a Mana que volta no começo de cada turno de quem lança (decisão do jogador: devagar)
SUSTENTA = 1                # o que custa, por rodada, manter um feitiço de campo (a luz, a névoa)
CONCENTRA = 28              # quem canaliza um feitiço longo e leva dano: 2d20 + bônus de Vontade + mão da tradição contra isto, ou perde o feitiço e a Mana
CONCENTRA_FERIDA = 4        # ... e isto a mais se o golpe abriu ferida
FORCADO = -4                # abaixo da mão que o grau pede, o lance é FORÇADO: isto por grau de mão que falta (a mão é conselho, não tranca, como na forja)
SEM_MANA_PV = 0.05          # lançar NO OSSO (sem Mana): cada ponto que falta custa esta fração do PV máximo, e o lance é forçado
SEM_FOCO = -4               # sem foco: lança-se com as mãos, como foco Comum com isto
FOCO_OUTRA = 1              # foco de outra tradição rende esta quantidade de categorias abaixo (abaixo do Comum: sem foco)
FALTA = 5                   # cada tantos pontos que faltam do atributo que o foco pede: −1 na Conjuração (requisito por atributo, nunca por nível)
MAO = {0: 0, 1: 2, 2: 4, 3: 6, 4: 8, 5: 8}      # a mão que cada grau pede: truque (quem o sabe), Iniciante, Treinado, Mestre, Lendário; o grau 5, Lendário (e o feito: capítulo 36)
ACOES = {0: 1, 1: 1, 2: 2, 3: 2, 4: 2, 5: 2}    # as ações que o lance gasta no turno em que começa (2: o turno inteiro, não anda). O grau 5 sai na hora (não é longo: o desenho 5b, 4.2)
LONGO = {3: 1, 4: 1}        # o feitiço LONGO só sai no começo do turno seguinte (graus 3 e 4; o 4 era no outro: dois turnos parado nunca pagavam); até lá, quem canaliza testa a concentração se apanhar
AREA_ALVOS = 4              # a área pega até tantos na casa, amigo ou inimigo
MANA_AVISO = 1 / 3          # a luta para quando a Mana de quem o jogador comanda cai abaixo desta fração do máximo

# OS ESTADOS (lista fechada: só o que a luta sabe rodar). O prazo de "preso", "cego", "guardado", "nó" e "guarda" conta em turnos de quem o tem; o de "seiva",
# "fúria" e o "benzido" do brado, em rodadas; o "benzido" da bênção e o "mau-olhado" duram até o fim da luta.
ESTADOS = dict(
    cego=dict(golpe=-4, tiro=-8),               # o escuro só para ele: no golpe; no tiro e no feitiço que voa
    guardado=dict(defesa=6),                    # o escudo do mago (fase 5b: +6; era +4, e o escudo mal somava: a régua do grau 1 pede de 5 a 20)
    benzido=dict(acerto=2, coragem=2),          # a bênção do clérigo (e o brado do chefe). O projeto dizia +4 na coragem: benzer os quatro antes da luta rendia 15 pontos, acima da meta (5 a 14)
    olhado=dict(acerto=-4, defesa=-4, conj=-4), # o mau-olhado da bruxa (as penas de magia não somam: de mau-olhado, veneno e maldição vale a pior). O projeto dizia −2, mas mediu a bruxa
                                                # com um cajado que valia inteiro; com o talismã (o foco dela) e −2, a bruxa no grupo dava 38 a 40% (meta M13: 42 a 58); com −3, 42 a 43%; com −4, 49% (e sozinha 14%, M14: 5 a 20)
    seiva=0.05,                                 # com seiva: esta fração do PV máximo volta por rodada (é o "regenera" dos bichos, menor)
    furia=dict(acerto=2, defesa=-2, rodadas=5), # a poção de fúria: só alcança quem empunha arma até a categoria da poção
    enjoo=-2,                                   # bebeu além do que o corpo aguenta e falhou o Vigor: isto em tudo até o fim da luta
)
PRAZO_SEM_FIM = 99          # o prazo de quem fica assim "até o fim da luta"

# OS FEITIÇOS NA LUTA (as chaves do tabelas.FEITICOS). tipo: dano (vai contra a Defesa, como um tiro) · area (Defesa sem escudo e sem arma, amigo ou inimigo) ·
# poe (contra a Firmeza: põe um estado) · medo (contra a Firmeza: o alvo testa a coragem) · escudo · bencao · guarda · cura · amparo · seiva · campo · chamar · rito (fora da luta)
# alc: o alcance em casas (0: a casa de quem lança; 1: o toque, colado ou na mesma casa)
FEITICOS = {
    'luz':              dict(tipo='campo', alc=0, tira='escuro'),
    **{k: dict(tipo='rito', alc=1) for k in T.TRUQUES},                              # (a etapa do Dia 310) os truques da casa: só fora da luta (magia_mundo.truque)
    'seta':             dict(tipo='dano', alc=8, dado='1d8'),
    'prender':          dict(tipo='poe', alc=6, poe='preso', dur=2),
    'escudo':           dict(tipo='escudo', alc=4, dur=4),
    'lança-de-fogo':    dict(tipo='dano', alc=8, dado='2d10', queima=True),         # a ferida que abrir queima (como a que sangra, 5 rodadas). (Fase 5b, a resposta 3a: 2d8 → 2d10, e a M2 abre)
    'bola-de-fogo':     dict(tipo='area', alc=8, dado='1d8'),
    'raio':             dict(tipo='dano', alc=8, dado='2d10', tira_turno=True),    # (fase 5b) o raio que tira PV tira o turno inteiro do alvo (a família cabeça, com os freios dela: RAIO)
    'cura':             dict(tipo='cura', alc=1, dado='1d8'),
    'bênção':           dict(tipo='bencao', alc=4),                                 # (fase 5b) em área: todos os aliados a até 4 casas de quem lança
    'amparo':           dict(tipo='amparo', alc=1),                                 # estanca o sangue; tira veneno até a categoria do foco; firma quem caiu
    'castigo':          dict(tipo='dano', alc=6, dado='2d8', dado_outro='1d4'),    # 2d8 em quem é maldito; nos outros, 1d4 (a fé não fere de longe quem não é maldito)
    'guarda':           dict(tipo='guarda', alc=0, dur=PRAZO_SEM_FIM),              # até 4 na casa de quem lança: contam como tendo amuleto da categoria do foco, e com a Guarda Mágica dela
                                                                                    # (fase 5b: até o fim da luta; era 4 turnos)
    'quebrar-maldição': dict(tipo='rito'),
    'raízes':           dict(tipo='poe', alc=6, poe='preso', dur=2),
    'espinho':          dict(tipo='dano', alc=6, dado='1d6', veneno=(0.25, 3)),    # e envenena: um quarto do golpe por 3 rodadas (e o −2 no acerto do veneno)
    'névoa':            dict(tipo='campo', alc=0, poe_campo=('neblina', 'lama')),  # quem lança escolhe: neblina (a primeira) ou lama
    'afugentar':        dict(tipo='medo', alc=6, so_bicho=True),                    # o bicho testa a coragem (o chefe, de moral firme, não)
    'seiva':            dict(tipo='seiva', alc=1, dur=5, area=2),                   # (fase 5b) em área: todos os aliados a até 2 casas de quem lança
    'chamar':           dict(tipo='chamar', alc=0, pv=1 / 3),                       # só no ermo: um bicho da contagem do ermo, até a categoria do foco, vem lutar ao lado
                                                                                    # (fase 5b) com um terço do PV: vem de longe, ferido da caça
    'mau-olhado':       dict(tipo='poe', alc=6, poe='olhado', dur=PRAZO_SEM_FIM),
    'medo':             dict(tipo='medo', alc=6),
    'sangria':          dict(tipo='dano', alc=6, dado='1d6', rouba=0.5),           # e quem lança recupera metade do que tirou (não é cura: é troca). (Fase 5b: a 6 casas, era 4)
    'ler':              dict(tipo='rito'),
    'nó':               dict(tipo='poe', alc=6, poe='no', dur=4),                   # a Mana do alvo não volta, e cada feitiço dele custa NO_CUSTO a mais; o nó que pega seca NO_SECA da Mana
    'praga':            dict(tipo='rito'),
}
import tabelas_feiticos as TF
FEITICOS.update(TF.T2)
CHEIO = TF.CHEIO            # (a equipe, MAGIA) curto ou cheio: o que cada um muda quando gasta o turno todo e mais Mana
for _k, _e in TF.ELEM.items():
    if _k in FEITICOS: FEITICOS[_k]['elem'] = _e
MEDO = 25                   # o teste de coragem de quem o medo (ou o afugentar) pegou (fase 5b: 26 → 25; o medo era o único acima do teto do grau 1)
NO_CUSTO = 2                # com o nó, cada feitiço custa isto a mais (fase 5b: era 1)
NO_SECA = 0.5               # (fase 5b) o nó que pega seca esta fração da Mana que o alvo tem (uma vez por pega; o calejo de mana segura o segundo)

# A POÇÃO NA LUTA (beber é 1 ação; dar de beber a um aliado colado, também). Quantas por dia e o enjoo: tabelas.doses_dia e tabelas.ENJOO.
POCAO_CURA = '1d8'          # a cura da poção: este dado × 6 × 3^(categoria da poção − categoria da ferida mais funda) (tabelas.cura), com o teto do dia
POCAO_MANA = 4              # a poção de Mana devolve isto por degrau: 4, 8, 12, 16
import tabelas_bancada as _TB
NAO_SE_BEBE = {**{k: f'{v}: passa-se na arma, fora da luta (`alquimia.py oleo {k}`)' for k, v in _TB.OLEO.items()}, **{k: f'{v}: não se bebe, atira-se (atirar {k} em NOME)' for k, v in _TB.FRASCO.items()}, **{k: f'{v}: não se bebe no meio da luta (`alquimia.py beber ID atributo=NOME`)' for k, v in _TB.ELIXIR.items()}, 'veneno': 'o veneno de lâmina se passa na arma, fora da luta', 'vigília': 'a vigília tira sono e cansaço: bebe-se fora da luta',
               'quebra-maldição': 'a quebra-maldição age no relógio da maldição: bebe-se fora da luta'}
VENENO_LAMINA = dict(fracao=0.25, rodadas=3, acima=1 / 3)      # a dose na lâmina: a primeira vez que a arma tira sangue, a vítima perde por rodada esta fração do golpe,
                                                               # por tantas rodadas (e o −2 do veneno de sempre); numa lâmina de categoria maior que a dose, um terço disso por degrau

# A PEÇA ENCANTADA: solta o feitiço gravado uma vez por luta, sem Mana, com as ações do feitiço; vale como foco um degrau abaixo da peça
ENCANTO = dict(abaixo=1, por_grau=2)                           # Conjuração = 2 por grau de quem gravou + bônus de Afinidade do dono ÷ 2 + o bônus desse foco

# OS TRAÇOS NOVOS (a lista fechada: tabelas.TRACOS_NOVOS; a frase de cada um mora na página das criaturas)
OSSOS = 0.5                 # o golpe de corte e o de ponta valem isto contra quem é só osso (o de impacto, inteiro)
DRENO = 0.5                 # quem drena recupera em PV esta fração do que o golpe do corpo tira
IMATERIAL = 1               # a arma sem encanto e sem bênção conta tantas categorias abaixo contra o imaterial
ARDENTE_RODADAS = T.SANGRA_RODADAS[1]     # a ferida que o corpo ardente abre queima tantas rodadas, como a que sangra; quem o golpeia de perto leva o fogo de volta (ardente_fogo)
def ardente_fogo(cat): return 4 * (cat + 1)      # o fogo que volta em quem golpeia de perto o corpo que arde: 4 por degrau da categoria do corpo (o número do `devolve` de antes, que saiu do tabelas.py)
MALDICAO_BICHO = dict(nome='a marca de {quem}', tipo='míngua', condicao=dict(tipo='matar'))   # o molde da maldição que o traço "amaldiçoa" põe, se o lutador não trouxer o dele ("maldicao")

# AS FASES DO CHEFE
BRADO = 3                   # o brado: os do lado dele ficam benzidos por tantas rodadas
ERGUE_PV = 0.5              # o morto erguido levanta com esta fração do PV máximo, como "sem vida", do lado de quem o ergueu

# (FASE 5b) O GRAU 5 NA LUTA (o desenho: projeto/etapa_magia5/DESENHO.md, 4; a regra: o capítulo 36). Cada um é outra regra, e sai na hora (o turno inteiro, 10 de Mana).
# hora: os outros perdem o próximo turno (a família cabeça: o freio de 1 em 3, a cabeça firme; o chefe e o bicho grande não perdem: ficam só expostos) e os inimigos ficam
#       expostos `expoe` rodada(s) além desta (1: até o fim da rodada seguinte); quem lançou age de novo logo depois deste turno (um turno inteiro a mais, com `mais` ações a mais)
# chuva: o dado em todo INIMIGO de três casas seguidas (a casa do alvo e as duas do lado), contra a Defesa sem escudo e sem arma, como a área; a ferida queima
# volta: quem caiu nesta luta do lado de quem lança, mesmo morto nela, volta de pé com o PV inteiro e sem as feridas da luta (uma vez na vida de cada um); quem está de pé
#       recobra `de_pe` do PV máximo (fora do teto do dia)
# ermo: `bichos` bichos do ermo, até `abaixo` categoria(s) abaixo do foco, vêm lutar ao lado, inteiros (o ermo perde a fartura: capítulo 36)
# divida: contra a Firmeza; pegou, o alvo perde `por_ponto` do PV máximo por ponto da dívida de quem lança (no mínimo `minimo`) e fica com o mau-olhado; não pegou, metade;
#       a dívida de quem lança passa ao alvo (zera nela) e vira nele a maldição da Conta, da categoria do foco; `expoe`: pegou, o alvo fica exposto tantas rodadas além desta
FEITICOS.update({
    'hora-parada':      dict(tipo='hora', alc=8, expoe=1, mais=1),
    'chuva-de-brasa':   dict(tipo='chuva', alc=8, dado='3d8', casas=1, queima=True),
    'chamado-de-volta': dict(tipo='volta', alc=4, de_pe=0.75),
    'ermo-em-armas':    dict(tipo='ermo', alc=0, bichos=3, abaixo=1),
    'dívida-passada':   dict(tipo='divida', alc=6, por_ponto=0.12, minimo=4, expoe=1),
})
FEITICOS['chuva-de-brasa']['elem'] = 'fogo'
GRAU5 = dict(por_luta=1,    # um grau 5 por luta, por pessoa
             retro=1,       # o RETROCHOQUE do grau 5: um 1 no PRIMEIRO dado (1 em 20; o de hoje, dois 1, 1 em 400). O feitiço pega quem lançou; o preço já foi
             moedas=('nucleo', 'anos', 'mana'))     # as três moedas do preço, na ordem em que o robô escolhe (a primeira que tem); o número de cada uma: tabelas_magia_mundo.GRAU5
RAIO = dict(cabeca=True, expoe=1)    # (fase 5b) o turno que o raio tira é o da família cabeça (o mesmo freio da Hora Parada: quem perde ganha o calejo de cabeça); `expoe`: e fica exposto tantas rodadas (o botão do desenho, 6.2)

# A REGRA CURTA DE QUEM O JOGADOR NÃO COMANDA (magia.escolhe)
ROBO = dict(bebe=0.5,       # bebe a poção de cura abaixo desta fração do PV
            cura=0.5,       # cura o aliado abaixo desta fração do PV
            seiva=0.75,     # dá seiva abaixo desta
            bencao=2,       # (fase 5b) a bênção em área sai quando tantos aliados ao alcance (quem lança conta) estão sem ela
            guarda=1,       # (fase 5b) a guarda sai contra quem lança quando tantos na casa estão desguardados (era 2)
            nevoa=2,        # (fase 5b) a lama contra quem vem a pé, de tantas casas para lá
            escudo=4,       # (fase 5b) o escudo em si quando algum inimigo lança, atira, ou está a tantas casas
            volta=0.4,      # (fase 5b) o Chamado de Volta sai quando alguém do lado caiu, ou quando os de pé perderam mais que esta fração do PV do lado inteiro
            calejo=2,       # não tenta controlar quem já foi controlado tantas vezes
            antidoto=0.10)  # bebe o antídoto quando o veneno que falta correr tira esta fração do PV

# GENTE GERADA QUE LANÇA (os moldes das provas e do mundo; como os do tabelas.MOLDES: os atributos de nascença e como os pontos do nível se repartem)
MOLDES = {
    'mago':    (dict(Força=45, Agilidade=55, Vigor=55, Vontade=65, Percepção=55, Afinidade=70), dict(Força=.05, Agilidade=.10, Vigor=.15, Vontade=.25, Percepção=.15, Afinidade=.30)),
    'clérigo': (dict(Força=60, Agilidade=50, Vigor=65, Vontade=70, Percepção=50, Afinidade=50), dict(Força=.15, Agilidade=.10, Vigor=.20, Vontade=.30, Percepção=.10, Afinidade=.15)),
    'druida':  (dict(Força=50, Agilidade=55, Vigor=60, Vontade=55, Percepção=70, Afinidade=50), dict(Força=.10, Agilidade=.15, Vigor=.15, Vontade=.15, Percepção=.30, Afinidade=.15)),
    'bruxa':   (dict(Força=45, Agilidade=55, Vigor=55, Vontade=65, Percepção=55, Afinidade=70), dict(Força=.05, Agilidade=.10, Vigor=.15, Vontade=.25, Percepção=.15, Afinidade=.30)),
}
