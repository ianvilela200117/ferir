# MOTOR 10 — AS HABILIDADES ÚNICAS NA LUTA (a etapa 310, a parte 10): quem as faz. O núcleo (quem tem, o preço, o limite, o texto) é o unica.py; os números, dados/unicas.
"""UM EXECUTOR POR DADOS, irmão do habilidade.arte_faz: a linha da habilidade diz o preço, o limite, os turnos e os efeitos; a tabela FEITIO (abaixo) diz em quem ela vai, de que distância, de que JEITO acontece
e o que ela pede. O luta.py chama as PORTAS deste arquivo, sempre atrás de `S.get('unicas')` (alguém nesta luta tem única): a luta de quem não tem classe fica igual, dado por dado.
  A ORDEM: `Nome: fazer PALAVRA [COMO] [em ALVO | em ALVO e ALVO | em si | casa N] [sempre] [postura]`; `sem PALAVRA` (e `com PALAVRA`), em qualquer ordem, desarma (e rearma) a que dispara sozinha.
  Ela é conferida inteira antes de qualquer dado (_nao): falta alcance, arma, matéria, fôlego, Mana ou uso, e ela se recusa com o motivo. Longe do alvo, quem a recebeu anda até ele e a faz quando alcança.
  O `acao` do número diz quanto do turno ela gasta: 1 ou mais, a ordem é o turno; sem `acao`, ela acontece e a ordem de antes (o golpe) sai no mesmo turno.
OS JEITOS: golpe (um golpe da arma, com o que ela põe nele; o fôlego é o maior entre o da arma e o dela) · junto (vai no próximo golpe) · junto_se (vai no próximo golpe, e só se paga se ele acerta) · efeito (sem golpe:
um teste do outro, ou a Conjuração contra a Firmeza, ou o que o alcance dá) · seus (em si, num aliado, ou nos seus em volta) · aura (nos seus em volta de quem a faz, ou em volta da casa) · todos (os inimigos em volta) ·
chao (fica armado numa casa) · arma (declarada antes: dispara no gatilho dela) · reage (dispara sozinha no gatilho) · propria (tem função só dela, mais abaixo).
OS ESTADOS que as únicas põem moram em f['uni'] (com o prazo em turnos de quem os tem: no inimigo, nunca mais de 3), em S['uni_auras'] e em S['uni_chao']: só nomes e números, que a luta se guarda em disco."""
import math, sys, re
import ganchos as G      # (variedade)
import tabelas as T
import tabelas_bichos as TB
import tabelas_efeitos as TE
import tabelas_magia as TM
import tabelas_talento as TT
import tabelas_unicas as U
import unica

class _Espera:
    """o módulo luta, antes de ligado: qualquer `L.x` o liga na hora, venha de que porta vier. Cada `ato.py luta roda` é um processo novo e retoma a luta no meio da rodada: a primeira porta
    chamada pode ser a de um golpe (vai_golpear, dado, chega), e não a do começo da luta nem a do começo da rodada, que eram as únicas que o ligavam"""
    def __getattr__(s, nome): return getattr(_luta(), nome)


L = _Espera()               # o módulo luta (o luta.py o põe aqui ao carregar; quem chega antes disso o liga pelo _Espera)
SEMPRE = 10 ** 6            # o prazo do que dura a luta inteira
LONGE = 'longe'             # o alvo está fora do alcance, e há como chegar nele


def _luta():
    global L
    if isinstance(L, _Espera): import luta; L = luta
    return L


# ---------- O FEITIO: em quem vai · de que distância · de que jeito · o que pede (os números estão nos dados) ----------
# em quem: ini (um inimigo) · ini2 (um ou dois) · ali (ele mesmo ou um aliado) · soali (um aliado) · quem (amigo ou inimigo) · caido (um aliado caído) · si · casa · nada
# a distância: arma (o alcance da arma na mão) · casas (o número `casas`) · um número · 99 (a vista)
FEITIO = {}
_TABELA = """
linha_no_chao       si    0     propria
convite             si    0     propria
virote_guardado     si    0     arma      tiro
por_cima_de_mim     si    0     propria
ponto_mole          ini   8     efeito    bicho
frasco_atirado      quem  casas propria
salto_da_vara       ini   casas propria   haste
quebra_dedo         ini   arma  golpe     peso
duas_na_corda       ini2  arma  golpe     arco
pe_mato             -     0     passiva
recarga_muralha     -     0     passiva
ps_haste_distancia  -     0     passiva
sangue_nos_olhos    ini   arma  golpe     lamina
meia_volta          -     0     reage
cancela             -     0     reage     haste
refrao              ini   99    propria
limo_na_pedra       casa  casas chao
amanha_eu_pago      -     0     reage
no_mesmo_corte      ini   arma  golpe     lamina sangra
ponta_e_conto       ini   arma  golpe     haste
elmo_amassado       ini   arma  golpe     peso
quem_tocar_nele     ali   99    propria   tiro
chama_voto          si    0     aura
pele_brasa          -     0     reage
golpe_rito          -     0     reage
passo_raio          casa  99    propria
troco               ini   arma  propria
parentela           si    0     propria
pendao              si    0     aura
formar              si    0     aura
chamar_fera         nada  0     propria   ermo
toma_ferro          quem  casas propria
golpe_cinza         ini   arma  golpe
chama_morta         nada  0     todos
eco                 ini   8     propria
grilhao             ini   arma  golpe
nome_temido         -     0     reage
golpe_mestre        ini   arma  golpe
firmeza_mestre      -     0     reage
chama_reino         si    0     aura
morte_solta         -     0     reage
medo_para           -     0     reage
fogo_todos          si    0     aura
cabeca_parede       nada  0     propria
de_pe               nada  0     seus
escudo_alto         -     0     reage
escama_solta        ini   arma  propria
ja_vi_maior         -     0     reage
golpe_fera          ini   arma  golpe     bicho
golpe_ponte         si    0     propria
golpe_fenda         ini   arma  golpe
golpe_torneio       -     0     reage
golpe_cerco         nada  0     propria
golpe_orcs          -     0     reage
peca_mao            ini   arma  golpe
mao_dono            ini   arma  golpe
licao_virada        -     0     reage
quantos_faltam      -     0     reage
cuspir_brasa        ini   linha propria
mao_goela           ini   1     efeito    mao_vazia
barriga_vazia       si    0     seus
apaga_luz           nada  0     propria
minha_conta         -     0     reage
ferro_partido       ini   arma  golpe     ferro
chao_devolve        -     0     reage
venham_todos        nada  0     propria
montar_bravo        ini   1     propria   montaria
eu_jurei            si    0     propria
ja_morri            si    0     seus
vale_cinco          -     0     reage
pedagio_sangue      si    0     arma      perto
talho_despedida     ini   1     golpe     lamina
fio_ultima_hora     ali   1     seus      lamina_nele
corta_fivela        ini   arma  golpe     perto armadura
faro_sangue         ini   8     propria   sangra
foice_baixa         ini   arma  golpe     lamina
cara_ou_corte       ini   3     propria   gente
gume_que_bebe       si    0     propria   perto
letra_na_carne      ini   arma  golpe     lamina
faca_no_rim         ini   arma  golpe     perto aliado_colado
corte_penitencia    ini   arma  junto_se  perto
roupa_de_espinho    si    0     seus
palma_cortada       ini   arma  junto     perto
prego_chao          ini   arma  golpe     haste
lanca_sem_volta     ini   casas golpe     haste
ponta_rubra         si    0     arma      haste
correia_no_pulso    ini   casas golpe     haste
espera_javali       si    0     arma      haste
estacas_na_lama     casa  casas chao
ponta_garganta      ini   casas efeito    haste gente
guarda_do_caido     caido casas arma      perto
fumo_na_ponta       ini   casas efeito
haste_fincada       si    0     aura      haste
rente_a_orelha      ini   arma  golpe     haste
raio_na_vara        ini   casas junto     haste
ninguem_recua       si    0     aura
haste_em_flor       ini   arma  junto_se  haste
divida_dois_passos  ini   8     propria   ferido
seta_sem_ponta      ini   arma  golpe     tiro
baque_de_volta      -     0     reage     perto
cansar_o_urso       ini   8     propria
tombar_tronco       nada  0     propria   peso
acerto_de_contas    ini   arma  golpe     devedor
junta_no_lugar      soali 1     seus      travado
odre_rebentado      ini   arma  golpe     perto
runa_de_chumbo      ini   arma  junto_se  peso
pancada_na_nuca     ini   arma  golpe     peso aliado_colado
pancada_atravessa   ini   arma  golpe     peso
pe_de_carvalho      si    0     seus
osso_por_osso       ini   arma  junto_se  peso
tres_pontas         ini   arma  golpe     tiro
seta_de_arreio      quem  arma  propria   tiro
capim_alto          si    0     propria   tiro
tiro_de_aviso       si    0     arma      tiro
remedio_de_longe    quem  casas seus      tiro aliado
fel_no_vento        casa  arma  chao      tiro
seta_rancorosa      -     0     reage     tiro
corta_corda         ini   arma  propria   tiro
onde_a_seta_cai     casa  casas propria   tiro
sino_no_ar          nada  0     propria   tiro
ramo_cravado        casa  arma  chao      tiro
nome_na_seta        ini   casas golpe     tiro
palavra_na_boca     quem  99    propria   guardada
pele_emprestada     si    0     propria
hora_emprestada     si    0     seus
cerca_viva          casa  casas chao
nome_no_caderno     ini   8     propria
modo_rubro          si    0     propria
gotas               si    0     propria
acende_tudo         nada  0     propria
mao_feitico         -     0     reage
palavra_engolida    ini   casas propria
runa_volta          -     0     passiva
mao_casa            -     0     passiva
ps_trad_mana        -     0     passiva
ultima_martelada    ini   arma  junto     perto armadura
risco_giz           ali   1     propria
vento_na_cara       si    0     seus      ermo
emplastro_mascado   ali   1     seus      ferido_ou_sangra
fiado               ini   4     efeito    gente
casaco_vazio        si    0     arma
avesso              si    0     propria
brasa_na_cinza      ali   1     propria
runa_arrancada      ini   1     efeito
quem_da_mais        ini   8     efeito
gota_forte          ini   1     efeito
bolso_falso         si    0     propria
palmo_a_mais        si    0     seus
promessa_de_estrada nada  0     seus
fio_assentado       soali 1     seus
runa_brasa          ini   arma  junto
brecha              ini   4     efeito    gente
vigilia_brasa       -     0     passiva
molde               -     0     reage
laco_firme          ini   4     efeito    bicho
encomenda_rei       -     0     reage
bigorna_real        ini   arma  golpe     perto
marca_ser           -     0     passiva
nome_fica           si    0     propria
desafio             ini   8     propria
jura_prende         ini   4     efeito    gente
mortos_falam        -     0     reage
forja_fria          ini   arma  golpe     perto
mao_firme_p         ini   arma  golpe     perto
porta_minha         -     0     passiva
o_clique            ini   3     efeito
golpe_ruina         -     0     passiva
golpe_serra         -     0     reage
golpe_veio          ini   casas efeito
golpe_peste         ali   1     seus      ferido_ou_sangra
pedra_conta         -     0     passiva
nao_treme           -     0     passiva
lua_costas          -     0     passiva
outra_cara          nada  1     todos
ferro_contou        ini   arma  efeito    armadura
bebe_do_meu         si    0     seus
ferro_inimigo       -     0     reage
porta_abaixo        ini   arma  junto     perto
pena_coruja         ini   arma  golpe     tiro
fogo_do_vizinho     ini   casas efeito
pedra_do_rio        ini   arma  junto     perto armado
correia_cintura     quem  casas seus      aliado
pele_por_dentro     ini   casas efeito
chao_nao_mente      ini   arma  junto
cheiro_de_gente     si    0     seus
ficou_no_chao       ini   casas efeito
come_do_chao        ali   casas seus      travado
olha_a_freguesia    si    0     propria
papel_prata         soali casas seus
faixa_vespera       ali   anda  propria
caldo_grosso        soali casas seus
cabeca_cauda        si    0     seus
pedra_gemea         ini   casas efeito
santo_de_pau        nada  casas seus
pelo_telhado        casa  casas propria
um_pelo_outro       ini   casas efeito    bolsa
fala_no_adro        nada  8     todos
lamparina_acesa     si    0     propria
dois_ferros         si    0     seus
trecho_na_frente    nada  0     propria
porta_em_porta      si    0     propria   ha_gente
cadeira_da_cama     soali casas seus      travado
segunda_fervura     ini   casas efeito
decalque            ini2  casas propria
rebite_dobrado      ali   1     seus
dente_na_liga       ini   arma  junto     bicho
volta_ao_fogo       ini   casas efeito
vendido_quente      ini   1     efeito    armado
tala_de_ferro       ini   8     propria
tempera_azeda       ini   casas efeito    armadura
chave_um_dente      ini   1     propria
fogo_sem_lenha      ali   1     seus
obra_prometida      soali 8     seus
ferro_enterrado     casa  casas chao
ferro_com_sede      ini   arma  junto     perto
cheiro_do_bando     -     0     reage
sumo_de_casca       ali   1     seus      ferido_ou_sangra
medida_do_fregues   ini   arma  junto     armadura
segunda_pele        soali 1     seus      ferido_ou_sangra
couro_fervido       -     0     passiva
runa_no_remendo     si    0     propria
sola_virada         ini   1     efeito
luva_sem_mao        ini   casas efeito
manto_para_tres     soali 1     seus
pele_pedida         si    0     seus
forro_de_carne      -     0     reage
onde_o_bicho_come   ini   4     efeito    bicho
vendido_no_mato     soali 8     seus
banha_de_caca       ali   1     seus      ferido_ou_sangra
isca_no_frasco      ini   casas efeito
sinal_na_pegada     ini   casas efeito
cova_de_lobo        casa  casas chao
olhos_de_corvo      ini   casas efeito
caca_agradecida     ini   arma  junto
vereda_da_corca     si    0     seus
coracao_cru         si    0     seus
ainda_com_orvalho   soali 1     seus
sarou_no_caminho    soali 1     seus
sumo_do_dia         ali   1     seus
tinta_de_raiz       ini   1     efeito
virar_moita         si    0     seus      ermo
cristal_responde    ini   casas efeito
dizimo_do_mato      casa  casas chao
semente_guardada    ini   casas efeito    sangra
raiz_que_grita      nada  casas todos
paga_quando_sarar   ini   4     efeito    gente
gole_de_prova       ali   1     propria
letra_miuda         ini   8     efeito    gente
ler_o_bolso         ini   8     propria
moeda_de_esmola     ini   4     efeito    gente
troca_no_toco       ali   8     seus      ermo
assinado_em_sangue  ini   arma  junto     feriu_me
meia_dose           soali 1     propria
ponto_escrito       soali 1     seus
sono_no_pano        ini   1     efeito
febre_na_pedra      ini   casas efeito
vela_pelo_doente    ali   casas seus
cama_de_musgo       ali   1     seus      ferido_ou_sangra
ferida_repartida    soali 1     propria
verniz_de_runa      si    0     seus
copo_batizado       ini   1     efeito
frasco_de_centelha  casa  casas propria
oleo_do_altar       ali   1     seus
mae_do_vinagre      soali 1     seus
veneno_com_dono     -     0     reage
cegar_a_runa        ini   1     efeito    lanca
pedra_de_tropeco    casa  casas propria
jura_gravada        si    0     propria
runa_que_pega       casa  casas chao
nome_penhorado      ini   casas propria
porta_esquecida     ini   8     efeito
pecado_contado      ini   8     efeito    gente
chao_calado         ini   arma  junto     aliado_colado
sombra_alugada      ini   casas efeito
"""
for _x in _TABELA.strip().splitlines(): _x = _x.split(); FEITIO[_x[0]] = (_x[1], _x[2], _x[3], tuple(_x[4:]))
LANCE = ('runa_arrancada', 'luva_sem_mao', 'nome_no_caderno', 'nome_penhorado', 'porta_esquecida', 'febre_na_pedra', 'sombra_alugada', 'semente_guardada')      # sem golpe e sem teste do outro: a Conjuração de quem faz contra a Firmeza do alvo
SO_DELE = ('ferro_contou', 'escama_solta')      # o que ele acha no alvo só vale nos golpes dele
NA_HORA = ('chama_morta', 'nome_temido', 'golpe_cinza')      # o medo que se testa na hora (o resto espera o fim da rodada, com as outras fontes)
SEM_GRITO = ('morto', 'dragão')                  # a quem a palavra não chega (o que pede gente que o ouça)


# ---------- quem ouve o quê ----------
def ouve(S, quando, f, **x):
    """o gatilho acontece para f: cada única armada nele responde, na ordem da ficha, até uma dizer algo. Devolve o que ela disse (None: nada)"""
    for k, u in (f.get('unicas') or {}).items():
        if quando not in u['gat']: continue
        fn = unica.feita(k, 'luta')
        if not fn or (f.get('unica_cala') or {}).get(k): continue      # (a mesa a desarmou: `sem PALAVRA`)
        r = fn(S, f, _b(k) if _minha(k, fn) else k, unica.luta_n(f, k), quando, **x)
        if r is not None: return r
    return None


def _todos(S, lado, quando, **x):
    """o gatilho que os do lado `lado` de pé ouvem (o aliado que caiu, o inimigo que chega): o primeiro que responde"""
    for o in _luta().de_pe(S, lado):
        if o.get('unicas'):
            r = ouve(S, quando, o, **x)
            if r is not None: return r
    return None


def _n(f, k):
    """os números da única k de f, se ele a tem, o motor a faz e a mesa não a calou; ou None"""
    q = _ch(f, k); return unica.luta_n(f, q) if q and _minha(q) and not (f.get('unica_cala') or {}).get(q) else None


_NOME = {}
def _nm(k):
    """o nome que o registro diz. O da única; e, na que é de fora da luta e tem nela um uso pequeno com nome próprio ("o Rebite: `fazer rebite em ALVO`, ..."), o nome DO USO: é o que a tabela das
    ORDENS DE AGORA mostra ao lado da ordem (agora._faz_unica, a mesma leitura do texto), e o registro chamava o `fazer vapor` de A GOTA FORTE e o `fazer rebite` de A ÚLTIMA MARTELADA"""
    k = str(k).split(':')[0]
    if k not in _NOME: o = U.hab(k); m = re.match(r'((?:[OoAa]s? )?[A-ZÀ-Ú][^:`",]{1,32}): (?=[`"]fazer )', o.get('luta_extra') or '') if o and o['dominio'] != 'luta' else None; _NOME[k] = m.group(1) if m else o['nome'] if o else 'o remate'
    return _NOME[k]
def _com(n, **mais): m = type(n)(n); m.update(mais); return m      # os números com mais alguma coisa (a cópia; o de baixo é da tabela)
def _sem(n, *ks): m = type(n)(n); [m.pop(k, None) for k in ks]; return m
def _por_conta(n, q):
    """o número que cresce pela conta (o golpe que ele deu nos seus, a casa que ele correu, o filete que corre nele): q contas viram acerto e dano, até o teto"""
    m = _sem(n, 'dano_por_conta', 'dano_teto', 'acerto_por_conta', 'acerto_teto', 'conta')
    if 'dano_por_conta' in n: m['dano'] = round(max(1, n.get('dano') or 1) + min(n['dano_teto'], n['dano_por_conta'] * q), 4)
    if 'acerto_por_conta' in n: m['acerto'] = (n.get('acerto') or 0) + min(n['acerto_teto'], n['acerto_por_conta'] * q)
    return m
def _cam(S, w): import habilidade; return TT.caminho_de(habilidade._familia(S, w)) if not w.get('corpo') else 'corpo'
def _fam(S, w): import habilidade; return habilidade._familia(S, w)
def _bicho(e): return bool(e.get('bicho'))
def _gente(e): return not e.get('bicho') and 'sem vida' not in (e.get('tracos') or ())
def _maldito(S, e): import magia; return magia.maldito(S, e) or 'sem vida' in (e.get('tracos') or ())
def _colado(a, e): return abs(a['x'] - e['x']) <= 1
def _s(n): return '' if n == 1 else 's'


# ---------- OS ESTADOS ----------
def _poe(S, e, k, f, t, c, **mais):
    """o que uma única põe em alguém: c = {campo: valor}, por t turnos DELE (None: até o fim da luta). No inimigo, nunca mais de 3 turnos; o mesmo, da mesma mão, se renova e não soma.
    mais: so/contra (só vale contra este nome), g (quantos golpes dura), se (o que mais o acaba)"""
    if not c: return
    if t is None: ate = SEMPRE
    elif e['lado'] != f['lado']: ate = e['turnos_n'] + min(t, TE.PRAZO_MAX)
    else: ate = e['turnos_n'] + t - (1 if S.get('uni_vez') == e['nome'] else 0)      # (o turno em que ele a faz já conta)
    us = [u for u in e.get('uni') or [] if u['k'] != k or u['de'] != f['nome']]; us.append(dict(k=k, de=f['nome'], ate=ate, c=c, **mais)); e['uni'] = us


def _tira(e, k): e['uni'] = [u for u in e.get('uni') or [] if u['k'] != k]
def _tem(e, k): return next((u for u in e.get('uni') or [] if u['k'] == k and u['ate'] >= e['turnos_n']), None)


def _cobre(S, a, f):
    if a['lado'] != f['lado']: return False
    if a.get('x') is not None: return abs(f['x'] - a['x']) <= a['casas']
    d = L.por_nome(S, a['de']); return bool(d) and d['estado'] == 'pe' and abs(d['x'] - f['x']) <= a['casas']


def _ests(S, f):
    """os estados que valem em f agora: os dele e os das auras que o cobrem"""
    us = f.get('uni'); au = S.get('uni_auras')
    if not us and not au: return ()
    return [u for u in us or () if u['ate'] >= f['turnos_n']] + [a for a in au or () if _cobre(S, a, f)]


def _st(S, f, campo, contra=None):
    """a soma de um campo nos estados de f (o que só vale contra um nome pede `contra`, o lutador)"""
    v = 0
    for u in _ests(S, f):
        if campo in u['c'] and (u.get('contra') is None or contra is not None and u['contra'] == contra['nome']): v += u['c'][campo]
    return v


def _prox(S, f, k, n, alvo=None, golpes=1, turnos=None, se=False, de=None, livre=False):
    """arma os próximos golpes de f: o que n diz vai no golpe (acerto, dano, sangra...). se: só se gasta (e só se paga) se acertar"""
    ps = [p for p in f.get('uni_prox') or [] if p['k'] != k or p.get('alvo') != alvo]
    ps.append(dict(k=k, n=n, alvo=alvo, g=golpes, ate=SEMPRE if turnos is None else f['turnos_n'] + turnos - (1 if S.get('uni_vez') == f['nome'] else 0), se=se, de=de or f['nome'], livre=livre)); f['uni_prox'] = ps


UMA_VOZ = ('pendao', 'formar')                       # (o Alferes) uma ordem de cada vez: a segunda recolhe a primeira


def _aura(S, f, k, casas, t, c, x=None, **mais):
    au = [a for a in S.get('uni_auras') or [] if a['de'] != f['nome'] or a['k'] != k and not (k in UMA_VOZ and a['k'] in UMA_VOZ)]
    au.append(dict(k=k, de=f['nome'], lado=f['lado'], casas=casas, x=x, ate=f['turnos_n'] + t - 1 if t is not None else SEMPRE, c=c, **mais)); S['uni_auras'] = au


# ---------- O QUE AS ÚNICAS FAZEM, UM POR UM ----------
def _firme(S, e, f=None):
    """não se empurra, puxa nem derruba com golpe comum: a lei de derrubar (quem é maior, o firme, o imaterial, quem o bicho agarra), e o que a única firmou"""
    import habilidade
    return bool(_st(S, e, 'sem_deslocar')) or not habilidade._move(S, f or e, e)


def _empurra(S, f, e, dx, q):
    """leva e até q casas para o lado dx, sem golpe livre; o lugar armado em que ele cai, pega"""
    if e['estado'] != 'pe' or q <= 0 or _firme(S, e, f): return 0
    import habilidade
    de = e['x']; m = 0
    for _ in range(q):
        if not habilidade._desliza(S, e, dx, 1): break
        m += 1
        if pisa(S, e) or habilidade._desliza.parou: q = m; break      # (variedade) (o q: foi a armadilha que o parou, e não a parede)
    if m: L.diz(S, f"    {e['nome']} vai {m} casa{_s(m)} para {'trás' if dx == -L.frente(e) else 'a frente'}")
    if S.get('var'): habilidade._bateu(S, f, e, dx, q, m)      # (variedade)
    return m


def _anda_livre(S, f, dx, q, atravessa=False):
    """f anda até q casas para o lado dx sem golpe livre (atravessa: passa por cima de quem está no caminho e para na primeira casa em que cabe)"""
    import habilidade
    if L._nao_anda(S, f) or f['chao']: return 0
    if S.get('boca') and dx == L.frente(f) and __import__('sombra').segura_a_boca(S, f): return 0      # (a equipe, sombra) nem a única que responde sozinha leva para a frente quem segura a boca
    if not atravessa:
        m = 0
        for _ in range(q):
            if not habilidade._desliza(S, f, dx, 1, f['nome']): break      # (variedade)
            m += 1
            if pisa(S, f) or habilidade._desliza.parou: break      # (variedade)
        return m
    cheia = lambda x: any(o['x'] == x for o in L.inimigos(S, f)) or bool(S.get('var') and G.algum('luta.barra', S, f, x)); m = next((i for i in range(q, 0, -1) if not cheia(f['x'] + dx * i)), 0)      # (variedade)
    if m: f['x'] += dx * m; pisa(S, f); L._pisou(S, f, f['x'] - dx * m, f['nome'])      # (variedade)
    return m


def _medio(S, f, e, w=None):
    """o golpe médio de f em e, no tronco: a medida do que fere sem golpe (o fogo jogado, a estaca, o raio)"""
    w = w or L.arma_de(S, f); nd, fd = map(int, w['dado'].split('d')); tr = e['partes'].get('tronco')
    prot = max(T.NU, tr['rd'] * T.MATRIZ[w['golpe']][tr['material']]) if tr and L.inteiro(S, tr['item']) and w['golpe'] in T.MATRIZ else T.NU
    return nd * (fd + 1) / 2 * T.K_DANO * w['mult'] / prot * w['fmult']


def _guarda_m(S, e): import magia; return magia.guarda(S, e)[0]


def _fere(S, f, e, d, que, queima=False):
    """a única tira PV sem golpe: o PV, a ferida, a queda (como o fim do golpe)"""
    d = int(d)
    if d <= 0 or e['estado'] != 'pe': return 0
    d = max(0, int(d * (1 - min(0.75, _st(S, e, 'reduz'))))); el = 'fogo' if queima else None      # (variedade)
    if S.get('var'): d = max(0, int(G.passa('luta.feitico', d, S, f, e, que, el)))      # (variedade) (k aqui é o texto do que fere)
    e['pv'] -= d; S['dano_r'] += d / e['pvmax']      # (variedade)
    if e['lado'] != f['lado']: e['agressor'] = f['nome']; L._feriu(f, e)
    if e.get('funda') is None: e['funda'] = 0
    L.diz(S, f"    {que}: {d} em {e['nome']} ({max(e['pv'], 0)}/{e['pvmax']})")
    if e['pv'] <= 0: L._cai(S, e, d)
    elif d >= e['pvmax'] * T.FERIDA: L._ferida(S, e, T.ONDE[L.D.d(10)], d >= e['pvmax'] * T.FERIDA_GRAVE, dict(efeitos={}, queima=queima), d)
    if e['estado'] == 'pe' and S.get('magia') and e.get('canaliza'): import magia; magia.apanhou(S, e, d, d >= e['pvmax'] * T.FERIDA)
    if S.get('var') and d > 0: G.avisa('luta.feiticou', S, f, e, d, que, el)      # (variedade)
    return d


def _cura(S, g, q, de=None, k=None):      # (variedade)
    """PV de volta, dentro do teto da cura do dia"""
    teto = max(0, int(g['pvmax'] * T.CURA_TETO) - g.get('curado', 0)); q = max(0, min(int(q), g['pvmax'] - g['pv'], teto)); q = L._cura(S, g, q, de, 'única', k, teto)      # (variedade)
    if q: g['pv'] += q; g['curado'] = g.get('curado', 0) + q; S['dano_r'] -= q / g['pvmax']
    return q


def _fecha(S, g, q):
    """fecha até q filetes, do mais forte ao mais fraco (o da ferida conta)"""
    m = 0
    while m < q:
        fs = [x for x in g['filetes'] if not (len(x) > 3 and x[3])]; pior = max(fs, key=lambda x: x[0] * x[1], default=None)
        if g['sangra'] and (pior is None or g['sangra'][0] * g['sangra'][1] >= pior[0] * pior[1]): g['sangra'] = None; g.pop('queimando', None)
        elif pior: g['filetes'].remove(pior)
        else: break
        m += 1
    return m


def _sangrando(e): return bool(e.get('sangra') or e.get('filetes'))


def menos_mal(S, e): return _passiva(S, e, 'couro_fervido', 'fogo', 0)      # (o Couro Fervido) quantas rodadas a menos o fogo ou o veneno que ia pegar nele dura; gasta o uso da luta


def _corre(S, f, e, k, v, base, fogo=False, sem_atar=False):
    """um filete [fração do golpe, rodadas] em e: de sangue, ou de fogo"""
    if e['estado'] != 'pe' or base <= 0 or not fogo and 'sem vida' in (e.get('tracos') or ()): return
    q = max(1, int(base * v[0])); r = v[1] + (0 if fogo else _st(S, e, 'filete_mais'))
    if fogo and e.get('unicas'): r -= menos_mal(S, e)
    if fogo: r -= _st(S, e, 'filete_menos'); _tira(e, 'brasa_na_cinza:x')
    if r <= 0: return
    if fogo and 'água' in S['tempo']: L.diz(S, '    a água não deixa o fogo pegar'); return
    L._filete(S, e, q, r, 'fogo' if fogo else k, soma=fogo, sem_atar=sem_atar); L.diz(S, f"    {e['nome']} {'pega fogo' if fogo else 'sangra'}: {q} por {r} rodada{_s(r)}")


def _tira_acao(S, e, q=1):
    """perde a próxima ação; nunca em dois turnos seguidos, nem somado a um turno já perdido"""
    if e['estado'] != 'pe' or e.get('perde_turno') or e.get('uni_tirou', -9) >= e['turnos_n'] - 1 and e.get('uni_tirou', -9) >= 0: return False
    e['uni_tirou'] = e['turnos_n']; e['atordoado'] = max(e['atordoado'], q); L.diz(S, f"    {e['nome']} perde a próxima ação"); return True


def _testa(S, e, atr, cd, que, k=None):
    """e rola 2d20 + o atributo contra cd. True: falhou (e a única pega). A Resistência da classe dele entra, se é da família do que a única `k` faz"""
    atr = 'Força' if atr.startswith('Força') else atr
    rf = (e.get('classe') or {}).get('resist_fam') if k else None
    t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(e, atr) + T.bonus_luta((e.get('atributos') or {}).get(atr, 50)) + (max([rf.get(U.sem_acento(x), 0) for x in U.familias(U.hab(k))] or [0]) if rf else 0)
    L.diz(S, f"    {que}: {atr} de {e['nome']}, {t} contra {cd}: {'aguenta' if t >= cd else 'falha'}"); return t < cd


_TRUQUE = {}
def _da_trad(tr):
    """um feitiço de cada tradição, só para o magia.conj saber por qual mão ele lança"""
    if not _TRUQUE:
        for k, v in T.FEITICOS.items():
            if v['de'] != 'todas': _TRUQUE.setdefault(v['de'], k)
    return _TRUQUE[tr]


def _conjura(S, f, uk=None):
    """a Conjuração de f na melhor tradição dele (quem não lança responde com a mão que tem: a do foco nenhum)"""
    import magia
    mt = f.get('m_trad') or {}; tr = f.get('tradicao') if f.get('tradicao') in T.TRADICOES else max(T.TRADICOES, key=lambda t: mt.get(t, 0)); k = _da_trad(tr); b, c = magia.conj(S, f, k)[:2]
    return (_foco_na_mao(S, f, uk, b, c) if uk and U.hab(uk) else b), k


def _lance(S, f, e, k, mais=0):
    """a Conjuração de f contra a Firmeza de e. True: pega"""
    import magia
    b, fk = _conjura(S, f, k); j = magia.jogada(b + mais + magia._d4_lance(f, fk)); fz = magia.firmeza(S, e); ok = j['crit'] or not j['falha'] and j['total'] >= fz
    L.diz(S, f"    {_nm(k)}: Conjuração {L._n(j['total'])} contra a Firmeza {L._n(fz)} de {e['nome']}: {'PEGA' if ok else 'não pega'}"); return ok


def _raio(S, f, e, q, k):
    """dano de magia do tamanho de q golpes da arma dele: a Conjuração contra a Defesa, e a guarda contra o feitiço (o amuleto), não a armadura"""
    import magia
    if e['estado'] != 'pe': return 0
    b, fk = _conjura(S, f, k); j = magia.jogada(b + magia._d4_lance(f, fk)); df = magia.defesa(S, f, e, False)
    if j['falha'] or j['total'] < df and not j['crit']: L.diz(S, f"    {_nm(k)} em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}, erra"); return 0
    w = L.arma_de(S, f); nd, fd = map(int, w['dado'].split('d')); base = sum(L.D.d(fd) for _ in range(nd)) * T.K_DANO * w['mult'] * w['fmult'] / _guarda_m(S, e)
    return _fere(S, f, e, base * q * (2 if j['crit'] else 1), f"{_nm(k)} ({L._n(j['total'])} contra {L._n(df)})")


def _joga(S, f, e, dado, k, frac=1, queima=False):
    """o dano de dados do que se joga ou cospe: passa pela guarda contra o fogo (como o feitiço), sem jogada de acerto"""
    w = L.arma_de(S, f); return _fere(S, f, e, L.rola(dado) * T.K_DANO * T.MULT[w['cat']] / _guarda_m(S, e) * w['fmult'] * frac, _nm(k), queima)


def _medo(S, f, e, k, cd):
    """uma fonte nova de medo: testa no fim da rodada, junta com as outras; as de NA_HORA, já"""
    if e['estado'] != 'pe' or e.get('moral') == 'firme': return
    if k in NA_HORA: L._moral(S, e, _nm(k), cd=cd)
    else: e['medo_fontes'][f"{k}:{f['nome']}"] = max(cd, e['medo_fontes'].get(f"{k}:{f['nome']}", 0))


def _rende(S, f, e, k, cd):
    """testa a coragem contra cd ou se rende (só gente; quem o jogador comanda só fraqueja; o chefe não se rende)"""
    if e['estado'] != 'pe' or not _gente(e) or e.get('moral') == 'firme': return False
    t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(e, 'Vontade') + e['vontade_b'] + e.get('coragem', 0) + L.da_mao(S, e, 'coragem') + L._fixo(S, e, 'coragem'); L.diz(S, f"    {_nm(k)}: a coragem de {e['nome']}, {t} contra {cd}: {'aguenta' if t >= cd else 'falha'}")
    if t >= cd: return False
    if e.get('controla'): e['abalado'] = True; L._para(S, e, f"{e['nome']} fraquejou ({_nm(k)})"); return True
    if S.get('var') and G.primeiro('luta.quebra', S, e, True) == 'fica': e['abalado'] = e['acuado'] = True; return True      # (variedade) quem não tem voz abre as mãos e espera
    L._rende(S, e); return True


def _medo_desce(S, g, q):
    for _ in range(q):
        if g.get('acuado'): g['acuado'] = False; g['abalado'] = True
        elif g['abalado']: g['abalado'] = False
        else: return
    L.diz(S, f"    {g['nome']} {'fica só abalado' if g['abalado'] else 'fica firme'}")


def _solta(S, g, q):
    """tira até q males: o chão, o atordoado, o preso, o agarrado"""
    m = 0; est = g.get('est') or {}
    for nome, ha, tira in (('o atordoado', g['atordoado'] or g.get('perde_turno'), lambda: g.update(atordoado=0, perde_turno=False)), ('o chão', g['chao'], lambda: g.update(chao=False)),
                           ('o preso', est.get('preso') or preso(S, g), lambda: (est.pop('preso', None), g.update(uni=[dict(u, c={a: b for a, b in u['c'].items() if a != 'preso'}) for u in g.get('uni') or []]))), ('o agarrão', g.get('agarrado'), lambda: g.update(agarrado=None))):
        if ha and m < q: tira(); m += 1; L.diz(S, f"    {g['nome']} sai d{nome}")
    return m


def preso(S, f):
    """a única o prende (ou ele mesmo se plantou): não anda. (luta._nao_anda)"""
    return any(u['c'].get('preso') or u['c'].get('parado') for u in _ests(S, f))


def _cala(S, e, t, k, f):
    _poe(S, e, k + ':cala', f, t, dict(calado=1)); L.diz(S, f"    {e['nome']} fica sem voz por {min(t, TE.PRAZO_MAX)} turno{_s(t)}: não lança")
    if e.get('canaliza'): import magia; magia.perde(S, e, 'sem teste')


def calado(S, f): return bool(_st(S, f, 'calado'))
def sem_folego(S, f): return bool(_st(S, f, 'sem_folego')) or any(f['x'] in c['x'] and c['n'].get('sem_folego') and (c['todos'] or c['lado'] != f['lado']) for c in S.get('uni_chao') or ())


def _dorme(S, e, t, k, f):
    """as peças de e emudecem: os efeitos da arma, da armadura e do foco não valem"""
    _poe(S, e, k + ':dorme', f, t, dict(dorme=1))
    for w in (e['arma'], e.get('arma2')):
        if w and w.get('efeitos'): e.setdefault('uni_mudas', []).append([w['item'], w['efeitos']]); w['efeitos'] = {}
    L.diz(S, f"    as peças de {e['nome']} emudecem por {min(t, TE.PRAZO_MAX)} turno{_s(t)}")


def dorme(S, f): return bool(_st(S, f, 'dorme'))
def fixa(S, e): return bool(_st(S, e, 'sem_deslocar'))                # ninguém o derruba nem o tira do lugar
def sem_escudo(S, f): return bool(_st(S, f, 'sem_escudo'))
def nao_foge(S, f): return bool(_st(S, f, 'nao_foge'))                # (o Pendão, na Plena) quem quebraria fica acuado, e não foge
def vida(S, f): return max([f.get('uni_morte', 0)] + [a['c']['morte_mais'] for a in S.get('uni_auras') or () if 'morte_mais' in a['c'] and _cobre(S, a, f)])      # o que soma no dado de quem está caído


def _acorda(S, e):
    for it, ef in e.pop('uni_mudas', None) or ():
        for w in (e['arma'], e.get('arma2')):
            if w and w['item'] == it and not w.get('efeitos') and w['cat']: w['efeitos'] = ef


def _troca_arma(S, f):
    """a outra arma vem à mão sem gastar ação"""
    if f.get('arma2') and not f['sem_arma'] and not f.get('bicho'): f['arma'], f['arma2'] = f['arma2'], f['arma']; f['recarga'] = 0; L.segue_mao(S, f); L.diz(S, f"    {f['nome']} troca de arma: {f['arma']['nome']}"); return True
    return False


# ---------- EM QUEM ELA PEGOU ----------
def _no_alvo(S, f, e, k, n, d=0, w=None, parte=None, j=None):
    """tudo o que a linha põe no inimigo e. d: o dano do golpe (0: não houve golpe, ou o ferro não passou). Cada número tem o seu lugar no motor (o vocabulário das únicas)"""
    w = w or L.arma_de(S, f); golpe = parte is not None; pc = e['partes'].get(parte) if golpe else None; vest = bool(pc and L.inteiro(S, pc['item'])) if golpe else True; pc = pc or dict(cat=w['cat'])
    if e['estado'] == 'morto' and 'nao_ergue' in n and n['nao_ergue']: e['erguido'] = True; L.diz(S, f"    {e['nome']} não se levanta mais"); return
    if 'cura_do_dano' in n and golpe and n['cura_do_dano'] and f['estado'] == 'pe':
        g = _cura(S, f, d * n['cura_do_dano'], f, k); L.diz(S, f"    {_nm(k)}: {f['nome']} recupera {g} ({f['pv']}/{f['pvmax']})") if g else None      # (variedade)
        if not d and U.hab(k).get('remate') is None and k.startswith('remate'): f['fol'] = min(f['folmax'], f['fol'] + 1)
    if e['estado'] != 'pe': return
    base = d if golpe else _medio(S, f, e, w); t = n.get('turnos') or 1; c = {}
    # o que muda no corpo dele por uns turnos
    if 'acerto_alvo' in n and (k != 'elmo_amassado' or e['partes'].get('cabeça')) and (k != 'fiado'): c['acerto'] = n['acerto_alvo']
    if 'defesa_alvo' in n: c['defesa'] = n['defesa_alvo']
    if 'coragem_alvo' in n: c['coragem'] = n['coragem_alvo']
    if 'firmeza_alvo' in n: c['firmeza'] = n['firmeza_alvo']
    if 'dano_alvo' in n: c['dano_m'] = n['dano_alvo']
    if 'anda_menos' in n and n['anda_menos']: c['anda_menos'] = n['anda_menos']
    if 'nao_se_esconde' in n: c['a_vista'] = 1
    if 'sem_folego' in n and n['sem_folego']: c['sem_folego'] = 1
    if 'folego_tira_por_turno' in n and n['folego_tira_por_turno']: c['folego_tira'] = n['folego_tira_por_turno']
    if 'sangra_se_ataca' in n: c['sangra_se_ataca'] = n['sangra_se_ataca']
    if 'maldito_sempre' in n and n['maldito_sempre'] and _maldito(S, e): c['sangra_sempre'] = 1
    if 'acerto_do_aliado' in n: c['acerto_em'] = n['acerto_do_aliado']      # (quem é do lado de quem a fez acerta melhor nele)
    if 'sem_escudo' in n and n['sem_escudo'] and e.get('escudo'): c['sem_escudo'] = 1
    if 'vira_alvo' in n: c['vira_alvo'] = 1
    if 'bicho_vira' in n: c['isca'] = 1; t = max(t, n['bicho_vira'])
    if 'nao_o_golpeia' in n: c['nao_golpeia'] = 1
    if 'prende' in n and n['prende'] and not (e.get('ocupa', 1) > f.get('ocupa', 1) and k not in ('cerca_viva',)): c['preso'] = 1; t = max(t, n['prende']) if 'turnos' not in n else t
    if 'protecao_alvo' in n and (n.get('turnos') or n.get('ate') or n.get('golpes')) and k != 'ultima_martelada': c['prot'] = n['protecao_alvo']
    if 'critico_em' in n and k == 'ponto_mole': c['critico_em'] = n['critico_em']
    if 'sem_escudo' in n and not e.get('escudo') and k == 'porta_abaixo': c['acerto'] = c.get('acerto', 0) - 1      # (quem não tem escudo leva o tranco no braço)
    x = {}
    if n.get('ate'): t = None                              # (até o fim da luta)
    if k in SO_DELE or k == 'ponto_mole' and str(n.get('vale_para', '')).startswith('ele'): x['contra'] = f['nome']
    if 'golpes' in n and 'protecao_alvo' in n and not golpe: x['g'] = n['golpes']; t = None
    if 'cd' in n and 'teste' in n and 'prende' in n and n['teste'].startswith('Força') and k == 'grilhao': x['solta'] = [n['teste'], n['cd']]
    if k == 'ultima_martelada' and 'protecao_alvo' in n and n.get('ate') and golpe:      # (o Rebite) é A PEÇA ATINGIDA que protege menos até o fim da luta, e não a armadura inteira: o estado guarda qual (protecao). Na parte nua não há emenda
        if vest: _poe(S, e, k + ':peca', f, None, dict(prot=n['protecao_alvo']), peca=pc['item']); L.diz(S, f"    {pc['nome']} de {e['nome']} protege {round(-100 * n['protecao_alvo'])}% a menos até o fim da luta")
        else: L.diz(S, f"    {_nm(k)}: {e['nome']} não veste nada ali ({parte}), e não há emenda onde bater")
    if c: _poe(S, e, k, f, t, c, **x); L.diz(S, f"    {e['nome']}: " + ', '.join(f'{DIZ[a]}{_mais(a, b)}' for a, b in c.items() if a in DIZ) + (f" ({'até o fim da luta' if t is None else f'{min(t, TE.PRAZO_MAX)} turno' + _s(min(t, TE.PRAZO_MAX))})" if 'g' not in x else f" (nos próximos {x['g']} golpes)")) if any(a in DIZ for a in c) else None
    # o que acontece já
    if 'sangra' in n and n['sangra'] and (golpe or k not in ('grilhao',)): _corre(S, f, e, k, n['sangra'], base, sem_atar=bool(n.get('sem_atar')))
    if 'queima' in n and n['queima']: _corre(S, f, e, k, n['queima'], base, fogo=True, sem_atar=bool(n.get('sem_atar')))      # (a equipe, catálogo) o fogo que a mão não apaga
    if 'filete_mais' in n and n['filete_mais'] and _sangrando(e):
        for z in e['filetes']: z[1] = min(TE.PRAZO_MAX, z[1] + n['filete_mais'])
        if e['sangra']: e['sangra'][1] += n['filete_mais']
        L.diz(S, f"    o sangue de {e['nome']} corre por mais {n['filete_mais']} rodada{_s(n['filete_mais'])}")
    if 'folego_tira' in n and n['folego_tira'] and 'folego_tira' not in c: e['fol'] = max(0, e['fol'] - n['folego_tira']); L.diz(S, f"    {e['nome']} perde {n['folego_tira']} de fôlego ({max(0, e['fol'])})")
    if 'mana_tira' in n and e.get('mana'): q = min(e['mana'], n['mana_tira']); e['mana'] -= q; L.diz(S, f"    {e['nome']} perde {q} de Mana")
    if 'mana' in n and n['mana'] and f.get('mana_max'): f['mana'] = min(f['mana_max'], f['mana'] + n['mana'])
    if 'silencia' in n and n['silencia']: _cala(S, e, n['silencia'], k, f)
    if 'pecas_dormem' in n: _dorme(S, e, n['pecas_dormem'], k, f)
    if 'perde_canalizado' in n and n['perde_canalizado'] and e.get('canaliza'): import magia; magia.perde(S, e, 'sem teste')
    if 'exposto' in n and n['exposto']: L._prazo(S, e, 'exposto', n['exposto']); L.diz(S, f"    {e['nome']} fica exposto")
    if 'amolece' in n and n['amolece']: L._prazo(S, e, 'amolecido', n['amolece']); L.diz(S, f"    {e['nome']} amolece")
    if 'sem_reacao' in n and n['sem_reacao']: e['reac'] = 0; _poe(S, e, k + ':reac', f, 1, dict(sem_reacao=1)) if not golpe else None
    if 'desarma' in n and not e.get('bicho') and not e['sem_arma'] and e['arma']['cat'] is not None and 'mãos' not in e['arma']['nome']: e['sem_arma'] = True; e['uni_larga'] = 1; L.diz(S, f"    a arma de {e['nome']} cai"); L._para(S, e, f"{e['nome']} foi desarmado", so_controlado=True)
    if 'durabilidade_alvo' in n and not e.get('bicho'): L._gasta(S, e, e['arma'], -n['durabilidade_alvo']) if k not in ('ultima_martelada',) and not k.startswith('remate') else _come_peca(S, e, parte, -n['durabilidade_alvo'])
    if 'durabilidade_vezes' in n and golpe and k == 'bigorna_real': _meia_peca(S, f, e, parte, n['durabilidade_vezes'], w)
    if 'afasta' in n and n['afasta']: _empurra(S, f, e, 1 if e['x'] > f['x'] or e['x'] == f['x'] and L.frente(f) > 0 else -1, n['afasta'])
    if 'puxa' in n and n['puxa']: _empurra(S, f, e, 1 if f['x'] > e['x'] else -1, min(n['puxa'], max(0, abs(f['x'] - e['x']) - 1)))
    if 'cai' in n and L._derruba(S, f, e) and not _st(S, e, 'sem_deslocar'): e['chao'] = True; L.diz(S, f"    {e['nome']} vai ao chão")
    if 'derruba' in n and n['derruba'] and not _st(S, e, 'sem_deslocar'): L._carga(S, e, w, 'pernas', n['derruba'], pc, vest, False)
    if 'atordoa' in n and n['atordoa']: L._carga(S, e, w, 'cabeca', n['atordoa'], pc, vest, False)
    if 'tira_acao' in n and n['tira_acao'] and (k not in ('golpe_fera',) or (j or {}).get('crit')): _tira_acao(S, e, n['tira_acao'])
    if 'cai_a_bolsa' in n and (e.get('carga') or e.get('elixires')): e['uni_bolsa'] = [e.get('carga') or {}, e.get('elixires') or []]; e['carga'] = {}; e['elixires'] = []; L.diz(S, f"    a bolsa de {e['nome']} cai no chão: não bebe mais nada nesta luta")
    if 'medo' in n and n['medo'] and (k not in ('fogo_do_vizinho', 'dente_na_liga') or _bicho(e)): _medo(S, f, e, k, n['medo'])
    if 'dano_raio' in n and golpe: _raio(S, f, e, n['dano_raio'], k)
    if 'acerto_depois' in n and n['acerto_depois'] and k != 'ponta_garganta': _prox(S, f, k + ':depois', dict(acerto=n['acerto_depois']), e['nome'], 1, 2)


JA_DIZ_MENOS = ('reduz', 'reduz_feitico', 'escuro_pena', 'pena_da_ferida')      # as que já dizem "menos" na palavra: o número vai sem sinal ("leva menos (20%)"; o quadro dizia "leva menos +20%")
def _mais(a, b): return f' {b:+d}'.replace('-', '−') if isinstance(b, int) and not isinstance(b, bool) and a in ('acerto', 'defesa', 'coragem', 'firmeza', 'acerto_em', 'resist') else f' ({round(100 * b)}%)' if isinstance(b, float) and a in JA_DIZ_MENOS else f' {round(100 * b):+d}%'.replace('-', '−') if isinstance(b, float) else ''
DIZ = {'reduz_feitico': 'o feitiço fere menos', 'acerto': 'acerto', 'defesa': 'Defesa', 'coragem': 'coragem', 'firmeza': 'Firmeza', 'dano_m': 'dano', 'anda_menos': 'anda menos', 'a_vista': 'não se esconde', 'sem_folego': 'não toma fôlego', 'folego_tira': 'perde fôlego a cada turno',
       'sangra_se_ataca': 'sangra a cada golpe que der', 'acerto_em': 'os outros o acertam melhor,', 'sem_escudo': 'fica sem o escudo', 'vira_alvo': 'o próximo golpe dele vai em outro', 'isca': 'os bichos vão nele', 'nao_golpeia': 'não golpeia quem o parou',
       'preso': 'PRESO, não anda', 'prot': 'a armadura protege', 'critico_em': 'o crítico abre mais cedo', 'resist': 'resistência', 'reduz': 'leva menos', 'sem_deslocar': 'ninguém o tira do lugar', 'sem_flanco': 'o cerco não pesa',
       'defesa_de_longe': 'some para quem atira', 'cobertura': 'tem cobertura', 'protecao': 'a armadura protege', 'escuro_pena': 'o escuro pesa menos', 'dano': 'bate mais forte', 'pena_da_ferida': 'a ferida pesa menos'}


def _come_peca(S, e, parte, q):
    """a peça de armadura atingida perde q de durabilidade"""
    pc = e['partes'].get(parte)
    if pc and L.inteiro(S, pc['item']) and not e.get('bicho'): L._gasta_armadura(S, e, pc['nome'], pc['item'], q); L.diz(S, f"    {pc['nome']} de {e['nome']} perde {q} de durabilidade")


def _meia_peca(S, f, e, parte, v, w):
    """a peça atingida (a da armadura; na parte nua, a arma do outro), se é pior que a arma de quem bate, fica com v da durabilidade que tem"""
    pc = e['partes'].get(parte)
    if pc and L.inteiro(S, pc['item']) and pc['cat'] <= w['cat'] and not e.get('bicho'): it = S['itens'][pc['item']]; _come_peca(S, e, parte, max(1, int(it['dur'][0] * (1 - v))))
    elif not e.get('bicho') and 'mãos' not in e['arma']['nome'] and e['arma']['cat'] <= w['cat']: it = S['itens'][e['arma']['item']]; q = max(1, int(it['dur'][0] * (1 - v))); L.diz(S, f"    {e['arma']['nome']} de {e['nome']} perde {q} de durabilidade"); L._gasta(S, e, e['arma'], q)


# ---------- NOS SEUS ----------
def _nos_seus(S, f, g, k, n):
    """tudo o que a linha põe em si ou num aliado g"""
    t = n.get('turnos'); c = {}
    if 'acerto' in n and k not in ('vento_na_cara', 'ja_morri', 'fogo_sem_lenha'): c['acerto'] = n['acerto']
    if 'defesa' in n: c['defesa'] = n['defesa']
    if 'coragem' in n: c['coragem'] = n['coragem']
    if 'firmeza' in n: c['firmeza'] = n['firmeza']
    if 'defesa_do_aliado' in n: c['defesa'] = n['defesa_do_aliado']
    if 'resist' in n: c['resist'] = n['resist']; fm = U.sem_acento(n.get('familia') or ''); c.update(resist_fam=fm) if fm else None
    if 'dano' in n and 'golpes' not in n: c['dano'] = round(n['dano'] - 1, 4)
    if 'reduz' in n and k != 'ferida_repartida': c['reduz'] = n['reduz']
    if 'protecao' in n: c['protecao'] = n['protecao']
    if 'sem_deslocar' in n: c['sem_deslocar'] = 1
    if 'sem_flanco' in n: c['sem_flanco'] = 1
    if 'escuro_pena' in n: c['escuro_pena'] = 1 - n['escuro_pena']
    if 'defesa_de_longe' in n: c['defesa_de_longe'] = n['defesa_de_longe']
    if 'cobertura' in n: c['cobertura'] = n['cobertura']
    if 'pena_da_ferida' in n: c['pena_da_ferida'] = 1 - n['pena_da_ferida']
    if 'anda_menos_eu' in n: c['anda_menos'] = n['anda_menos_eu']
    if 'seu_passo' in n and n['seu_passo'] == 0: c['parado'] = 1
    if 'quem_bate' in n and n['quem_bate']: c['quem_bate'] = n['quem_bate']
    if 'cura_por_rodada' in n: c['cura_por_rodada'] = n['cura_por_rodada']
    if 'morte_mais' in n and g['estado'] == 'caido': g['uni_morte'] = max(g.get('uni_morte', 0), n['morte_mais']); L.diz(S, f"    {g['nome']} agarra-se à vida (+{n['morte_mais']} no dado da morte)")
    if 'turnos_no_mato' in n and S.get('ermo') is not None: t += n['turnos_no_mato']
    if 'acoes_mais' in n and n['acoes_mais']:
        if (t or 1) > 1 or S.get('uni_vez') != g['nome']: c['acoes_mais'] = n['acoes_mais']
        if S.get('uni_vez') == g['nome']: g['_uni_mais'] = g.get('_uni_mais', 0) + n['acoes_mais']      # (no turno dele: sai já, no laço das ações do luta._turno)
        L.diz(S, f"    {g['nome']} ganha {n['acoes_mais']} ação")
    if 'acoes_depois' in n and n['acoes_depois']: g['uni_menos'] = g.get('uni_menos', 0) - n['acoes_depois']
    if 'cansaco_se_acaba_antes' in n and n['cansaco_se_acaba_antes']: g['uni_deve'] = [g['turnos_n'] + 1, n['cansaco_se_acaba_antes']]
    if 'pv_pct_fim' in n: c['cobra_fim'] = n['pv_pct_fim']
    if k in ('cadeira_da_cama', 'ja_morri', 'sumo_do_dia') and not n.get('turnos'): t = None
    if g['estado'] == 'pe' and c: _poe(S, g, k, f, t if t or k in ('cadeira_da_cama', 'sumo_do_dia', 'brasa_na_cinza') else 1, c); y = [f'{DIZ[a]}{_mais(a, b)}' for a, b in c.items() if a in DIZ]; L.diz(S, f"    {g['nome']}: {', '.join(y)}" + (f' ({t} turno{_s(t)})' if t and t < 50 else '')) if y else None
    # o que acontece já
    if 'cura_pct' in n and n['cura_pct']: q = _cura(S, g, g['pvmax'] * n['cura_pct'], f, k); L.diz(S, f"    {g['nome']} recupera {q} ({g['pv']}/{g['pvmax']})" if q else f"    a cura do dia de {g['nome']} já chegou ao teto, ou não havia o que curar")      # (variedade)
    if 'fecha_filete' in n and n['fecha_filete']: q = _fecha(S, g, n['fecha_filete']); L.diz(S, f"    fecha {q} filete{_s(q)} de {g['nome']}") if q else None
    if 'folego' in n and n['folego']: a = max(0, g['fol']); g['fol'] = min(g['folmax'], a + n['folego']); L.diz(S, f"    {g['nome']} toma {g['fol'] - a} de fôlego ({g['fol']}/{g['folmax']})") if g['fol'] > a else None
    if 'mana' in n and n['mana'] and g.get('mana_max'): g['mana'] = min(g['mana_max'], g['mana'] + n['mana'])
    if 'medo_desce' in n and n['medo_desce']: _medo_desce(S, g, n['medo_desce'])
    if 'tira_estados' in n: _solta(S, g, n['tira_estados'])
    if 'de_pe' in n and g['chao'] and g['estado'] == 'pe': g['chao'] = False; L.diz(S, f"    {g['nome']} levanta")
    if 'apaga_fogo' in n and (any(x[2] == 'fogo' for x in g['filetes']) or g.get('queimando')): g['filetes'] = [x for x in g['filetes'] if x[2] != 'fogo']; g['sangra'] = None if g.pop('queimando', None) else g['sangra']; L.diz(S, f"    o fogo em {g['nome']} se apaga")
    if 'veneno_recua' in n and g.get('veneno'): g['veneno'][1] -= n['veneno_recua']; g['veneno'] = g['veneno'] if g['veneno'][1] > 0 else None; L.diz(S, f"    o veneno em {g['nome']} {'cansa' if g['veneno'] else 'acaba'}")
    if 'fecha_veneno' in n and n['fecha_veneno'] and g.get('veneno'): g['veneno'] = None; L.diz(S, f"    o veneno sai de {g['nome']}")
    if 'veneno_recua' in n and k == 'sarou_no_caminho': (g.get('est') or {}).pop('enjoo', None)
    if 'pv_custa_alvo' in n: q = min(g['pv'] - 1, max(1, int(g['pvmax'] * -n['pv_custa_alvo']))); g['pv'] -= max(0, q); g['pv_preco'] = g.get('pv_preco', 0) + max(0, q); L.diz(S, f"    dói: {g['nome']} paga {q} ({g['pv']}/{g['pvmax']})")
    if 'puxa' in n and g is not f:
        import habilidade
        dx = 1 if f['x'] > g['x'] else -1; q = min(n['puxa'], max(0, abs(f['x'] - g['x']) - 1)); m = 0
        while m < q: g['x'] += dx; m += 1
        L._pisou(S, g, g['x'] - dx * m, '')      # (variedade)
        L.diz(S, f"    {g['nome']} vem {m} casa{_s(m)} para perto de {f['nome']}"); g['agarrado'] = None
    if 'troca_livre' in n and k == 'papel_prata' and g is not f: f['x'], g['x'] = g['x'], f['x']; L.diz(S, f"    {f['nome']} e {g['nome']} trocam de lugar"); L._pisou(S, f, g['x'], f['nome']); L._pisou(S, g, f['x'], g['nome'])      # (variedade)
    if 'recua' in n and n['recua']: q = _anda_livre(S, g, -L.frente(g), n['recua']); L.diz(S, f"    {g['nome']} sai {q} casa{_s(q)} para trás, sem golpe livre")
    if 'acerto' in n and k == 'vento_na_cara': _prox(S, g, k, dict(acerto=n['acerto']), None, 1, 3)
    if k == 'vento_na_cara' and 'casas' in n: q = _anda_livre(S, g, -L.frente(g), n['casas']); L.diz(S, f"    {g['nome']} some no mato: {q} casa{_s(q)} para trás")
    if 'acerto_do_aliado' in n: _prox(S, g, k, dict(acerto=n['acerto_do_aliado']), None, 1, 2, de=f['nome']); L.diz(S, f"    o próximo golpe de {g['nome']} entra melhor (+{n['acerto_do_aliado']} no acerto)")
    if 'golpes' in n or k == 'fogo_sem_lenha':              # o que vai nos próximos golpes dele
        m = {a: n[a] for a in ('dano', 'quebra', 'conta_encantada', 'conta_benta', 'queima') if a in n}
        _prox(S, g, k, m, None, n.get('golpes', 1), de=f['nome'])
        if 'sangra' in n and n['sangra']: _prox(S, g, k + ':1', dict(sangra=n['sangra']), None, 1, de=f['nome'])
        L.diz(S, f"    {'o próximo golpe' if n.get('golpes', 1) == 1 else 'os próximos ' + str(n['golpes']) + ' golpes'} de {g['nome']} vão com isso")


# ---------- O GOLPE QUE UMA ÚNICA MUDA: a['_uni'], do vai_golpear ao acertou/errou ----------
def _ferro(n):
    """o que a linha põe no golpe, antes do dado. O que passa de 1 no dano (tec) vai ao grupo TÉCNICA (até +40%); o que fica abaixo multiplica o fim (mul); `vezes` é o golpe raro que vale vezes, fora do grupo
    e até o teto da pilha; `costas` é o golpe pelas costas da mira (o acerto e os dados dele)"""
    d = n['dano'] if n.get('dano') is not None else 1; cs = bool(n.get('costas'))
    return dict(ac=(n.get('acerto') or 0) + (n.get('acerto1') or 0) + (T.COSTAS['acerto'] if cs else 0), bicho=n.get('acerto_bicho') or 0, tec=max(0, d - 1), mul=min(1, d), vezes=n.get('vezes') or 1, dados=T.COSTAS['dados'] if cs else 0,
                q=max(n.get('quebra') or 0, 0 if n.get('turnos') or n.get('ate') or n.get('golpes') else -(n.get('protecao_alvo') or 0)), crit=n.get('critico_em'), dado=n.get('dado'), cob=bool(n.get('ignora_cobertura')),
                benta=bool(n.get('conta_benta')), enc=bool(n.get('conta_encantada')), manso=bool(n.get('cai_vivo')), sem_reacao=bool(n.get('sem_reacao')))


def _soma(S, a, e, w, M, k, n, fator=1, paga=None, u=None):
    """junta em M o que a linha põe neste golpe em e"""
    u = u or _ferro(n); M['ac'] += u['ac'] + (u['bicho'] if _bicho(e) else 0) + _mao_dupla(a, k, w, S); M['tec'] += u['tec']; M['mul'] *= u['mul'] * fator; M['vezes'] *= u['vezes']; M['dados'] = max(M['dados'], u['dados']); M['q'] = max(M['q'], u['q'])
    if u['crit']: M['crit'] = min(M['crit'] or 20, u['crit'])
    if u['dado']: M['dado'].append(u['dado'])
    if u['sem_reacao']: e['reac'] = 0
    for x in ('cob', 'benta', 'enc', 'manso'):
        if u[x]: M[x] = 1
    M['fontes'].append([k, n, paga])


def _monta(S, a, e, w, livre, ag):
    """junta tudo o que vai neste golpe: o da ordem, o que estava armado para o próximo, o que as auras põem no ferro dos seus, e as passivas do golpe"""
    M = dict(e=e['nome'], ac=0, tec=0, mul=1, vezes=1, q=0, crit=None, dados=0, dado=[], fontes=[])
    if ag: _soma(S, a, e, w, M, ag[0], ag[1], ag[2], None, ag[3])
    resta = []
    for p in a.get('uni_prox') or ():
        if p['ate'] < a['turnos_n']: continue
        serve = (not livre or p.get('livre')) and (not p.get('alvo') or p['alvo'] == e['nome']) and not w.get('area') and (not p.get('tiro') or w['distancia'])
        if serve and p.get('se') and _pode(S, a, p['k'], p['n'], e): serve = False
        if serve: _soma(S, a, e, w, M, p['k'], p['n'], 1, 'se' if p.get('se') else None)
        if not serve or p.get('se'): resta.append(p)
        elif p['g'] > 1: resta.append(dict(p, g=p['g'] - 1))
    if a.get('uni_prox'): a['uni_prox'] = resta
    for u in _ests(S, a):
        if 'golpe' in u['c'] and not w.get('area'): _soma(S, a, e, w, M, u['k'], u['c']['golpe'])
    if a.get('unicas') and not w.get('area'):
        for q in a['unicas']:
            n = _n(a, q) if _b(q) in NO_GOLPE else None
            if n: unica.feita(q, 'luta')(S, a, _b(q), n, 'golpe', e=e, w=w, M=M, livre=livre)
    return M


NO_GOLPE = ('ps_haste_distancia', 'marca_ser', 'golpe_ruina', 'lua_costas', 'molde', 'cabeca_parede', 'golpe_torneio', 'faro_sangue')      # as que sempre mudam o golpe de quem as tem (quando='golpe')


# ---------- AS PORTAS (quem chama: luta.py, magia.py) ----------
def prepara(S, f):
    """a luta abre (ou alguém entra nela)"""
    f.setdefault('unica_usos', {})


def rodada(S):
    """a rodada abre: 'luta_comeca' na primeira, 'rodada_vira' nas outras"""
    for f in _luta().de_pe(S):
        if f.get('unicas'): ouve(S, 'luta_comeca' if S['r'] == 1 else 'rodada_vira', f)
        if S['r'] == 1 and f.get('uni_seta_espera'): _seta_acha(S, f)


def _seta_acha(S, f):
    """(o Nome na Seta, na Plena) ele fugiu ontem com a seta de nome riscado no ar: hoje ela o acha, antes de tudo"""
    e = L.por_nome(S, f.pop('uni_seta_espera')); n = _n(f, 'nome_na_seta')
    if n and e and e['lado'] != f['lado'] and e['estado'] == 'pe' and L.arma_de(S, f)['distancia']: L.diz(S, f"  a seta de ontem ainda procura {e['nome']}"); _bate(S, f, e, 'nome_na_seta', dict(acerto=n['acerto'], ignora_cobertura=1), 1, _nm('nome_na_seta'), dict(L.arma_de(S, f), alcance=n['casas']))


def fim_rodada(S):
    """a rodada fecha: a aura de quem caiu se apaga (o pendão no chão assusta os seus), o lugar armado que venceu some, o que cura por rodada cura, o que o corpo devia se paga"""
    _luta()
    if S.get('veio_deve'): import veio; veio.cobra(S, True)      # (a equipe, veio) o exposto de quem usou a única FUNDA por último nesta rodada
    for a in list(S.get('uni_auras') or ()):
        d = L.por_nome(S, a['de'])
        if not d or d['estado'] != 'pe' or d['turnos_n'] > a['ate']:
            S['uni_auras'].remove(a)
            if (not d or d['estado'] != 'pe') and a.get('cai'): _aura_cai(S, a)
    for c in list(S.get('uni_chao') or ()):
        for f in L.de_pe(S):
            if f['x'] in c['x'] and (c['todos'] or c['lado'] != f['lado']) and c['n'].get('chao_arde') and c.get('arde'): _corre(S, L.por_nome(S, c['de']), f, c['k'], [c['arde'][0], 1], c['arde'][1], fogo=True)
        if S['r'] >= c['ate']: S['uni_chao'].remove(c); L.diz(S, f"  {_nm(c['k'])} se desfaz")
    for f in S['L']:
        if f['estado'] == 'pe' and f.get('uni'):
            q = _st(S, f, 'cura_por_rodada')
            if q: g = _cura(S, f, f['pvmax'] * q, f, 'cura_por_rodada'); L.diz(S, f"  {f['nome']} se refaz com o musgo (+{g}: {f['pv']}/{f['pvmax']})") if g else None      # (variedade)
        if f['estado'] == 'pe' and any(u['c'].get('sangra_sempre') and u['ate'] >= f['turnos_n'] for u in f.get('uni') or ()): u = next(u for u in f['uni'] if u['c'].get('sangra_sempre')); _corre(S, L.por_nome(S, u['de']), f, u['k'], [u['c']['sangra_se_ataca'], 1], _medio(S, L.por_nome(S, u['de']), f))
        if f.get('uni_volta'): _volta_da_morte(S, f)
        if f.get('uni_vigia_caido'): _vigia_caido(S, f)
    if S.get('uni_escuro') and S['r'] >= S['uni_escuro']: S.pop('uni_escuro'); S['tempo'] = [t for t in S['tempo'] if t != 'escuro']; L.diz(S, '  a luz volta')


def comeco(S, f):
    """o turno de f começa (o de qualquer um, numa luta de únicas). Devolve as ações a mais (ou a menos) deste turno"""
    if S.get('veio_deve'): import veio; veio.cobra(S)      # (a equipe, veio) o exposto de quem usou a única FUNDA no turno que acabou
    S['uni_vez'] = f['nome']; mais = 0
    if f.get('uni'):
        velhos = [u for u in f['uni'] if u['ate'] < f['turnos_n']]; f['uni'] = [u for u in f['uni'] if u['ate'] >= f['turnos_n']]
        for u in velhos:
            if 'dorme' in u['c'] and not _tem(f, u['k']): _acorda(S, f)
            if 'cobra_fim' in u['c']: q = max(1, int(f['pvmax'] * u['c']['cobra_fim'])); f['pv'] -= q; L.diz(S, f"  o corpo de {f['nome']} cobra {_nm(u['k'])}: {q} ({max(0, f['pv'])}/{f['pvmax']})"); L._cai(S, f, 0) if f['pv'] <= 0 else None
        if f['estado'] != 'pe': return 0
        for u in list(f['uni']):
            if u.get('solta') and u['c'].get('preso') and not _testa(S, f, u['solta'][0], u['solta'][1], 'puxa o que o prende'): u['c'].pop('preso'); L.diz(S, f"  {f['nome']} se solta")
    if f.get('uni_montado'): _monta_segura(S, f)
    if _st(S, f, 'sem_reacao'): f['reac'] = 0
    q = _st(S, f, 'folego_tira') + sum(c['n']['folego_tira_por_turno'] for c in S.get('uni_chao') or () if f['x'] in c['x'] and c['n'].get('folego_tira_por_turno') and (c['todos'] or c['lado'] != f['lado']))
    if q and 'sem vida' not in (f.get('tracos') or ()): f['fol'] = max(0, f['fol'] - q); L.diz(S, f"  {f['nome']} perde {q} de fôlego ({f['fol']}/{f['folmax']})")
    f['uni_mana'] = -_st(S, f, 'mana_menos') + sum(c['n']['mana_a_mais'] for c in S.get('uni_chao') or () if f['x'] in c['x'] and c['n'].get('mana_a_mais'))
    mais += _st(S, f, 'acoes_mais') if any('acoes_mais' in u['c'] and u['ate'] >= f['turnos_n'] and u.get('feita') != f['turnos_n'] for u in f.get('uni') or ()) else 0
    m = f.pop('uni_menos', 0)
    if m: mais -= m; L.diz(S, f"  {f['nome']} paga a hora que tomou: {m} ação a menos")
    if f.get('uni_recolhe') and f['sem_arma']: f['sem_arma'] = False; f['uni_recolhe'] = False; L.diz(S, f"  {f['nome']} arranca a haste ao passar")
    return mais


def fim_luta(S):
    """a luta acabou: quem tomou emprestado e não pagou, paga em cansaço; o que ficou por conta (Amanhã eu Pago) se cobra: deita, não mata"""
    _luta()
    for f in S['L']:
        d = f.pop('uni_deve', None)
        if d and f['turnos_n'] < d[0]: f['cansa_mais'] = f.get('cansa_mais', 0) + d[1]
        q = f.pop('uni_fiado', 0)
        if q and f['estado'] == 'pe':
            q = min(int(q), max(0, f['pv'])); f['pv'] -= q; L.diz(S, f"  {f['nome']} paga o que o corpo ficou devendo: {q} ({f['pv']}/{f['pvmax']})")
            if f['pv'] <= 0: f['estado'] = 'caido'; f['morte'] = [3, 0]; L.diz(S, f"  {f['nome']} cai, e respira"); G.avisa('luta.caiu', S, f) if S.get('var') else None      # (variedade)
        if f.get('uni_bolsa') and f['estado'] == 'pe': f['carga'], f['elixires'] = f.pop('uni_bolsa')      # (apanha o que caiu)
        _acorda(S, f)


def passo(S, f, n, recuo):
    """quantas casas anda por ação"""
    n += _st(S, f, 'casas') - _st(S, f, 'anda_menos')
    if recuo: n += _passiva(S, f, 'pe_mato', 'passo', 0)
    mx = min([u['c']['passo_max'] for u in _ests(S, f) if u['c'].get('passo_max')] or [99])
    return max(1, min(n, mx))


def sai_livre(S, f): return bool(_st(S, f, 'sem_golpe_livre'))      # (a Corça) recua sem golpe livre
def homens(S, e): return max(1, _st(S, e, 'homens'))                  # quantos homens ele vale na linha (luta._livre: quem contorna)


def nao_bate(S, f, e):
    """f não pode golpear e agora: a brecha, o laço, o morto que se cala; ou só pode bater em quem o chamou (luta.alvos)"""
    us = _ests(S, f)
    if not us: return False
    if any(u['c'].get('nao_golpeia') and u['de'] == e['nome'] for u in us): return True
    ch = [u['de'] for u in us if u['c'].get('so_bate')]
    return bool(ch) and e['nome'] not in ch and any((x := L.por_nome(S, q)) and x['estado'] == 'pe' and L.dist(f, x) <= max(1, L.arma_de(S, f)['alcance']) for q in ch)


def fixo(S, f, qual, w=None, alvo=None, livre=''):
    """o número fixo ('acerto', 'defesa', 'coragem', 'resistencia', 'firmeza'), dentro do teto do luta._fixo (+8)"""
    if qual == 'acerto':
        M = f.get('_uni'); v = (M['ac'] if M and alvo is not None and M['e'] == alvo['nome'] else 0) + _st(S, f, 'acerto', alvo)
        return v + (lobo(S, f, alvo) if alvo is not None else 0)
    if qual == 'defesa':
        v = _st(S, f, 'defesa', alvo)
        if w and w['distancia'] or w is None: v += _st(S, f, 'defesa_de_longe') if not _st(S, f, 'a_vista') else 0
        if w and w['distancia'] and alvo is not None and not (alvo.get('_uni') or {}).get('cob') and not _st(S, f, 'a_vista'): v += _st(S, f, 'cobertura')
        pc = _st(S, f, 'defesa_por_colado')
        if pc: v += min(max(u['c'].get('defesa_teto', 0) for u in _ests(S, f)), pc * sum(1 for e in L.inimigos(S, f) if _colado(f, e)))
        if _menor(S, f): v += _st(S, f, 'defesa_menor')
        if alvo is not None: v += _passiva(S, f, 'cabeca_parede', 'defesa', 0, e=alvo)
        return v - (_st(S, f, 'defesa_livre') if livre else 0)
    if qual == 'coragem': return _st(S, f, 'coragem') + _passiva(S, f, 'firmeza_mestre', 'coragem', 0) + _passiva(S, f, 'medo_para', 'coragem', 0)
    if qual == 'resistencia':
        v = sum(u['c']['resist'] for u in _ests(S, f) if 'resist' in u['c'] and u['c'].get('resist_fam') in (None, w)); return v + _passiva(S, f, 'firmeza_mestre', 'resist', 0)
    if qual == 'firmeza': return _st(S, f, 'firmeza')
    return 0


def tecnica(S, a, e, w):
    """o dano a mais, no grupo TÉCNICA da pilha (o teto de +40% é o de lá)"""
    M = a.get('_uni'); return (M['tec'] if M and M['e'] == e['nome'] else 0) + _st(S, a, 'dano', e)


def critico(S, a, e, fx):
    """a faixa do crítico que a única abre (a melhor das duas; nunca melhor que a do Golpe do Fim)"""
    M = a.get('_uni') or {}; n = min([x for x in (M.get('crit'), min([u['c']['critico_em'] for u in _ests(S, e) if u['c'].get('critico_em')] or [0])) if x] or [0])
    return TE.melhor_critico(fx, (n, T.CRIT_OUTRO)) if n else fx


def dados(a): return (a.get('_uni') or {}).get('dados') or 0      # o golpe pelas costas: os dados da arma rolam mais vezes
def soma(a, e): M = a.get('_uni') or {}; return sum(L.rola(d) for d in M.get('dado') or ())      # o dado somado (uma vez, sem dobrar no crítico)
def manso(a): return bool((a.get('_uni') or {}).get('manso'))      # quem cai deste golpe cai desacordado, não morto


def protecao(S, a, e, w, prot, pc, vestida):
    """a proteção da peça atingida (nunca abaixo de um terço da que ela dá contra esta arma)"""
    if not vestida: return prot
    M = a.get('_uni') or {}; q = M.get('q', 0); s = _st(S, e, 'prot', a); mais = _st(S, e, 'protecao')
    if s: s -= sum(u['c']['prot'] for u in _ests(S, e) if 'prot' in u['c'] and u.get('peca') not in (None, pc['item']))      # (o Rebite) o que rachou UMA peça só vale no golpe que cai nela
    if s:
        for u in e.get('uni') or ():
            if 'prot' in u['c'] and u.get('g') and u.get('contra') == a['nome']: u['g'] -= 1; u['ate'] = u['ate'] if u['g'] else -1
    if not q and not s and not mais: return prot
    base = pc['rd'] * (1 if w.get('area') else T.MATRIZ[w['golpe']][pc['material']]); return max(prot * (1 - q) * max(0, 1 + s), min(prot, base * TE.PERFURA_PISO)) * (1 + mais)


def dano(S, a, e, w, d, j, hoje=None):
    """o dano pronto, antes de sair do PV: a fração do golpe livre, o golpe raro que vale vezes (até o teto da pilha), e o que quem leva tira dele"""
    M = a.get('_uni') or {}; m = M.get('mul', 1) * max(0, 1 + _st(S, a, 'dano_m')); d = int(d * m) if m != 1 else d
    if M.get('vezes', 1) != 1: d = int(d * M['vezes']); d = min(d, TE.TETO_PILHA * hoje) if hoje else d
    return _leva(S, a, e, w, d) if d > 0 else d


def _leva(S, a, e, w, d):
    """quem leva o golpe: o que ele segura, o que ele empurra para outro, o que fica por conta"""
    r = 0
    for u in _ests(S, e):
        if 'reduz' in u['c'] and (not u.get('tipo') or w.get('golpe') in u['tipo']):
            r = 1 - (1 - r) * (1 - u['c']['reduz'])
            if u.get('g'): u['g'] -= 1; u['ate'] = u['ate'] if u['g'] else -1; L.diz(S, f"    {_nm(u['k'].split(':')[0])}: o golpe em {e['nome']} perde {round(100 * u['c']['reduz'])}%")
    if w['distancia'] or w.get('area'):
        for o in L.de_pe(S, e['lado']):                     # quem está ao lado e põe o escudo no caminho do que vem de longe
            q = _passiva(S, o, 'escudo_alto', 'leva', g=e) if o.get('unicas') else None
            if q: r = 1 - (1 - r) * (1 - q); break
    if e.get('unicas') and e['estado'] == 'pe':
        for k in REDUZ:
            n = _n(e, k)
            if n and REDUZ[k](S, e, a, w, d) and not _pode(S, e, k, n): r = 1 - (1 - r) * (1 - _passiva(S, e, k, 'leva', 0, d=d)); break
    d2 = int(d * (1 - r)) if r else d
    for u in list(_ests(S, e)):                             # o que o parceiro leva no lugar dele (a Ferida Repartida)
        if 'divide' in u['c']:
            g = L.por_nome(S, u['de'])
            if g and g['estado'] == 'pe' and g is not e: q = int(d2 * u['c']['divide']); d2 -= q; _paga_pv(S, g, int(q * (1 - u['c'].get('menor', 0))), f"{_nm(u['k'])}: {g['nome']} leva a parte de {e['nome']}")
    if (d2 >= e['pv'] or d2 >= 0.15 * e['pvmax']) and e['estado'] == 'pe': d2 = _minha_conta(S, a, e, d2)
    return d2


def _paga_pv(S, g, q, txt):
    if q <= 0: return
    g['pv'] -= q; S['dano_r'] += q / g['pvmax']; L.diz(S, f"    {txt}: {q} ({max(0, g['pv'])}/{g['pvmax']})")
    if g.get('funda') is None: g['funda'] = 0
    if g['pv'] <= 0: L._cai(S, g, 0)


REDUZ = {                   # a reação que tira do golpe levado: vale quando a condição vale (o que muda o golpe tem de ser dito antes de o PV sair)
    'baque_de_volta': lambda S, e, a, w, d: not w['distancia'] and not w.get('area') and _colado(a, e) and d >= e['pvmax'] * 0.06 and not L.arma_de(S, e)['distancia'] and not e['chao'],
    'amanha_eu_pago': lambda S, e, a, w, d: d >= e['pv'] or (_armada(e, 'amanha_eu_pago') or not e.get('controla')) and d >= e['pvmax'] * 0.25,      # (o jogador: sempre no golpe que o derrubaria; no golpe fundo, se mandou)
    'forro_de_carne': lambda S, e, a, w, d: d >= e['pvmax'] * 0.08 and bool(e['partes'].get('tronco')) and L.inteiro(S, e['partes']['tronco']['item']),
    'casaco_vazio': lambda S, e, a, w, d: not w['distancia'] and _armada(e, 'casaco_vazio') and _roupa_no_tronco(S, e),      # (sem nada no tronco, não há o que largar: a roupa que se perdeu depois de armar também não vale)
}


def vai_golpear(S, a, e, w, livre):
    """antes do dado do golpe: o que os armados do outro lado fazem ('inimigo_golpeia'), em quem ele vai, e o que as únicas de quem bate põem nele.
    → {acerto, defesa (somam neste golpe, fora do teto dos fixos), alvo (outro leva), nega (o golpe não sai)}"""
    ag = a['_uni_tec'] = a.pop('uni_agora', None); a.pop('_uni', None); r = {}; area = w.get('area'); est = (a['estado'], e['estado']); mudou = lambda: (a['estado'], e['estado']) != est or S['fim']      # (o golpe pelas costas é em quem já fugiu)
    if not area:
        us = _ests(S, a)
        if any(u['c'].get('nao_golpeia') and u['de'] == e['nome'] for u in us): L.diz(S, f"  {a['nome']} não levanta a mão contra {e['nome']}"); return dict(nega=True)
        v = next((u for u in us if u['c'].get('vira_alvo')), None)
        if v:                                               # (a Porta Esquecida) o golpe vai em quem estiver mais perto, amigo ou inimigo; sem ninguém, perde-se
            _tira(a, v['k']); al = [x for x in L.de_pe(S) if x is not a and x is not e and L.dist(a, x) <= max(1, w['alcance'])]
            if not al: L.diz(S, f"  {a['nome']} não lembra com quem brigava: o golpe se perde"); return dict(nega=True)
            e = r['alvo'] = min(al, key=lambda x: (L.dist(a, x), x['nome'])); est = (a['estado'], e['estado']); L.diz(S, f"  {a['nome']} não lembra com quem brigava: o golpe vai em {e['nome']}")
        ch = next((u for u in us if u['c'].get('desafio') and u['de'] != e['nome']), None)
        if ch: r['acerto'] = r.get('acerto', 0) + ch['c']['desafio']; L.diz(S, f"    {a['nome']} dá as costas a quem o desafiou ({ch['c']['desafio']} no acerto)".replace('-', '−')); _castiga(S, a, ch)
        if S.get('uni_fundo', 0) < 2:                       # os que esperam: quem apanha e os que o cobrem
            S['uni_fundo'] = S.get('uni_fundo', 0) + 1
            for o in [e] + [x for x in L.de_pe(S, e['lado']) if x is not e]:
                if not o.get('unicas') and not o.get('uni'): continue
                x = _ampara(S, o, a, e, w, livre)
                if mudou(): r['nega'] = True; break
                if x and x.get('alvo'): e = r['alvo'] = x['alvo']; est = (a['estado'], e['estado'])
                if o.get('unicas') and o['estado'] == 'pe' and a['estado'] == 'pe' and not S['fim']: y = ouve(S, 'inimigo_golpeia', o, de=a, w=w, livre=livre, alvo=e); r = _dicts(r, y)
                if x: r = _dicts(r, {a_: b_ for a_, b_ in x.items() if a_ != 'alvo'})
                if r.get('nega') or mudou(): r['nega'] = True; break
            S['uni_fundo'] -= 1
            if r.get('nega'): return dict(nega=True)
    if a.get('unicas') and not a.get('classe_bateu'): r = _dicts(r, ouve(S, 'primeiro_golpe', a, alvo=e, w=w, livre=livre))
    M = a['_uni'] = _monta(S, a, e, w, livre, ag); ac = r.get('acerto', 0); df = r.get('defesa', 0)
    ac += _st(S, e, 'acerto_em')                            # (o aliado aponta, a luz marca)
    tiro = w['distancia']
    if 'escuro' in S['tempo'] and _st(S, a, 'escuro_pena'): ac -= T.TEMPO['escuro']['tiro' if tiro else 'acerto'] * min(1, _st(S, a, 'escuro_pena'))
    if a['feridas'] and _st(S, a, 'pena_da_ferida'): ac -= sum(T.FERIDAS['braços'][1 if gr else 0] for p, gr in a['feridas'] if p == 'braços') * min(1, _st(S, a, 'pena_da_ferida'))
    ac += _tiro_da_luz(S, a)
    if M.get('cob'):
        if tiro and S['lugar'].get('cobertura') == e['lado']: ac -= T.COBERTURA
        if L.entre(S, a, e) and S['lugar'].get('alto') != a['lado']: ac -= T.ENTRE
    elif L.entre(S, a, e) and S['lugar'].get('alto') != a['lado'] and not area and any(_passiva(S, o, 'porta_minha', 'caminho', False) for o in L.de_pe(S, a['lado'])): ac -= T.ENTRE      # (a Porta Minha) no corredor, os seus não se atrapalham
    if livre == 'no recuo': ac += _passiva(S, e, 'pe_mato', 'golpe_livre', 0)
    q = min(T.FLANCO_MAX, sum(1 for n, _ in e['golpeado'] if n != a['nome']))
    if q and (_st(S, e, 'sem_flanco') or _pedra_conta(S, e)): df += T.FLANCO * q
    r.update(acerto=ac, defesa=df); return r


def dado(S, a, e, w, j, df, bon):
    """o dado caiu, antes de se ler: quem o rola de novo devolve o novo (um dado só se rola de novo uma vez)"""
    return L.jogada(bon, critico(S, a, e, L.faixa_critico(w))) if not w.get('area') and _passiva(S, a, 'nao_treme', 'dado', False, j=j, df=df) else j


def _atacou(S, a, e, w, livre):
    """golpeou, acertando ou não: o corte que sangra a cada golpe (a Penitência), o convite aceito, a vez de quem jurou"""
    for u in _ests(S, a):
        if u['c'].get('sangra_se_ataca') and u['de'] != a['nome'] and not u['c'].get('sangra_sempre'):
            d = L.por_nome(S, u['de']); _corre(S, d, a, u['k'], [u['c']['sangra_se_ataca'], 1], _medio(S, d, a)) if d and d['lado'] != a['lado'] else None
        if u['c'].get('dois') and u['ate'] >= a['turnos_n'] and u.get('pagou') != S['r'] and a['estado'] == 'pe':
            o = L.por_nome(S, u['de'])
            if o and o['estado'] == 'pe' and L.dist(a, o) <= u['c']['dois_casas']: u['pagou'] = S['r']; _paga_pv(S, a, max(1, int(-u['c']['dois'] * a['pvmax'])), f"{_nm(u['k'])}: {a['nome']} bate de dentro dos dois passos e paga")
    u = _tem(e, 'convite')
    if u and not w['distancia'] and not w.get('area') and a['estado'] == 'pe':
        _tira(e, 'convite'); n = _n(e, 'convite')          # (o primeiro golpe de perto FECHA a guarda, acerte ou erre: é o preço escrito. Medido com a guarda aberta até o prazo, o Convite piorava a luta de quem o faz: −2,9 na entrada)
        if n and e['estado'] == 'pe' and not e['chao'] and L.dist(a, e) <= max(1, L.arma_de(S, e)['alcance']) and not L.arma_de(S, e)['distancia']: L.diz(S, f"    {_nm('convite')}: {a['nome']} aceitou"); _bate(S, e, a, 'convite', dict(acerto=n['acerto']), n['golpe_livre'], _nm('convite'))


def errou(S, a, e, w, j, df, livre):
    """'errei' e 'erraram_em_mim'"""
    M = a.pop('_uni', None)
    if not w.get('area'): _atacou(S, a, e, w, livre)
    if a.get('uni_mao'): _solta_mao(S, a, None)
    v = _st(S, e, 'erra_vizinho')
    if v and df - j['total'] >= 5 and not w['distancia'] and not w.get('area') and not livre and a['estado'] == 'pe':
        o = next((x for x in L.de_pe(S, a['lado']) if x is not a and _colado(x, e)), None)
        if o: L.diz(S, f"    o golpe de {a['nome']} passa e pega o vizinho"); _bate(S, a, o, 'venham_todos', dict(), v, 'o vizinho')
    if S.get('uni_fundo', 0) >= 3: return
    S['uni_fundo'] = S.get('uni_fundo', 0) + 1
    if a.get('unicas') and a['estado'] == 'pe' and not w.get('area'): ouve(S, 'errei', a, alvo=e, w=w, j=j, df=df, livre=livre)
    if e.get('unicas') and e['estado'] == 'pe' and not w.get('area'): ouve(S, 'erraram_em_mim', e, de=a, w=w, j=j, df=df, livre=livre)
    S['uni_fundo'] -= 1


def acertou(S, a, e, w, j, d, parte, livre):
    """'acertei' e 'levei_golpe' (d: o dano; 0 é o golpe que a armadura comeu); 'derrubei' é da porta `caiu`. Aqui a única que foi no golpe pega"""
    M = a.pop('_uni', None)
    for k, n, paga in (M or {}).get('fontes', ()):
        if paga: _paga_se(S, a, e, k, n)
        _no_alvo(S, a, e, k, n, d, w, parte, j)
        if ':' not in k: _remate(S, a, e, k, d, w, parte, j)
    if a.get('uni_na_mao') and e['estado'] == 'pe' and a['lado'] != e['lado']:
        for z, m in a.pop('uni_na_mao'): _sabor(S, a, e, z, m, d, w, parte) if z.startswith('sabor_') else _remata(S, a, e, z, m, d, w, parte, j)
    if a.get('uni_mao'): _solta_mao(S, a, e)
    e.setdefault('uni_levou', []).append(a['nome']); a['uni_deu'] = a.get('uni_deu', 0) + (1 if a['lado'] != e['lado'] else 0)
    if d > 0: e.setdefault('uni_ferido', {})[a['nome']] = e.get('uni_ferido', {}).get(a['nome'], 0) + 1; e['uni'] = [u for u in e['uni'] if not (u['c'].get('nao_golpeia') and u['de'] == a['nome'])] if e.get('uni') else e.get('uni') or []      # (quem o fere acorda o que ele calou)
    q = sum(u['c'].get('folego_por_golpe', 0) for u in _ests(S, a))
    if q and not livre and a['estado'] == 'pe': a['fol'] = min(a['folmax'], a['fol'] + q)
    if not w['distancia'] and not w.get('area') and a['estado'] == 'pe' and L.dist(a, e) <= 1:
        for u in _ests(S, e):
            if u['c'].get('quem_bate'): _no_alvo(S, L.por_nome(S, u['de']) or e, a, u['k'], dict(u['c']['quem_bate'], **({'turnos': 1} if 'prende' in u['c']['quem_bate'] else {})))
    if d > 0: _paga_conta(S, a, e, d)
    if not w.get('area'): _atacou(S, a, e, w, livre)
    if S.get('uni_fundo', 0) >= 3: return
    S['uni_fundo'] = S.get('uni_fundo', 0) + 1
    if a.get('unicas') and a['estado'] == 'pe': ouve(S, 'acertei', a, alvo=e, w=w, j=j, dano=d, parte=parte, livre=livre)
    if e.get('unicas') and e['estado'] == 'pe': ouve(S, 'levei_golpe', e, de=a, w=w, j=j, dano=d, parte=parte, livre=livre)
    v = e.pop('_uni_volta', None); s = e.pop('_uni_sai', None)
    if v and e['estado'] == 'pe' and a['estado'] == 'pe': _no_alvo(S, e, a, v[0], dict(derruba=v[1]['derruba'])); _remate(S, e, a, v[0], 0, None, None, None)
    if s and e['estado'] == 'pe': q = _anda_livre(S, e, -L.frente(e), s[0]); L.diz(S, f"    {e['nome']} já não estava ali ({q} casa{_s(q)} para trás)"); _prox(S, e, 'casaco_vazio', dict(acerto=s[1]), None, 1, 2) if s[1] else None
    S['uni_fundo'] -= 1


def lobo(S, f, alvo): return _st(S, f, 'lobo') if f.get('uni') and (any(o is not f and _colado(o, alvo) for o in L.de_pe(S, f['lado'])) or presa_facil(alvo, _st(S, f, 'lobo_fraco'))) else 0      # (a Pele Emprestada, o lobo) acerta quem um dos seus já cercou: o golpe (_agora) e o feitiço (magia.defesa)
def presa_facil(e, pv): return bool(pv) and (e['pv'] <= e['pvmax'] * pv or bool(e['chao']) or bool(e['sangra']) or bool(e['filetes']))      # (a equipe, catálogo) o lobo também vai em quem sangra, caiu ou já perdeu metade do PV: ele joga sozinho, e a pele só valia com um aliado do lado
def riposta_livre(S, e, a): return bool(_st(S, e, 'riposta_livre', a))      # (o Golpe do Torneio) a Riposta contra o homem que ele já sabe de cor não gasta a reação (habilidade.errou)


def feitico(S, f, e, d, k):
    """o dano do feitiço pronto, antes de sair do PV (magia.fere): a haste que o chama, a mão que o segura, o escudo no caminho, a pele do urso"""
    if d <= 0 or e['estado'] != 'pe' or f is e: return d
    r = min(0.75, 1 - (1 - _st(S, e, 'reduz')) * (1 - _st(S, e, 'reduz_feitico')))
    if d >= e['pvmax'] * 0.05:
        for o in L.de_pe(S, e['lado']):
            q = next((q for q in (_passiva(S, o, kk, m, e=e, g=e, d=d, fk=k) for kk, m in (('raio_na_vara', 'feitico'), ('mao_feitico', 'feitico'), ('escudo_alto', 'leva'))) if q), None) if o.get('unicas') else None
            if q: r = 1 - (1 - r) * (1 - q); break
    return max(0, int(d * (1 - r))) if r else d


def feriu_feitico(S, a, e, d): _paga_conta(S, a, e, d) if d > 0 and a is not e else None      # (magia.fere) o que tira PV por feitiço também conta: o Nome no Caderno, a aposta, o Traço entre Dois


def feitico_alvo(S, f, e):
    """em quem o feitiço de um alvo só cai (o Por Cima de Mim, na Plena)"""
    if e['lado'] == f['lado']: return e
    return next((o for o in L.de_pe(S, e['lado']) if o is not e and _colado(o, e) and any(u['c'].get('chama') == 2 for u in o.get('uni') or () if u['ate'] >= o['turnos_n'])), e)


def mana_menos(f, k):
    """a Mana a menos (positivo) ou a mais do feitiço k: as passivas da mão, a haste fincada, a letra no chão (magia.custo; nunca abaixo de 1)"""
    v = -(f.get('uni_mana') or 0) + (f.get('uni_refrao') or 0)
    return v + _passiva(None, f, 'ps_trad_mana', 'mana', 0, fk=k) + _passiva(None, f, 'mao_casa', 'mana', 0, fk=k)


def vai_cair(S, e, d): return bool(e.get('unicas') and ouve(S, 'eu_cai', e, dano=d))      # 'eu_cai', antes de cair → True: não cai


def caiu(S, e):
    """alguém caiu: 'aliado_caiu' (os dele) e 'derrubei' (quem o derrubou) → True: a única de um dos seus o pôs de pé na hora"""
    antes = e['estado']; _todos(S, e['lado'], 'aliado_caiu', quem=e)
    if antes != 'pe' and e['estado'] == 'pe': return True
    c = e.get('uni_caderno'); n = _n(e, 'nome_no_caderno') if c else None; o = L.por_nome(S, c[0]) if n else None
    if n and n['divida'] and o and o['estado'] == 'pe' and o['turnos_n'] <= c[3]: e['uni_caderno'] = None; e['divida'] = e.get('divida', 0) + e.get('uni_caderno_deve', n['divida']); L.diz(S, f"    o nome de {o['nome']} fica aberto no caderno: a dívida de {e['nome']} dobra")
    a = _luta().por_nome(S, e.get('agressor') or '')
    if a and a.get('unicas') and a['lado'] != e['lado'] and a['estado'] == 'pe': ouve(S, 'derrubei', a, quem=e)
    for o in L.de_pe(S):                                    # a marca que pula, a gota que se guarda, a palavra dada
        for u in e.get('uni') or ():
            if u['k'] == 'faro_sangue' and u['de'] == o['nome']: _passiva(S, o, 'faro_sangue', 'pula', e=e)
        if o.get('unicas') and _sangrando(e): _passiva(S, o, 'gotas', 'caiu', e=e)
    return False


def fraquejou(S, f, motivo, t, cd): return bool(_todos(S, f['lado'], 'falhou_a_coragem', quem=f, motivo=motivo, t=t, cd=cd))      # 'falhou_a_coragem' dele ou de um dos seus → True: o susto não pega


def chega(S, f, de):
    """f deu um passo para a frente (de: a casa de onde veio): o lugar armado, quem o esperava ('inimigo_chega') → True: para ali"""
    if pisa(S, f) or f['estado'] != 'pe': return True
    for e in L.inimigos(S, f):
        v = _st(S, e, 'chega_pena')
        if v and _colado(e, f) and abs(de - e['x']) > 1: _poe(S, f, 'linha_no_chao', e, 1, dict(acerto=v)); L.diz(S, f"    {f['nome']} chega torto na linha de {e['nome']} ({v} no acerto)".replace('-', '−'))
    f['uni_andou'] = [S['r'], (f['uni_andou'][1] if (f.get('uni_andou') or [0])[0] == S['r'] else 0) + 1]
    if _divida(S, f, de): return True
    if S.get('uni_fundo', 0) >= 2: return False
    S['uni_fundo'] = S.get('uni_fundo', 0) + 1
    try: return bool(_todos(S, L.outro(f['lado']), 'inimigo_chega', quem=f, de=de))
    finally: S['uni_fundo'] -= 1


def pisou(S, f, de):
    """f deu um passo para trás (de: a casa de onde veio) → True: para ali"""
    return pisa(S, f) or f['estado'] != 'pe' or _divida(S, f, de)


def recua(S, f, como):
    """f vai recuar ('recuo') ou fugiu ('foge'): 'inimigo_recua' → True: não sai do lugar"""
    if como == 'recuo' and _st(S, f, 'sem_recuo'): L.diz(S, f"  {f['nome']} fincou o pé: não recua agora"); return True
    _quebra_palavra(S, f)
    if S.get('uni_fundo', 0) >= 2: return False
    S['uni_fundo'] = S.get('uni_fundo', 0) + 1
    try: return bool(_todos(S, _luta().outro(f['lado']), 'inimigo_recua', quem=f, como=como))
    finally: S['uni_fundo'] -= 1


def vai_lancar(S, f, ac):
    """f vai lançar: 'inimigo_lanca' → True: o feitiço não sai (a ação vai junto)"""
    if calado(S, f): L.diz(S, f"  {f['nome']} abre a boca e a voz não sai: o feitiço se perde"); return True
    return bool(_todos(S, _luta().outro(f['lado']), 'inimigo_lanca', quem=f, ac=ac))


def recarga(S, f, w):
    """a besta que se carrega sem gastar ação (a Recarga de Muralha): devolve as recargas que faltam"""
    if not w['distancia']: return 0
    return _passiva(S, f, 'recarga_muralha', 'recarga', w['recarga']) if w['recarga'] and f.get('unicas') else w['recarga']


def fresta(S, a, w, fr):
    """o acerto da mira na fresta (a Recarga de Muralha: a besta mira melhor)"""
    q = _passiva(S, a, 'recarga_muralha', 'fresta') if w['distancia'] and w['recarga'] else None; return max(fr or T.MIRA_ACERTO, q) if q else fr


def _dicts(*rs):
    """junta o que duas respostas disseram ({acerto, defesa, alvo, nega...}): os números somam"""
    out = {}
    for r in rs:
        for k, v in (r or {}).items() if isinstance(r, dict) else (): out[k] = out.get(k, 0) + v if isinstance(v, (int, float)) and not isinstance(v, bool) else v
    return out


def encanto(S, f, e):
    """f soltou o encanto da peça e: o traço que ficou nela a carrega de novo (a Runa que Volta), e a segunda soltura vale menos (magia.lanca)"""
    e['forca'] = e.pop('forca_depois', 1); _passiva(S, f, 'runa_volta', 'encanto', None, e=e)


def grau_mais(S, f, k, fonte=None):
    """quantos graus acima sai o feitiço k: a peça que se acende (Acende Tudo), o sangue aceso (Modo Rubro, até o grau do teto dela) (magia.resolve)"""
    q = f.pop('uni_grau', 0) or 0; u = rubro(f) if fonte is None else None
    if 'uni_da_gota' in f:       # (a Conjuração da gota vale para o rito que ela pagou, e sai no seguinte)
        f['uni_da_gota'] -= 1
        if f['uni_da_gota'] < 0: f.pop('uni_da_gota'); f.pop('uni_conj', None)
    return q + (u[1] if u and T.FEITICOS[k]['grau'] < u[2] else 0)


def no_osso(S, f, falta):
    """a Mana que falta sai do PV, com o sangue aceso: menos PV do que no osso, e sem forçar o lance. A fração do PV por ponto, ou None"""
    u = rubro(f); return u[0] if u else None


def lancou(S, f, k): f['uni_feitico'] = [k, f['turnos_n']]      # o último feitiço que ele lançou (o Refrão)


# ---------- O LUGAR ARMADO ----------
def _arma_chao(S, f, k, n, xs, **mais):
    S['uni_chao'] = [c for c in S.get('uni_chao') or [] if c['k'] != k or c['de'] != f['nome']] + [dict(k=k, de=f['nome'], lado=f['lado'], x=xs, n=n, ate=S['r'] + (n.get('turnos') or 1), todos=bool(n.get('pega_os_seus') or k in ('estacas_na_lama', 'ferro_enterrado', 'runa_que_pega', 'dizimo_do_mato')), ja={}, **mais)]
    L.diz(S, f"    fica armado na casa {', '.join(map(str, xs))} por {n.get('turnos') or 1} rodada{_s(n.get('turnos') or 1)}")


def pisa(S, f):
    """f entrou numa casa: o que está armado nela pega (uma vez por rodada em cada um; quem voa passa por cima). True: o passo acaba ali"""
    if not S.get('uni_chao') or L._no_ar(S, f): return False
    para = False
    for c in list(S['uni_chao']):
        n = c['n']; k = c['k']
        if f['estado'] != 'pe' or f['x'] not in c['x'] or not (c['todos'] or c['lado'] != f['lado']) or c['ja'].get(f['nome']) == S['r']: continue
        if 'acerto_malditos' in n and not _maldito(S, f): continue
        if not any(x in n for x in ('para', 'dano_quem_passa', 'derruba', 'sangra', 'prende', 'anda_menos', 'acerto_malditos', 'feitico')): continue
        c['ja'][f['nome']] = S['r']; d = L.por_nome(S, c['de']); L.diz(S, f"  {f['nome']} entra no que está armado na casa {f['x']}: {_nm(k)}" + (f" (quem lança dali gasta {n['mana_a_mais']} de Mana a mais)" if n.get('mana_a_mais') else ''))
        if 'feitico' in n:                                  # (a Pedra de Tropeço) o feitiço guardado no chão sai, mesmo que quem o pôs já tenha caído
            import magia
            S['uni_chao'].remove(c); magia.resolve(S, d, n['feitico'], f['nome'], f['x'] if TM.FEITICOS[n['feitico']]['tipo'] == 'area' else None); para = f['estado'] != 'pe'; continue
        if 'cd' in n and 'teste' in n and not _testa(S, f, n['teste'], n['cd'], _nm(k), k): continue
        if 'dano_quem_passa' in n: _fere(S, d, f, _medio(S, d, f) * n['dano_quem_passa'], _nm(k))
        if f['estado'] != 'pe': return True
        if 'sangra' in n and n['sangra']: _corre(S, d, f, k, n['sangra'], _medio(S, d, f))
        if 'derruba' in n: L._carga(S, f, L.arma_de(S, d), 'pernas', n['derruba'], dict(cat=0), True, False)
        if 'acerto_malditos' in n: _poe(S, f, k, d, n.get('turnos') or 1, dict(acerto=n['acerto_malditos'])); para = True
        if 'prende' in n and n['prende']: _poe(S, f, k + ':p', d, n['prende'] + (0 if f['lado'] != d['lado'] else 1), dict(preso=1)); L.diz(S, f"    {f['nome']} fica PRESO"); para = True
        if 'anda_menos' in n: _poe(S, f, k + ':a', d, 1, dict(anda_menos=n['anda_menos'])); para = True
        if n.get('para'): para = True
        if k == 'cova_de_lobo': S['uni_chao'].remove(c)
    return para or f['chao']


# ---------- OS PREÇOS ----------
def _carga_de(f): return f['leva'].get('carga') if isinstance(f.get('leva'), dict) else None      # None: a gente do banco (e a do mundo sem inventário), que leva o que a mão dela usa


def _bem(f, nome, q):
    """o bem da carga que paga `nome` (a poção sai da carga da magia, de verdade). (tem?, o bem)"""
    if nome in ('poção', 'dose'):
        if f.get('carga'): return True, None                # (o frasco que ele já traz para beber)
        if nome == 'poção': return False, None
    c = _carga_de(f)
    if c is None: return True, None
    if nome == 'flecha': return True, None                   # (a flecha não se conta no mundo: vai com o arco)
    b = unica.acha_materia(dict(carga={x: v - (f.get('uni_gasto') or {}).get(x, 0) for x, v in c.items()}), nome, q); return b is not None, b


_CONTA = {'dose': ('dose', 'doses'), 'poção': ('poção', 'poções'), 'remédio': ('remédio', 'remédios'), 'flecha': ('flecha', 'flechas')}      # o que se conta por unidade (o resto é "1 de erva")
def _quanto(b, q): return f'{q} {_CONTA[b][q != 1]}' if b in _CONTA else f'{q} de {b}'


def _falta(S, f, n):
    """o que falta para pagar o que não é fôlego, Mana nem PV: a matéria da carga, a prata da bolsa. None: tem"""
    for b, q in (n.get('materia_custa') or {}).items():
        if not _bem(f, b, q)[0]: return f"falta {_quanto(b, q)} na carga" + (' (um frasco de poção qualquer)' if b == 'dose' else '')
    if (n.get('prata') or 0) < 0 and isinstance(f.get('leva'), dict) and f['leva'].get('prata', 0) - f.get('uni_prata', 0) < -n['prata']: return f"pede {-n['prata']} de prata na mão"
    return None


def _fundo(S, f, k):      # (a equipe, veio) a FUNDA que se paga sem passar pelo _gasta também deixa exposto
    if (f['unicas'].get(_ch(f, k)) or {}).get('v') == 'fundo': import veio; veio.deve(S, f, k)


def _gasta(S, f, k, n, sem=()):
    """paga tudo: o uso, o fôlego, a Mana, a reação, o PV (unica.luta_gasta), a matéria, a prata, o fio da própria arma"""
    unica.luta_gasta(S, f, _ch(f, k) or k, n, sem=sem)
    for b, q in (n.get('materia_custa') or {}).items():
        ok, bem = _bem(f, b, q)
        if bem: g = f.setdefault('uni_gasto', {}); g[bem] = g.get(bem, 0) + q
        elif b in ('dose', 'poção') and f.get('carga') and k not in ('frasco_atirado', 'gole_de_prova', 'meia_dose'): _um_frasco(S, f)
    if (n.get('prata') or 0) < 0: f['uni_prata'] = f.get('uni_prata', 0) - n['prata']
    if 'gasta_dur_propria' in n: w = L.arma_de(S, f); L._gasta(S, f, w, max(1, int(S['itens'][w['item']]['dur'][0] * n['gasta_dur_propria'])))
    if 'fome' in n: f['uni_fome'] = f.get('uni_fome', 0) + n['fome']


def _um_frasco(S, f):
    """a dose sai de um frasco qualquer: o mais barato que ele leva"""
    b = min((b for b, q in f['carga'].items() if q > 0), key=lambda b: (b.partition(':')[2], b)); f['carga'][b] -= 1; g = f.setdefault('gastou', {}); g[b] = g.get(b, 0) + 1
    if f['carga'][b] <= 0: f['carga'].pop(b)


def _paga_se(S, a, e, k, n):
    """a que só se paga se o golpe acerta: paga agora, e sai da fila"""
    _gasta(S, a, k, n); a['uni_prox'] = [p for p in a.get('uni_prox') or [] if p['k'] != k]; L.diz(S, f"    {_nm(k)}: {a['nome']} viu o golpe entrar, e paga")


# ---------- QUEM PODE, EM QUEM, DE ONDE (antes de qualquer dado) ----------
def _b(k): return k.partition('+')[0]
def _ch(f, k):
    """a chave de k como ela está na ficha (a do trio é `par+caminho`)"""
    us = f.get('unicas') or {}; return k if k in us else next((x for x in us if _b(x) == k), None)


def _pode(S, f, k, n=None, alvo=None): q = _ch(f, k); return unica.luta_pode(S, f, q, n, alvo) if q else f"{f['nome']} não tem essa habilidade"
def _nivel(f, k): return (f['unicas'].get(_ch(f, k) or '') or {}).get('g', 0)


def _opc(n, como):
    """os números com os da escolha da ordem (`chama escudo`, `osso braço`)"""
    op = n.get('opcoes')
    if not op: return n
    x = op.get(como) or (op.get('QUEM') if como and 'QUEM' in op else None); return _com(n, **x) if x else n


def _alc(S, f, k, n):
    a = FEITIO[k][1]
    if a == 'arma': return max(1, L.arma_de(S, f)['alcance'])
    if a in ('casas', 'anda', 'linha'): return n.get(a) or 1
    return int(a)


MAO = {'lamina': ('fio', 'uma lâmina na mão'), 'haste': ('haste', 'uma haste na mão'), 'peso': ('peso', 'arma de peso na mão'), 'tiro': ('tiro', 'arco ou besta na mão')}
def _mao_nao(S, f, pede, w):
    """o que a única pede da mão de quem a faz; None: tem"""
    for q in pede:
        if q in MAO and (f['sem_arma'] or _cam(S, w) != MAO[q][0]): return f'pede {MAO[q][1]}'
        if q == 'arco' and (f['sem_arma'] or _fam(S, w) != 'arco'): return 'pede o arco na mão'
        if q == 'perto' and w['distancia']: return 'pede arma de perto na mão'
        if q == 'ferro' and (f['sem_arma'] or w.get('corpo') or w is f.get('punho')): return 'pede a arma na mão'
        if q == 'mao_vazia' and not (f['sem_arma'] or w is f.get('punho') or w.get('maos', 1) < 2 and not f.get('escudo')): return 'pede uma mão livre (sem escudo, e a arma de uma mão só)'
        if q == 'ermo' and S.get('ermo') is None: return 'só vale no ermo'
        if q == 'ha_gente' and not any(_gente(e) for e in L.inimigos(S, f)): return 'só vale contra gente'
        if q == 'guardada' and not f.get('uni_guardada'): return 'não há palavra guardada (guarda-se fora da luta)'
        if q == 'montaria' and f.get('uni_montado'): return 'já está montado'
    return None


def _cercado_por(S, f, e): return any(o is not f and _colado(o, e) for o in L.de_pe(S, f['lado']))
def _travado(S, g): return bool(g['chao'] or g['atordoado'] or g.get('perde_turno') or g.get('agarrado') or preso(S, g) or (g.get('est') or {}).get('preso'))


def _alvo_nao(S, f, e, k, pede, n):
    """o que ela pede do alvo; None: serve"""
    nm = e['nome']
    for q in pede:
        if q == 'bicho' and not _bicho(e): return f'só em bicho ({nm} não é)'
        if q == 'gente' and not _gente(e): return f'só em gente ({nm} não é)'
        if q == 'sangra' and not _sangrando(e): return f'{nm} não está sangrando'
        if q == 'armado' and (e.get('bicho') or e['sem_arma'] or e['arma']['cat'] is None): return f'{nm} não tem arma na mão'
        if q == 'armadura' and not e['partes']: return f'{nm} não veste armadura'
        if q == 'aliado_colado' and not _cercado_por(S, f, e): return f'pede um dos seus colado em {nm}'
        if q == 'ferido' and not (e.get('uni_ferido') or {}).get(f['nome']): return f"{f['nome']} ainda não feriu {nm}"
        if q == 'feriu_me' and not (f.get('uni_ferido') or {}).get(nm): return f"{nm} ainda não feriu {f['nome']}"
        if q == 'devedor' and not e.get('uni_deu'): return f'{nm} ainda não acertou ninguém deste lado'
        if q == 'montaria' and not (_bicho(e) and (e.get('ocupa', 1) > 1 or e['pvmax'] > f['pvmax'])): return f'só em bicho maior que ele ({nm} não é)'
        if q == 'lanca' and not e.get('mana'): return f'{nm} não tem Mana'
        if q == 'aliado' and e['lado'] != f['lado']: return f'{nm} não é dos seus'
        if q == 'lamina_nele' and (e['sem_arma'] or _cam(S, L.arma_de(S, e)) != 'fio'): return f'{nm} não tem lâmina na mão'
        if q == 'ferido_ou_sangra' and not (_sangrando(e) or e['pv'] < e['pvmax'] or e.get('veneno')): return f'{nm} não tem o que curar'
        if q == 'travado' and not (_travado(S, e) or e['abalado'] and n.get('medo_desce')): return f'{nm} não está caído, atordoado nem preso'
    return None


def _nao(S, f, k, n, als, casa, como=None):
    """por que a única não pode agora, antes de qualquer dado (None: pode; LONGE: o alvo está fora do alcance, e há como ir até ele)"""
    quem, alc, jeito, pede = FEITIO[k]; w = f['arma'] if k == 'onde_a_seta_cai' and not f['sem_arma'] else L.arma_de(S, f); nm = _nm(k)      # (a seta que ele solta no vazio sai mesmo com o inimigo colado: é para isso que ela serve)
    m = _pode(S, f, k, n, als[0] if als else None) or _falta(S, f, n); mae = U.hab(k)['nome']
    if m: m = nm + m[len(mae):] if m.startswith(mae) else m; return m if m.startswith((nm, f['nome'])) else f'{nm}: {m}'      # (o motivo do núcleo vem com o nome da única; a linha fala do uso que ela tem na luta)
    m = _mao_nao(S, f, pede, w)
    if m: return f"{nm}{'' if m.startswith(('pede', 'só vale')) else ':'} {m}"
    if f['chao'] and (jeito in ('golpe', 'junto', 'junto_se') or n.get('acao')) and k not in ('de_pe',): return f"{nm}: {f['nome']} está no chão (levante antes)"
    if jeito == 'golpe' or k in ('troco', 'eco', 'escama_solta', 'corta_corda', 'seta_de_arreio'):
        if w['distancia'] and f['recarga'] > 0: return f'{nm}: a besta está descarregada'
        if f['fol'] < max(w['folego'], n.get('folego_custa') or 0) and como != 'junta': return f"{nm}: falta fôlego para o golpe ({max(0, f['fol'])})"
    p = PEDE.get(k)
    m = p(S, f, n, als, casa, como) if p else None
    if m: return m if m == LONGE else f'{nm}: {m}'
    if quem == 'casa':
        if casa is None: return f'{nm}: em que casa? (`casa N`)'
        if abs(casa - f['x']) > _alc(S, f, k, n): return f'{nm}: a casa {casa} está longe demais (até {_alc(S, f, k, n)})'
        return None
    if quem in ('si', 'nada', '-') or k == 'troco' and como == 'junta': return None
    if casa is not None and k in LE_CASA and not als: return None      # (a equipe, acertos) `fazer frasco cura casa 3`: o livro a manda, e a mesa perguntava "em quem?" (a distância quem conferiu foi o PEDE dela)
    if not als: return f'{nm}: em quem?'
    if quem == 'ini2' and len(als) > 2 or quem != 'ini2' and len(als) > 1: return f'{nm}: é em um só'
    longe = None
    for e in als:
        if quem in ('ini', 'ini2') and e['lado'] == f['lado']: return f"{nm}: {e['nome']} é dos seus"
        if quem in ('ali', 'soali', 'caido') and e['lado'] != f['lado']: return f"{nm}: {e['nome']} não é dos seus"
        if quem == 'soali' and e is f: return f'{nm}: é para um dos seus, não para si'
        if quem == 'caido' and e['estado'] != 'caido': return f"{nm}: {e['nome']} não está caído"
        if quem in ('ini', 'ini2') and e['estado'] != 'pe' or e['estado'] not in ('pe', 'caido'): return f"{nm}: {e['nome']} já está fora da luta"
        if e['estado'] == 'caido' and quem in ('ali', 'soali', 'quem') and not (set(n) & {'morte_mais', 'fecha_filete', 'cura_pct', 'puxa', 'tira_estados'}): return f"{nm}: {e['nome']} está caído"
        m = _alvo_nao(S, f, e, k, pede, n)
        if m: return f'{nm}: {m}'
        a = _alc(S, f, k, n); d = L.dist(f, e)
        if d > a or alc == 'arma' and quem in ('ini', 'ini2') and d > 1 and not any(x[0] is e for x in L.alvos(S, f, w, cerco=False)): longe = e
    if longe is not None: return LONGE if not L._nao_anda(S, f) and not f['chao'] and longe is not f else f"{nm}: {longe['nome']} está longe demais"
    return None


PAGA = ('materia_custa', 'prata', 'gasta_dur_propria', 'fome')      # os preços que o _gasta tira por todas (além dos do unica.luta_gasta): a CL-TEXTO (provas_unicas.falta) os conta como lidos
def le_por_todas(k):
    """o que o corredor lê por ela, fora da função dela: o que ela pede (PEDE), os preços do _gasta, e o alcance que o feitio diz (casas, linha, anda)"""
    b = _b(k); return ([PEDE[b]] if b in PEDE else []), set(PAGA) | ({FEITIO[b][1]} if b in FEITIO else set())


# ---------- OS JEITOS (a função de quase todas) ----------
def _agora(f, k, n, fator=1): f['uni_agora'] = [k, n, fator, _ferro(n)]
def _anuncia(S, f, k, als=(), mais=''): L.diz(S, f"  {f['nome']}: {_nm(k).upper()}" + (f" em {' e '.join(e['nome'] if e is not f else 'si' for e in als)}" if als else '') + mais)


def _bate(S, f, e, k, n, fator=1, porque=None, w=None, foge=False):
    """um golpe livre de f em e com o que a única põe nele. Devolve o golpe (ou None)"""
    w = w or L.arma_de(S, f)
    if f['estado'] != 'pe' or e['estado'] != 'pe' and not (foge and e['estado'] == 'fugiu') or S['fim'] or w['distancia'] and f['recarga'] > 0: return None
    _agora(f, k, n, fator); r = L.golpe(S, f, e, w, livre=porque or _nm(k)); f.pop('uni_agora', None)
    if w['distancia'] and w['recarga']: f['recarga'] = recarga(S, f, w)
    return r


def _paga_folego(S, f, n, w, dois=False):
    """o fôlego do golpe da única: o maior entre o da arma e o que ela pede (que já foi pago)"""
    f['fol'] -= w['folego'] if dois else max(0, w['folego'] - (n.get('folego_custa') or 0)); f['golpeou_t'] = True


def _legado(f, n):
    """(a Peça e a Mão) o que o golpe do legado dele põe no alvo (o Coração, o Selo) entra junto; o legado que não é golpe fica só no peso"""
    g = next((x for x in f['unicas'] if _b(x) in ('golpe_fera', 'golpe_fenda')), None); q = unica.luta_n(f, g) if g else {}
    return {**{a: q[a] for a in ('quebra', 'critico_em', 'conta_benta', 'atordoa', 'silencia', 'nao_ergue') if a in q}, **n}


def fol_do_golpe(b, n, w=None):
    """(a equipe, veio) o fôlego que sai na única que é ELA o golpe da arma (a conta do _paga_folego): o maior entre o da arma w e o que ela pede; em Duas na Corda, os dois. None: não é golpe. Sem a arma: 0"""
    if (FEITIO[b][2] if b in FEITIO else None) != 'golpe' and b not in ('corta_corda', 'seta_de_arreio', 'troco', 'salto_da_vara', 'escama_solta') or n.get('espera'): return None
    q = n.get('folego_custa') or 0; g = w['folego'] if w else 0; return g + q if b == 'duas_na_corda' else max(g, q)


def _golpeia(S, f, k, n, als, como=None, w=None):
    """um golpe da arma com o que a única põe nele (dois, quando ela dá dois), quem mais ela pega no mesmo movimento, e o que ela deixa em quem a fez"""
    w = w or L.arma_de(S, f); e = als[0]; gs = n.get('golpes', 1) if k in ('duas_na_corda', 'mao_dono') else 1; pegou = []; livre = ''
    if k == 'lanca_sem_volta' or k == 'correia_no_pulso' or k == 'nome_na_seta': w = dict(w, alcance=max(w['alcance'], n['casas']), haste=False)
    m = n if k not in ('duas_na_corda', 'mao_dono') else _sem(n, 'golpes')
    if 'conta' in n and k in ('acerto_de_contas', 'no_mesmo_corte'): q = e.get('uni_deu', 0) if k == 'acerto_de_contas' else len(e['filetes']) + bool(e['sangra']); m = _por_conta(m, q); L.diz(S, f"    {n['conta']}: {q}"); e.update(uni_deu=0) if k == 'acerto_de_contas' else None
    if k == 'golpe_mestre' and n.get('por_tema'): m = _tema(f, m)
    if k == 'peca_mao': m = _legado(f, m)
    ja = []
    for i in range(gs):
        g = als[i % len(als)]
        if g['estado'] != 'pe': g = next((x for x in als if x['estado'] == 'pe'), None) or next((x[0] for x in L.alvos(S, f, w, cerco=False)), None)
        if g is None or f['estado'] != 'pe' or S['fim']: break
        if g in ja and n.get('vale_para') == 'dois alvos': break      # (as Duas na Corda, até a Firmada) cada flecha num homem: a segunda não vai em quem já levou a primeira
        ja.append(g); _agora(f, k, m); r = L.golpe(S, f, g, w, livre=livre); f.pop('uni_agora', None)
        if r and r.get('acertou'): pegou.append(g)
    _paga_folego(S, f, n, w, k == 'duas_na_corda')
    if 'repouso_dias' in n: f['uni_morto'] = [n['repouso_dias'], n['verdades']]; L.diz(S, f"    (o morto cobra: {n['repouso_dias']} dia de repouso nas feridas)".replace('-', '−'))
    if w['distancia']: f['recarga'] = recarga(S, f, w)
    if f['estado'] != 'pe' or S['fim']: return pegou
    outros = [x for x in L.inimigos(S, f) if x is not e and _colado(x, e)]
    if 'segundo_alvo' in n and k != 'ponta_e_conto':        # (a Pancada que Atravessa) quem está atrás do primeiro, em linha
        dx = 1 if e['x'] > f['x'] or e['x'] == f['x'] and L.frente(f) > 0 else -1; v = next((x for x in sorted(L.inimigos(S, f), key=lambda x: abs(x['x'] - e['x'])) if x is not e and 0 <= (x['x'] - e['x']) * dx < n['linha']), None)
        if v and pegou: _bate(S, f, v, k, dict(quebra=n['quebra']), n['segundo_alvo'], 'atravessa', w)
    elif 'segundo_alvo' in n:                               # (Ponta e Conto) o cabo volta e pega o outro; sozinho, o conto pega o mesmo homem, pela metade
        v = outros[0] if outros and L.dist(f, outros[0]) <= max(1, w['alcance']) else e; _bate(S, f, v, k, dict(derruba=n['derruba']), n['segundo_alvo'] / (1 if v is not e else 2), 'o conto', w)
    elif 'alvos' in n and k == 'foice_baixa' and n['alvos'] > 1 and outros and L.dist(f, outros[0]) <= max(1, w['alcance']): _bate(S, f, outros[0], k, _sem(n, 'acerto_depois'), 1, 'a mesma passada', w)
    elif 'alvos' in n and k == 'odre_rebentado' and pegou:
        for x in outros[:n['alvos'] - 1]: _corre(S, f, x, k, n['queima'], _medio(S, f, x, w), fogo=True)
        if n.get('chao_arde'): S['uni_chao'] = [c for c in S.get('uni_chao') or [] if c['k'] != k] + [dict(k=k, de=f['nome'], lado=f['lado'], x=[e['x']], n=n, ate=S['r'] + n['chao_arde'], todos=True, ja={}, arde=[n['queima'][0], _medio(S, f, e, w)])]; L.diz(S, f"    a casa {e['x']} fica ardendo")
    if k == 'rente_a_orelha' and n.get('troca_livre'): _troca_lugar(S, f, e)      # (a equipe, catálogo) depois do golpe, e só por quem está mais ferido: antes a troca vinha primeiro, e a haste batia colada no inimigo
    # o que fica em quem a fez
    if 'defesa' in n: _poe(S, f, k + ':eu', f, n['turnos'] + 1, dict(defesa=n['defesa'])); L.diz(S, f"    {f['nome']}: Defesa +{n['defesa']} até o próximo turno")
    if 'sem_flanco' in n: _poe(S, f, k + ':eu', f, (n.get('turnos') or 1) + 1, dict(sem_flanco=1))
    if 'voce_preso' in n: _poe(S, f, k + ':eu', f, 2, dict(parado=1))
    if 'recua' in n and k == 'talho_despedida' and n['sem_golpe_livre'] and n['acerto_depois']: q = _anda_livre(S, f, -L.frente(f), n['recua']); L.diz(S, f"    {f['nome']} sai {q} casa{_s(q)}, sem golpe livre")
    if 'troca_livre' in n and k == 'talho_despedida' and n['troca_livre']:
        if (f.get('arma2') or {}).get('distancia') and _troca_arma(S, f) and n.get('golpe_livre') and e['estado'] == 'pe': _bate(S, f, e, k + ':tiro', {}, n['golpe_livre'], 'a flecha da saída')
    elif 'golpe_livre' in n and n['golpe_livre']:           # (a Correia no Pulso) o cabo, em quem colou nele
        v = next((x for x in L.inimigos(S, f) if x is not e and _colado(x, f)), None)
        if v: _bate(S, f, v, k, {}, n['golpe_livre'], 'com o cabo')
    if 'larga_arma' in n and n['larga_arma']: f['sem_arma'] = True; f['uni_recolhe'] = bool(n.get('recolhe_livre')); L.diz(S, f"    a haste fica no outro: {f['nome']} está sem ela na mão")
    if n.get('espera_dias') and e['estado'] == 'fugiu': f['uni_seta_dia'] = [e['nome'], n['espera_dias']]; L.diz(S, f"    ele fugiu: a seta espera por {e['nome']} até amanhã")
    if 'divida' in n and k == 'nome_na_seta' and e['estado'] in ('morto', 'caido'): f['divida'] = f.get('divida', 0) + n['divida']; L.diz(S, f"    o nome de {e['nome']} se apaga na seta: {f['nome']} fica devendo")
    return pegou


def _tema(f, n):
    """(o Golpe do Mestre) o que o golpe do mestre deixa é do tema da forja dele: o Silêncio cala, o Lobo sangra, a Serra expõe, as Cinzas queimam; o resto sacode a cabeça"""
    t = U.sem_acento(' '.join((f.get('classe') or {}).get('nomes') or ()) + ' ' + str(f.get('tema') or ''))
    q = 'silencia' if 'silencio' in t else 'sangra' if 'lobo' in t or 'presa' in t else 'exposto' if 'serra' in t else 'queima' if 'cinza' in t or 'brasa' in t or 'fogo' in t else 'atordoa'
    return _sem(n, *[x for x in ('silencia', 'sangra', 'exposto', 'queima', 'atordoa') if x != q])


def _troca_lugar(S, f, e):
    o = next((o for o in L.de_pe(S, f['lado']) if o is not f and min(f['x'], e['x']) <= o['x'] <= max(f['x'], e['x']) and o['x'] != f['x']), None)
    if o and o['pv'] / o['pvmax'] < f['pv'] / f['pvmax']: f['x'], o['x'] = o['x'], f['x']; L.diz(S, f"    {o['nome']} está mais ferido: {f['nome']} troca de lugar com ele no mesmo movimento"); L._pisou(S, f, o['x'], f['nome']); L._pisou(S, o, f['x'], o['nome'])      # (variedade)


def _efeito(S, f, k, n, als):
    """sem golpe: um teste do outro, a Conjuração contra a Firmeza, o que se joga nele, ou só o que o alcance dá"""
    pegou = []
    if 'alvos' in n and k == 'fumo_na_ponta': als = (als + [x for x in L.inimigos(S, f) if x not in als and _colado(x, als[0])])[:n['alvos']]
    for e in als:
        if e['estado'] != 'pe': continue
        if k in LANCE:
            if not _lance(S, f, e, k, n.get('conjuracao') or 0): continue
        elif 'rende_cd' in n:
            if not _rende(S, f, e, k, n['rende_cd']):
                if 'acerto_depois' in n: _prox(S, f, k, dict(acerto=n['acerto_depois']), e['nome'], 1, 2)
                continue
            if n.get('favores'): f.setdefault('uni_favores', []).append(e['nome']); L.diz(S, f"    {e['nome']} fica devendo um favor a {f['nome']}")
            pegou.append(e); continue
        elif 'dano_raio' in n:
            if not _raio(S, f, e, n['dano_raio'], k): continue
            pegou.append(e); continue
        elif 'dado' in n:
            if _joga(S, f, e, n['dado'], k) and n.get('segundo_alvo'):
                v = next((x for x in L.inimigos(S, f) if x is not e and _colado(x, e)), None)
                if v: _joga(S, f, v, n['dado'], k, n['segundo_alvo'])
        elif 'teste' in n and k != 'grilhao' and not _testa(S, e, n['teste'], n['cd'], _nm(k), k): continue
        pegou.append(e); _no_alvo(S, f, e, k, n)
    if 'recua' in n and k == 'um_pelo_outro': q = _anda_livre(S, f, -L.frente(f), n['recua']); L.diz(S, f"    {f['nome']} sai {q} casa{_s(q)}")
    return pegou


def _junto(S, f, k, n, als, se=False):
    """vai no próximo golpe dele (naquele alvo). se: só se paga se o golpe acertar"""
    e = als[0]; m = _sem(n, 'acao', 'usos', 'por'); _prox(S, f, k, m, e['nome'], n.get('golpes', 1) if 'protecao_alvo' not in n else 1, None, se)
    if 'voce_preso' in n: _poe(S, f, k + ':eu', f, 2, dict(parado=1))
    if f.get('controla'):                                   # o golpe que a leva é o da ordem que FICA: a de uma vez que esperava debaixo da única (a cura, a atadura, a Arte) segue na frente dele (sumia aqui, calada)
        cima = None; o = S['ordens'].get(f['nome'])
        while L.de_uma_vez(o): cima, o = o, o.get('antes')
        if o and o.get('acao') != 'atacar': L.diz(S, f"    ela vai no golpe: a ordem `{L._escrita(o)}` cede a `atacar {e['nome']}`")
        o = dict(o if o and o.get('acao') == 'atacar' else {}, acao='atacar', alvo=e['nome'])
        if cima: cima['antes'] = o
        else: S['ordens'][f['nome']] = o


def _perto(S, f, n, lado):
    c = n.get('casas') if isinstance(n.get('casas'), int) else 1
    return [x for x in L.de_pe(S, lado) if L.dist(f, x) <= c]


def _seus(S, f, k, n, als):
    """em si, no aliado escolhido, ou nos seus em volta"""
    if FEITIO[k][0] == 'nada':
        gs = [g for g in _perto(S, f, n, f['lado']) if k != 'de_pe' or g['chao'] or g['abalado'] or g.get('acuado')]; gs.sort(key=lambda g: (-(g['chao'] + g['abalado'] + 2 * bool(g.get('acuado'))), L.dist(f, g))); gs = gs[:n.get('alvos', len(gs))]
        if 'volta_fujao' in n and n['volta_fujao']:
            for g in S['L']:
                if g['lado'] == f['lado'] and g['estado'] == 'fugiu' and not g.get('uni_voltou'): g.update(estado='pe', x=f['x'] - L.frente(f), abalado=True, uni_voltou=True, fugiu=False); L.diz(S, f"    {g['nome']} ouve a voz e volta para a luta (abalado)"); break
    else: gs = als or [f]
    for g in gs:
        if 'folego_cada' in n and n['folego_cada']:
            if f['fol'] < n['folego_cada']: break
            f['fol'] -= n['folego_cada']
        caido = k == 'de_pe' and g['chao']; _nos_seus(S, f, g, k, n)
        if k == 'emplastro_mascado': g.setdefault('uni_emplastro', []).append(f['nome'])      # (um por pessoa: o _pede_emplastro recusa o segundo na mesma)
        if caido and not g['chao'] and n['golpe_livre']:      # (De Pé) quem levanta com a voz dele levanta batendo
            al = [e for e, p in L.alvos(S, g, L.arma_de(S, g), cerco=False)]
            if al: _bate(S, g, min(al, key=lambda e: e['pv'] / e['pvmax']), k, {}, n['golpe_livre'], 'levanta batendo')
    return gs


def _em_volta(S, f, k, n):
    """a aura: o que ela dá aos seus a tantas casas de quem a faz (o pendão e a haste fincada: da casa em que ficaram)"""
    c = {}
    if 'defesa' in n: c['defesa'] = n['defesa']
    if 'coragem' in n: c['coragem'] = n['coragem']
    if 'acerto' in n: c['acerto'] = n['acerto']
    if 'dano' in n: c['dano'] = round(n['dano'] - 1, 4)
    if 'reduz' in n: c['reduz'] = n['reduz']
    if 'firmeza' in n: c['firmeza'] = n['firmeza']
    if 'reduz_feitico' in n: c['reduz_feitico'] = n['reduz_feitico']
    if 'sem_flanco' in n: c['sem_flanco'] = 1
    if 'sem_deslocar' in n: c['sem_deslocar'] = 1
    if 'folego_por_golpe' in n: c['folego_por_golpe'] = n['folego_por_golpe']
    if 'morte_mais' in n: c['morte_mais'] = n['morte_mais']
    if 'mana_menos' in n: c['mana_menos'] = n['mana_menos']
    if 'quebra_vira_acuado' in n and n['quebra_vira_acuado']: c['nao_foge'] = 1
    if 'seu_passo' in n: c['passo_max'] = n['seu_passo']
    if 'queima' in n: c['golpe'] = {x: n[x] for x in ('queima', 'conta_benta', 'sem_atar') if n.get(x)}
    if 'troca_livre' in n and n['troca_livre']: c['sem_golpe_livre'] = 1      # (ombro com ombro, trocam de lugar: o ferido sai da frente)
    if 'folego' in n:
        for g in _perto(S, f, n, f['lado']): g['fol'] = min(g['folmax'], g['fol'] + n['folego'])
        L.diz(S, f"    segurar o lugar devolve {n['folego']} de fôlego aos seus")
    fixa = k in ('pendao', 'haste_fincada'); _aura(S, f, k, n['casas'], n.get('turnos'), c, f['x'] if fixa else None, **({'cai': n['medo_se_cai']} if 'medo_se_cai' in n else {}))
    if k == 'haste_fincada' and not f.get('bicho'): f['sem_arma'] = True; f['uni_fincada'] = f['turnos_n'] + n['turnos'] - 1; L.diz(S, f"    a haste fica no chão: {f['nome']} luta com o que tem à mão (arrancá-la custa uma ação, e acaba com tudo)")
    qs = [g['nome'] for g in _perto(S, f, n, f['lado'])]; L.diz(S, f"    em {', '.join(qs)}: " + ', '.join(f'{DIZ[a]}{_mais(a, b)}' for a, b in c.items() if a in DIZ) + (' · o ferro dos seus deixa fogo' if 'golpe' in c else '') + (f" ({n['turnos']} turno{_s(n['turnos'])})" if n.get('turnos') and n['turnos'] < 50 else ' (enquanto durar a luta)'))


def arrancou(S, f):
    """apanhou a haste que fincou: a luz dela acaba (luta, a ação de apanhar)"""
    f.pop('uni_fincada', None); S['uni_auras'] = [a for a in S.get('uni_auras') or [] if a['k'] != 'haste_fincada' or a['de'] != f['nome']]


def _aura_cai(S, a):
    """o pano no chão: os que ele segurava testam a coragem"""
    L.diz(S, f"  {_nm(a['k'])} de {a['de']} vai ao chão")
    for g in L.de_pe(S, a['lado']):
        if a.get('x') is None or abs(g['x'] - a['x']) <= a['casas']: g['medo_fontes'][f"{a['k']}:cai"] = a['cai']


def _em_todos(S, f, k, n):
    """nos inimigos em volta (e, quando ela serve aos seus também, neles)"""
    es = _perto(S, f, n, L.outro(f['lado']))[:n.get('alvos', 99)]
    for e in es:
        if 'teste' in n and 'cd' in n:
            if not _testa(S, e, n['teste'], n['cd'], _nm(k), k):
                if 'opiniao_se_percebe' in n: f.setdefault('uni_viu', []).append([e['nome'], n['opiniao_se_percebe']])
                continue
            if 'sem_reacao' in n: _poe(S, e, k + ':reac', f, 1, dict(sem_reacao=1)); e['reac'] = 0
            if 'costas' in n: _prox(S, f, k, dict(costas=1), e['nome'], 1, 2)
            continue
        if 'coragem_alvo' in n: _poe(S, e, k, f, n.get('turnos') or 1, dict(coragem=n['coragem_alvo'])); L.diz(S, f"    {e['nome']}: coragem {n['coragem_alvo']}".replace('-', '−'))
        if 'medo' in n: _medo(S, f, e, k, n['medo'])
    if 'coragem' in n: [_poe(S, g, k, f, n['turnos'], dict(coragem=n['coragem'])) for g in _perto(S, f, dict(casas=8), f['lado'])]; L.diz(S, f"    os seus: coragem +{n['coragem']}")
    if 'amigo_mais' in n and n['amigo_mais']: [_poe(S, g, k, f, 2, dict(coragem=n['amigo_mais'])) for g in _perto(S, f, n, f['lado']) if g is not f]
    if 'folego' in n and n['folego'] and any(e['abalado'] or e.get('acuado') or e['estado'] == 'fugiu' for e in es): f['fol'] = min(f['folmax'], f['fol'] + n['folego']); L.diz(S, f"    o medo deles é fôlego dele (+{n['folego']})")


def _generica(S, f, k, n, quando, alvo=None, alvos=(), casa=None, como=None, **x):
    """a função de quase todas: o preço já foi pago (o do junto_se se paga no acerto); o FEITIO diz o jeito"""
    if quando != 'ordem': return _dispara(S, f, k, n, quando, **x)
    n = _opc(n, como); j = FEITIO[k][2]; als = list(alvos) or ([alvo] if alvo else [])
    if j == 'arma': return _declara(S, f, k, n, als, como)
    _anuncia(S, f, k, als, f' ({como})' if como else f' na casa {casa}' if casa is not None else '')
    if j == 'golpe': _golpeia(S, f, k, n, als, como)
    elif j == 'junto': _junto(S, f, k, n, als)
    elif j == 'junto_se': _junto(S, f, k, n, als, True)
    elif j == 'efeito':
        for e in _efeito(S, f, k, n, als): _remate(S, f, e, k, 0, None, None, None)
    elif j == 'seus': _seus(S, f, k, n, als)
    elif j == 'aura': _em_volta(S, f, k, n)
    elif j == 'todos': _em_todos(S, f, k, n)
    elif j == 'chao':
        dx = L.frente(f); q = n.get('linha') or (n['casas'] if FEITIO[k][1] == 'arma' or k == 'estacas_na_lama' else 1); xs = [casa + dx * i for i in range(q if isinstance(q, int) else 1)]; _arma_chao(S, f, k, n, xs)
        for e in L.de_pe(S):                                # quem já está ali
            if e['x'] in xs and (n.get('pega_os_seus') or e['lado'] != f['lado']) and k not in ('estacas_na_lama', 'ferro_enterrado', 'cova_de_lobo'): pisa(S, e)
        if 'cobertura' in n: _aura(S, f, k, 1, n['turnos'], dict(cobertura=n['cobertura']), min(xs) if dx > 0 else max(xs))
    if FEITIO[k][0] in ('si', 'nada', 'ali', 'soali', 'quem', 'casa') and j != 'efeito': _remate(S, f, None, k, 0, None, None, None)
    return 0


_generica.feitio = True
PEDE = {}                   # o que uma só pede, antes do dado: chave → função(S, f, n, als, casa, como) → o motivo, LONGE ou None
def _pede(*ks):
    def d(fn): PEDE.update({k: fn for k in ks}); return fn
    return d


def _faz(*ks):
    """a função própria de uma única na luta (a que o feitio não cobre)"""
    def d(fn):
        fn.feitio = True
        for k in ks: PROPRIA[k] = fn; unica.faz(k, onde='luta')(fn)
        return fn
    return d


PROPRIA = {}


# ---------- AS QUE ESPERAM (declaradas antes: `arma`) ----------
GOLPE_NA_CHEGADA = ('pedagio_sangue', 'ponta_rubra', 'espera_javali')
def _declara(S, f, k, n, als, como):
    """fica armada até o começo do próximo turno dele (o casaco: até valer). O uso, o fôlego e a reação se pagam quando dispara; a ação de esperar, agora"""
    f.setdefault('uni_arma', {})[k] = SEMPRE if k == 'casaco_vazio' else f['turnos_n']; f['uni_mira'] = als[0]['nome'] if als else (f.get('uni_mira') if k == 'tiro_de_aviso' else None)
    if k == 'virote_guardado': f['uni_espera'] = como
    _anuncia(S, f, k, als, (f': solta se {como}' if k == 'virote_guardado' else ': espera') if n.get('acao') else ' (armada)')
    if k == 'espera_javali': _poe(S, f, k + ':eu', f, 1, dict(parado=1))
    if k == 'guarda_do_caido' and als: als[0]['uni_vigia_caido'] = [f['nome'], n['morte_mais'], n.get('levanta_pct') or 0, S['r']]; f['uni_arma'][k] = SEMPRE; f['uni_caido'] = als[0]['nome']; als[0]['uni_morte'] = max(als[0].get('uni_morte', 0), n['morte_mais'])
    if n.get('acao'): f['resguardo'] = True


def _armada(f, k): return (f.get('uni_arma') or {}).get(k, -1) >= f['turnos_n']


def _dispara(S, f, k, n, quando, quem=None, de=None, **x):
    """o gatilho veio, e a armada responde: o golpe livre em quem chega, o tiro antes do movimento"""
    e = quem or de; w = L.arma_de(S, f)
    if e is None or e['estado'] != 'pe' or f['estado'] != 'pe' or f['chao'] or not _armada(f, k): return None
    if not (f.get('uni_resta') or {}).get(k) and (_pode(S, f, k, n) or _falta(S, f, n)) or _mao_nao(S, f, FEITIO[k][3], w): return None
    d = L.dist(f, e)
    if k in GOLPE_NA_CHEGADA:
        if quando != 'inimigo_chega' or d > max(1, w['alcance']): return None
        if k == 'espera_javali' and (e.get('uni_andou') or [0, 0])[1] < 2: return None
        m = n
        if 'conta' in n and k == 'espera_javali': m = _por_conta(n, e['uni_andou'][1])
    elif k == 'guarda_do_caido':
        c = L.por_nome(S, f.get('uni_caido') or '')
        if quando == 'inimigo_golpeia' and (x.get('livre') or L.arma_de(S, e)['distancia']) or not c or c['estado'] != 'caido' or L.dist(f, c) > n['casas'] or d > max(1, w['alcance']): return None
        c['uni_vigia_caido'][3] = S['r']; m = _sem(n, 'morte_mais')
    else:                                                   # os tiros que esperam
        if f['recarga'] > 0 or f.get('uni_mira') and f['uni_mira'] != e['nome'] or k == 'virote_guardado' and MOVES.get(f.get('uni_espera'), quando) != quando or not any(x_[0] is e for x_ in L.alvos(S, f, w, cerco=False)) or quando == 'inimigo_golpeia' and k == 'tiro_de_aviso' and x.get('livre'): return None
        m = n
    q = (f.get('uni_resta') or {}).pop(k, None)              # (a Plena de algumas vale para um segundo homem, na mesma espera e pelo mesmo preço)
    if q is None: _gasta(S, f, k, n); q = n.get('golpes') or n.get('alvos') or 1
    if q > 1: f.setdefault('uni_resta', {})[k] = q - 1
    elif k != 'guarda_do_caido': f['uni_arma'].pop(k, None)
    _anuncia(S, f, k, [e]); r = _bate(S, f, e, k, _sem(m, 'golpe_livre', 'alvos', 'golpes', 'casas', 'para', 'tira_acao', 'perde_canalizado'), n.get('golpe_livre') or 1, _nm(k))
    if 'durabilidade' in n and r: L._gasta(S, f, w, -n['durabilidade'])
    if e['estado'] != 'pe' or S['fim']: return dict(nega=True) if quando == 'inimigo_golpeia' else True
    if k == 'virote_guardado' and r and r.get('acertou') and (r.get('dano') or 0) > 0:
        if n.get('perde_canalizado') and e.get('canaliza'): import magia; magia.perde(S, e, 'sem teste')
        if n['tira_acao']: L.diz(S, f"    {e['nome']} perde o que ia fazer"); return dict(nega=True) if quando == 'inimigo_golpeia' else True
    if 'para' in n and n['para'] and r and r.get('acertou') and quando == 'inimigo_chega': L.diz(S, f"    {e['nome']} para ali"); return True
    return None


# ---------- AS DE FUNÇÃO PRÓPRIA: a luta dos ofícios e das trilhas (Comuns e Incomuns) ----------
@_faz('linha_no_chao')
def _linha(S, f, k, n, quando, **x):
    """risca o chão e fica: vale por mais homens na frente, tem Defesa a mais, e quem chega nele chega torto; na Plena, cobre quem está colado. Quem sai, apaga a linha"""
    _anuncia(S, f, k); c = dict(homens=n['vale_por_homens'], defesa=n['defesa'], chega_pena=n['acerto_alvo'], parado=1 if n['voce_preso'] else 0); _poe(S, f, k, f, n['turnos'], c)
    if n['casas']: _aura(S, f, k, n['casas'], n['turnos'], dict(chega_pena=n['acerto_alvo'], defesa=n['defesa'])); S['uni_auras'][-1]['fora'] = f['nome']; _poe(S, f, k, f, n['turnos'], _sem(c, 'defesa', 'chega_pena'))
    L.diz(S, f"    vale por {n['vale_por_homens']} homens na frente, Defesa +{n['defesa']}, e quem chega nele tem {n['acerto_alvo']} no acerto ({n['turnos']} turnos; não sai do lugar)".replace('-', '−')); _remate(S, f, None, k, 0, None, None, None)


@_faz('convite')
def _convite(S, f, k, n, quando, **x):
    """mostra o peito: a Defesa cai, e o primeiro que o golpear de perto leva um golpe livre de volta (errou, _atacou)"""
    if quando != 'ordem': return None
    _anuncia(S, f, k); _poe(S, f, k, f, 2, dict(defesa=n['defesa'])); L.diz(S, f"    Defesa {n['defesa']} até o primeiro golpe de perto que lhe derem (ninguém vindo, por duas rodadas): quem o golpear de perto leva um golpe livre ({round(100 * n['golpe_livre'])}% do dano{', +' + str(n['acerto']) + ' no acerto' if n['acerto'] else ''})".replace('-', '−'))      # (o prazo 2: o turno em que o faz e o seguinte inteiro; o _atacou fecha a guarda no primeiro golpe de perto)


@_faz('por_cima_de_mim')
def _anteparo(S, f, k, n, quando, **x):
    """o golpe e o tiro em quem está colado nele vão nele (na Plena, também o feitiço de um alvo só), e dele tiram menos"""
    _anuncia(S, f, k); _poe(S, f, k, f, n['turnos'] + 1, dict(chama=2 if 'feitiço' in n['pega'] else 1, reduz=n['reduz'], parado=1 if n['voce_preso'] else 0, chama_casas=n['casas'])); L.diz(S, f"    o que for em quem está colado nele ({n['pega']}) vai nele, com {round(100 * n['reduz'])}% a menos")


@_faz('frasco_atirado')
def _frasco(S, f, k, n, quando, alvo=None, casa=None, como=None, **x):
    """atira a poção de verdade: ela sai da carga e age onde quebra (o aliado bebe do ar; o inimigo leva o veneno ou o que ferir), e parte do que fez pega também quem está colado"""
    import magia
    b = _que_frasco(f, como, alvo is None or alvo['lado'] == f['lado']); nm_, c, eid = magia._pocao(f, b); alvo = alvo or min((g for g in L.de_pe(S, f['lado'] if nm_ in FRASCO_BOM else L.outro(f['lado'])) if abs(g['x'] - casa) <= 1), key=lambda g: g['pv'] / g['pvmax'], default=None) if casa is not None else alvo or f      # (a equipe, acertos) na casa, o frasco bom pega um dos seus e o veneno um dos outros (o veneno caía nos seus)
    if eid is None: f['carga'][b] -= 1; g = f.setdefault('gastou', {}); g[b] = g.get(b, 0) + 1; f['carga'][b] or f['carga'].pop(b)
    else: f['elixires'] = [e for e in f['elixires'] if e['id'] != eid]; f.setdefault('elixires_gastos', []).append(eid)
    _anuncia(S, f, k, [alvo] if alvo else [], f' ({magia.nome_pocao(nm_, c)})')
    if not alvo: L.diz(S, '    o frasco quebra no chão, em ninguém'); return
    resto = [g for g in L.de_pe(S) if g is not alvo and _colado(g, alvo) and (g['lado'] == alvo['lado'] or n.get('pega_os_seus'))][:n['alvos'] - 1] if n['segundo_alvo'] else []
    for g, q in [(alvo, 1)] + [(g, n['segundo_alvo']) for g in resto]: _frasco_pega(S, f, g, nm_, c, q)


def _frasco_pega(S, f, g, nm_, c, q):
    """o que há no frasco, em g (q: a parte que lhe cabe)"""
    import magia
    if nm_ == 'cura' and 'sem vida' not in (g.get('tracos') or ()):
        nd = max(1, round(int(TM.POCAO_CURA.split('d')[0]) * q)); v = magia.cura(S, g, f"{nd}d{TM.POCAO_CURA.split('d')[1]}", c, de=f, tipo='poção', k='cura'); L.diz(S, f"    {g['nome']} recupera {v} ({g['pv']}/{g['pvmax']})")      # (variedade)
        if g['estado'] == 'caido' and v: magia._firma(S, g)
    elif nm_ == 'antídoto': ok = bool(g.get('veneno')) and g.get('veneno_cat', 0) <= c; g['veneno'] = None if ok else g.get('veneno'); L.diz(S, f"    {'o veneno sai de ' + g['nome'] if ok else g['nome'] + ': nada a tirar'}")
    elif nm_ == 'mana' and g.get('mana_max'): v = min(g['mana_max'] - g['mana'], int(TM.POCAO_MANA * (c + 1) * q)); g['mana'] += v; L.diz(S, f"    {g['nome']} recupera {v} de Mana")
    elif nm_ == 'guarda': s = g.setdefault('est', {}); s['guarda_p'] = max(c, s.get('guarda_p') if s.get('guarda_p') is not None else -1); L.diz(S, f"    {g['nome']}: conta como tendo amuleto {T.CATS[c]}")
    elif nm_ == 'fúria': g.setdefault('est', {})['furia'] = [TM.ESTADOS['furia']['rodadas'], c]; L.diz(S, f"    {g['nome']} entra em fúria")
    elif g['lado'] != f['lado']: _fere(S, f, g, _medio(S, f, g) * 0.4 * q, 'o vidro e o que havia nele')
    else: L.diz(S, f"    {g['nome']}: nada acontece")


FRASCO_BOM = ('cura', 'antídoto', 'fúria', 'guarda', 'mana')      # o que se atira aos seus; o resto (o veneno, o ácido, o óleo) é para os outros
LE_CASA = ('frasco_atirado', 'palavra_na_boca')      # (a equipe, acertos) as que vão `em ALVO` ou `casa N`
def _que_frasco(f, como, seu):
    """o frasco que a ordem disse (ou o que serve: cura para os seus, veneno para o outro)"""
    import magia
    bs = [b for b, q in (f.get('carga') or {}).items() if q > 0] + [e['id'] for e in f.get('elixires') or ()]
    if como: return next((b for b in bs if U.sem_acento(como) in U.sem_acento(str(b)) or U.sem_acento(como) in U.sem_acento(magia.nome_pocao(*magia._pocao(f, b)[:2]))), None)
    return next((b for q in (('cura', 'antídoto', 'fúria', 'guarda', 'mana') if seu else ('veneno', 'ácido', 'óleo')) for b in bs if magia._pocao(f, b)[0] == q), None) if bs else None


@_pede('frasco_atirado', 'gole_de_prova', 'meia_dose')
def _pede_frasco(S, f, n, als, casa, como):
    g = als[0] if als else f
    if not (f.get('carga') or f.get('elixires')): return 'não leva poção nenhuma'
    if _que_frasco(f, como, g['lado'] == f['lado']) is None: return f"não leva {'“' + como + '”' if como else 'poção que sirva'}"
    if casa is not None and abs(casa - f['x']) > n.get('casas', 1): return f"a casa {casa} está longe demais (até {n.get('casas', 1)})"      # (a equipe, acertos) o Gole e a Meia Dose não têm `casas`: `fazer gole casa 3` era erro de programa
    return None


@_faz('salto_da_vara')
def _salto(S, f, k, n, quando, alvo=None, **x):
    """passa por cima dele, sem golpe livre, e bate do outro lado: pelas costas"""
    e = alvo; _anuncia(S, f, k, [e]); dx = 1 if e['x'] > f['x'] or e['x'] == f['x'] and L.frente(f) > 0 else -1; tem = [o['x'] for o in L.inimigos(S, f) if o is not e]
    if e['x'] + dx not in tem and abs(e['x'] + dx - f['x']) <= n['casas'] + 1 and not (S.get('var') and G.algum('luta.barra', S, f, e['x'] + dx)): x0 = f['x']; f['x'] = e['x'] + dx; L.diz(S, f"    {f['nome']} cai do outro lado (casa {f['x']})"); L._pisou(S, f, x0, f['nome'])      # (variedade)
    else: L.diz(S, '    não há onde cair do outro lado: bate dali mesmo')
    _golpeia(S, f, k, _sem(n, 'casas'), [e])


@_pede('duas_na_corda')
def _pede_duas(S, f, n, als, casa, como):
    """até a Firmada cada flecha vai num homem (o `vale_para` do degrau): pede dois alvos diferentes. Na Plena as duas podem ir no mesmo"""
    if n.get('vale_para') != 'dois alvos' or not als: return None
    if len(als) >= 2: return 'cada flecha vai num homem: são dois alvos diferentes' if als[0] is als[1] else None
    o = min((e for e in L.inimigos(S, f) if e is not als[0]), key=lambda e: (L.dist(f, e), e['nome']), default=None)
    return f"cada flecha vai num homem: diga os dois (`em {als[0]['nome']} e {o['nome']}`)" if o else 'cada flecha vai num homem, e só há um de pé (as duas no mesmo, só na Plena)'


@_pede('salto_da_vara')
def _pede_salto(S, f, n, als, casa, como):
    pc = f['partes'].get('pernas')
    if pc and pc.get('material') == 'placa' and L.inteiro(S, pc['item']) and not f.get('bicho'): return 'de armadura pesada (placa) nas pernas, não sai do chão'      # (o preço escrito: "com armadura pesada nas pernas, não sai do chão")
    return 'não pode sair do lugar' if L._nao_anda(S, f) else LONGE if als and L.dist(f, als[0]) > n['casas'] else None


@_faz('refrao')
def _refrao(S, f, k, n, quando, alvo=None, **x):
    """repete o feitiço do turno passado, mais barato e mais certo"""
    import magia
    fk = f['uni_feitico'][0]; _anuncia(S, f, k, [alvo] if alvo else [], f' (de novo, {magia.nome(fk)})'); f['uni_refrao'] = n['mana_menos']; f['uni_conj'] = n['conjuracao']
    try: magia.lanca(S, f, fk, alvo=alvo['nome'] if alvo else None, casa=alvo['x'] if alvo and TM.FEITICOS[fk]['tipo'] == 'area' else None)
    finally: f.pop('uni_refrao', None); f.pop('uni_conj', None)


@_pede('refrao')
def _pede_refrao(S, f, n, als, casa, como):
    u = f.get('uni_feitico')
    if not u or u[1] < f['turnos_n'] - 1: return 'não lançou feitiço no turno passado'
    g = T.FEITICOS[u[0]]['grau']
    if g > n['grau_max']: return f"só repete feitiço até o grau {n['grau_max']}"
    if max(1, T.FEITICOS[u[0]]['mana'] - n['mana_menos']) > (f.get('mana') or 0): return 'falta Mana'
    if als and L.dist(f, als[0]) > 8: return LONGE
    return None


@_faz('quem_tocar_nele')
def _vigia(S, f, k, n, quando, alvo=None, **x):
    """segue com o arco cada mão que se levanta contra o escolhido (_ampara): a flecha sai antes do golpe"""
    g = alvo or f; _anuncia(S, f, k, [g]); f['uni_vigia'] = [g['nome'], n['golpes'], f['turnos_n'] + (n['turnos'] - 1), n['golpe_livre'], n['acerto_alvo']]; f['resguardo'] = True


@_faz('meia_volta')
def _gira(S, f, k, n, quando, de=None, w=None, livre=False, **x):
    """o golpe passou no vazio: ele já está do outro lado, e o golpe que lhe devolve entra melhor"""
    if quando != 'erraram_em_mim' or livre or w['distancia'] or not _colado(f, de) or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); _anuncia(S, f, k, [de]); _poe(S, f, k, f, n['turnos'] + 1, dict(defesa=n['defesa_contra']), contra=de['nome']); _prox(S, f, k, dict(acerto=n['acerto_depois']), de['nome'], 1, n['turnos'] + 1); L.diz(S, f"    Defesa +{n['defesa_contra']} contra {de['nome']}, e +{n['acerto_depois']} no próximo golpe nele"); _remate(S, f, de, k, 0, None, None, None)


@_faz('cancela')
def _cancela(S, f, k, n, quando, quem=None, de=None, **x):
    """atravessa o pau: quem vinha para o corpo dele (ou de um dos seus colados) para, volta e pode cair"""
    if quando != 'inimigo_chega' or f['chao'] or _mao_nao(S, f, ('haste',), L.arma_de(S, f)): return None
    pago = f.get('uni_cancelou') == [S['r'], 1] and n['alvos'] > 1
    if not pago and _pode(S, f, k, n): return None
    vem = L.dist(f, quem) <= 1 or n['vale_para'] != 'ele' and any(_colado(o, quem) and _colado(o, f) for o in L.de_pe(S, f['lado']) if o is not f)
    if not vem or L._no_ar(S, quem): return None
    if not pago: _gasta(S, f, k, n)
    f['uni_cancelou'] = [S['r'], 0 if pago else 1]; _anuncia(S, f, k, [quem]); _no_alvo(S, f, quem, k, _sem(n, 'casas')); _remate(S, f, quem, k, 0, None, None, None); return bool(n['para'])


# ---------- o que segura parte do golpe (dito antes de o PV sair: _leva) e o que faz depois ----------
@_faz('amanha_eu_pago', 'baque_de_volta', 'forro_de_carne', 'casaco_vazio')
def _aguenta(S, f, k, n, quando, **x):
    """`casaco` e `amanha` se armam pela ordem; o resto dispara sozinho. O que tiram do golpe sai no _leva, com o que o golpe deixa em quem bateu"""
    if quando == 'ordem': f.setdefault('uni_arma', {})[k] = SEMPRE; L.diz(S, f"  {f['nome']}: {_nm(k).upper()} (armada)"); return 0
    if quando != 'leva': return None
    _gasta(S, f, k, n); L.diz(S, f"    {_nm(k)}: {f['nome']} leva {round(100 * n['reduz'])}% a menos")
    if 'paga_depois' in n: f['uni_fiado'] = f.get('uni_fiado', 0) + x['d'] * n['reduz'] * n['paga_depois']; L.diz(S, '    o resto fica por conta: cobra-se quando a luta acabar')
    if 'durabilidade' in n: pc = f['partes'].get('tronco'); L._gasta_armadura(S, f, pc['nome'], pc['item'], -n['durabilidade']) if pc else None
    if 'derruba' in n: f['_uni_volta'] = [k, dict(derruba=n['derruba'])]
    if 'casas' in n: f['_uni_sai'] = [n['casas'], n.get('acerto') or 0]; f['uni_arma'].pop(k, None)
    return n['reduz']


def _roupa_no_tronco(S, f): pc = f['partes'].get('tronco'); return bool(pc) and L.inteiro(S, pc['item'])


@_pede('casaco_vazio')
def _pede_casaco(S, f, n, als, casa, como): return None if _roupa_no_tronco(S, f) else 'sem nada inteiro no tronco, não há o que largar'      # (o texto: "Sem nada no tronco, não há o que largar"; e é a roupa que paga a durabilidade)


@_pede('emplastro_mascado')
def _pede_emplastro(S, f, n, als, casa, como):
    """o limite escrito ("1 por pessoa por dia; na luta, no máximo 2 ao todo"): os dois da luta vão em duas pessoas; a mesma não leva o segundo da mesma mão (o _seus marca quem levou)"""
    g = als[0] if als else f; return f"{g['nome']} já levou o emplastro nesta luta (é um por pessoa)" if f['nome'] in (g.get('uni_emplastro') or ()) else None


# ---------- AS DE FUNÇÃO PRÓPRIA: as altas ----------
def _anel(S, f, e): return [o for o in L.inimigos(S, f) if o is not e and _colado(o, f)]


@_faz('pele_brasa')
def _brasa(S, f, k, n, quando, de=None, w=None, **x):
    """a ferida grave fecha no calor da pele e vira leve (pele_grave); aqui, quem a abriu leva o troco"""
    if quando in ('grave', 'leve'):
        if f.get('acesa') != 'sanha' or f.get('sanha', 0) < n['sanha_min'] or _pode(S, f, k, n): return False
        _gasta(S, f, k, n); f['sanha'] = max(0, f['sanha'] - n['sanha_gasta']); f['uni_brasa'] = 1; _poe(S, f, k, f, n['sem_deslocar'] + 1, dict(sem_deslocar=1)); L.diz(S, f"    {_nm(k).upper()}: a ferida{' grave' if quando == 'grave' else ''} de {f['nome']} fecha no calor da pele{' (fica leve)' if quando == 'grave' and n['grave_vira_leve'] else ''}, e nada o derruba"); return True
    if quando == 'levei_golpe' and f.pop('uni_brasa', None) and n['golpe_livre'] and de['estado'] == 'pe' and L.dist(f, de) <= max(1, L.arma_de(S, f)['alcance']): _bate(S, f, de, k, {}, n['golpe_livre'], _nm(k))
    return None


@_faz('golpe_rito')
def _rito(S, f, k, n, quando, alvo=None, dano=0, livre=False, w=None, **x):
    """viu o golpe entrar, e só então solta a centelha: o alvo fica exposto, e da Firmada em diante leva mais um dado"""
    if quando == 'ordem': f.get('unica_cala', {}).pop(k, None); L.diz(S, f"  {f['nome']}: {_nm(k).upper()} (armado: o que acertar solta a centelha)"); return 0
    if quando != 'acertei' or livre or alvo['estado'] != 'pe' or dano <= 0 or alvo.get('exposto', -1) > S['r'] or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); dur = n['exposto'] if n['exposto'] > 1 and not f.get('uni_rito') else 1; f['uni_rito'] = f.get('uni_rito') or n['exposto'] > 1; _anuncia(S, f, k, [alvo])
    if n.get('dado'): _joga(S, f, alvo, n['dado'], k)
    if alvo['estado'] == 'pe': L._prazo(S, alvo, 'exposto', dur); L.diz(S, f"    {alvo['nome']} fica exposto"); _remate(S, f, alvo, k, dano, w, None, None)
    return None


@_faz('passo_raio')
def _raio_anda(S, f, k, n, quando, alvo=None, casa=None, **x):
    """está aqui e está lá, sem golpe livre; na Plena, por dentro da linha, e o próximo golpe entra melhor"""
    ate = casa if casa is not None else alvo['x'] - (1 if alvo['x'] > f['x'] else -1) * (max(1, L.arma_de(S, f)['alcance']) if not L.arma_de(S, f)['distancia'] else 1); dx = 1 if ate > f['x'] else -1; _anuncia(S, f, k); q = min(n['anda'], abs(ate - f['x']))
    m = _anda_livre(S, f, dx, q, bool(n['atravessa'])); L.diz(S, f"    {f['nome']} anda {m} casa{_s(m)} (casa {f['x']}), sem golpe livre")
    if n['acerto']: _prox(S, f, k, dict(acerto=n['acerto']), None, 1, 1)


@_pede('passo_raio')
def _pede_raio(S, f, n, als, casa, como): return 'para onde? (`ate casa N`, ou `ate ALVO`)' if casa is None and not als else 'não pode sair do lugar' if L._nao_anda(S, f) or f['chao'] else 'já está lá' if (casa if casa is not None else als[0]['x']) == f['x'] or als and _colado(f, als[0]) else None


@_faz('troco')
def _troco(S, f, k, n, quando, alvo=None, como=None, **x):
    """`junta`: bate mais frouxo e guarda no corpo cada golpe que levar; a solta gasta o que guardou"""
    if como == 'junta': _anuncia(S, f, k, [], (f" (junta: {n['acerto']} no acerto)" if n['acerto'] else ' (junta)').replace('-', '−')); _poe(S, f, k, f, 2, dict(acerto=n['acerto'])); f['uni_troco0'] = f.get('uni_troco0', len(f.get('uni_levou') or ())); return 0
    q = _guardou(f, n); _anuncia(S, f, k, [alvo], f' ({q} golpe{_s(q)} guardado{_s(q)})'); f['uni_troco0'] = len(f.get('uni_levou') or ()); _tira(f, k)
    if n['cansaco'] and q < n['guarda']: f['cansa_mais'] = max(0, f.get('cansa_mais', 0) - n['cansaco'])      # (a equipe, veio) o cansaço já saiu no _gasta, e é só da conta cheia: ela pagava em dobro, e a pela metade pagava também
    L.diz(S, f"    {n['conta']}: {q}"); m = dict(folego_custa=n.get('folego_custa') or 0, vezes=_por_conta({x: n[x] for x in ('dano_por_conta', 'dano_teto')}, q)['dano'], **({'atordoa': n['atordoa']} if n['atordoa'] and q >= n['guarda'] else {}))      # (a equipe, catálogo) o golpe raro que vale vezes: no grupo da TÉCNICA, o que passa de +40% se perdia
    _golpeia(S, f, k, m, [alvo]); w = L.arma_de(S, f); g = next((e for e in L.inimigos(S, f) if e is not alvo and L.dist(f, e) <= max(1, w['alcance'])), None) if n['golpes'] > 1 and not w['distancia'] else None
    if g and f['estado'] == 'pe' and not S['fim']: L.diz(S, f"    e o mesmo braço pega {g['nome']}"); _golpeia(S, f, k, dict(vezes=m['vezes']), [g])      # (a equipe, catálogo) na Plena, o segundo homem ao alcance (a cabeça que ele sacode é a do alvo)
    return 0


def _guardou(f, n): return min(n['guarda'], len(f.get('uni_levou') or ()) - f.get('uni_troco0', 0))


@_pede('troco')
def _pede_troco(S, f, n, als, casa, como): return None if como == 'junta' else 'ainda não levou golpe nenhum para devolver' if not _guardou(f, n) else 'em quem?' if not als else None


PARENTE = {'presa': 'sangra', 'garra': 'sangra', 'chifre': 'afasta', 'casco': 'afasta', 'cauda': 'atordoa', 'ferrao': 'amolece', 'bico': 'sangra', 'tromba': 'afasta'}      # o que a fera batia → o que a arma dele põe
@_faz('parentela')
def _parentela(S, f, k, n, quando, **x):
    """veste o bicho: a arma dele bate como a fera batia, e de vestir ele fica mais firme"""
    esp = next((u for u in (f.get('parente'), (f.get('classe') or {}).get('alvo')) if u), None); w = next(iter((TB.ESPECIES.get(esp) or {}).get('armas') or ()), None); nome_ = U.sem_acento(str((w or {}).get('nome') if isinstance(w, dict) else w or 'garra')); q = next((v for a, v in PARENTE.items() if a in nome_), 'sangra'); _anuncia(S, f, k, [], f' ({esp or "a fera que ele veste"})')
    c = dict(golpe={q: n[q]}, resist=n['resist'], coragem=n['coragem'] + n['pavor_dois_dados']); _poe(S, f, k, f, n['turnos'], c); L.diz(S, f"    por {n['turnos']} turnos a arma dele {dict(sangra='abre sangue', afasta='empurra', atordoa='sacode a cabeça', amolece='amolece')[q]}; resistência e coragem +{n['resist']}")


@_pede('parentela')
def _pede_parente(S, f, n, als, casa, como): return f"pede {n['pecas_min']} peças da fera no corpo" if isinstance(f.get('pecas_fera'), int) and f['pecas_fera'] < n['pecas_min'] else None


@_faz('chamar_fera')
def _chama_fera(S, f, k, n, quando, como=None, **x):
    """assobia, e um bicho do ermo do laço vem lutar ao lado (magia.chama), ferido da caça"""
    import magia
    _anuncia(S, f, k)
    for _ in range(n['alvos']): magia.chama(S, f, n['categoria_teto'], n['pv_de'])


@_faz('toma_ferro')
def _toma(S, f, k, n, quando, alvo=None, **x):
    """joga a arma na mão do aliado, e ele bate na hora com ela; sozinho, joga no inimigo, e tira a reação dele"""
    _anuncia(S, f, k, [alvo])
    if alvo['lado'] != f['lado']:
        _agora(f, k, dict(acerto=n['acerto'], sem_reacao=n['sem_reacao'], dano=0.5)); L.golpe(S, f, alvo, dict(L.arma_de(S, f), alcance=n['casas'], haste=False), livre='o ferro jogado'); f.pop('uni_agora', None); return 0
    gs = [alvo] + [g for g in _perto(S, f, n, f['lado']) if g not in (f, alvo)][:n['alvos'] - 1]
    for g in gs:
        w = L.arma_de(S, g); al = [e for e, p in L.alvos(S, g, w, cerco=False)]; e = min(al, key=lambda e: e['pv'] / e['pvmax'], default=None)
        if e: g['sem_arma'] = False; _bate(S, g, e, k, dict(acerto=n['acerto']), n['golpe_livre'], _nm(k))
        else: L.diz(S, f"    {g['nome']} não alcança ninguém com ela")
    return 0


@_faz('eco')
def _eco(S, f, k, n, quando, alvo=None, como=None, dano=0, w=None, **x):
    """o que o feriu fundo ele aprende (levei_golpe, ou o feitiço), e devolve um degrau abaixo, pelo dobro do preço"""
    if quando != 'ordem':
        if dano >= f['pvmax'] * n['corte_pv']: g = f.setdefault('uni_eco', []); g.append([round(dano / f['pvmax'], 3), (x.get('de') or {}).get('nome')]); f['uni_eco'] = sorted(g, reverse=True)[:n['guarda']]; L.diz(S, f"    {_nm(k)}: a cicatriz de {f['nome']} guarda este golpe")
        return None
    c = f['uni_eco'].pop(0); m = 1 - 0.15 * n['degrau_menos']; _anuncia(S, f, k, [alvo], f' (o golpe de {c[1]})' if c[1] else ''); f['fol'] -= min(f['fol'], n['preco_vezes'] - 1); d = _medio(S, f, alvo)
    _lanca_eco(S, f, k, alvo, min(1.4, max(0.6, c[0] * f['pvmax'] / max(1, d) * m)), n['acerto'])


def _lanca_eco(S, f, k, e, q, ac=0): _bate(S, f, e, k, dict(acerto=ac, **(dict(dano=q) if q > 1 else {})), min(1, q), _nm(k)) if L.dist(f, e) <= max(1, L.arma_de(S, f)['alcance']) else _raio(S, f, e, q, k)


@_pede('eco')
def _pede_eco(S, f, n, als, casa, como): return None if f.get('uni_eco') else f"nada o feriu fundo ainda nesta luta (um golpe de {round(100 * n['corte_pv'])}% do PV)"


@_faz('nome_temido')
def _temido(S, f, k, n, quando, **x):
    """o nome chega antes: quem o vê testa a coragem quando a luta começa"""
    if quando != 'luta_comeca' or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); _anuncia(S, f, k); [(_medo(S, f, e, k, n['medo']), e.update(reac=0) if n['sem_reacao'] and (e['abalado'] or e.get('acuado')) else None) for e in L.inimigos(S, f)]; return None


@_faz('firmeza_mestre')
def _firme_mestre(S, f, k, n, quando, quem=None, t=0, cd=0, **x):
    """a resistência e a coragem do mestre (fixo); da Firmada em diante, o susto ou a carga que o pegaria se rola de novo"""
    if quando in ('coragem', 'resist'): return n['coragem'] if quando == 'coragem' else n['resist']
    if not (quando == 'carga' or quando == 'falhou_a_coragem' and quem is f) or not n['rola_de_novo'] or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); _poe(S, f, k + ':pe', f, 1, dict(sem_recuo=1))      # (quem finca o pé, fica)
    if quando == 'carga': return not _testa(S, f, n['teste'], n['cd'], _nm(k))
    return _de_novo(S, f, k, cd)


def _de_novo(S, g, k, cd, mais=0):
    """o susto rola de novo (uma vez só). True: agora aguentou"""
    t = sum(L.d20x()) + sum(L.d20x()) + L.d4_de(g, 'Vontade') + g['vontade_b'] + g.get('coragem', 0) + L.da_mao(S, g, 'coragem') + L._fixo(S, g, 'coragem') + mais; ok = t >= cd; L.diz(S, f"    {_nm(k)}: {g['nome']} testa a coragem de novo, {t} contra {cd}: {'aguenta' if ok else 'não adianta'}"); return True if ok else None


@_faz('morte_solta')
def _solta_morte(S, f, k, n, quando, dano=0, **x):
    """cai, e a morte o solta: rola melhor o dado dela e, estável, levanta no fim da rodada; quem o derrubou vê (na Plena, na hora)"""
    if quando != 'eu_cai' or _pode(S, f, k, n): return None
    unica.luta_gasta(S, f, _ch(f, k), n); f['uni_morte'] = max(f.get('uni_morte', 0), n['morte_mais']); f['uni_volta'] = [k, n['levanta_pct'], n.get('medo') or 0, f.get('agressor'), n['golpe_livre']]; return None


def _volta_da_morte(S, f):
    """(fim da rodada) o que a morte soltou levanta"""
    k, q, cd, quem, gl = f['uni_volta']
    if f['estado'] != 'caido':
        if f['estado'] != 'pe': f.pop('uni_volta', None)
        return
    if f['morte'][0] < 1 or f['morte'][1] >= 3: return      # ainda rola a morte
    f.pop('uni_volta'); _levanta(S, f, q, _nm(k)); e = L.por_nome(S, quem or '')
    if gl:                          # levanta batendo: em quem o derrubou, se ainda o alcança; senão, no que está em cima dele
        al = [x for x, _ in L.alvos(S, f, L.arma_de(S, f), cerco=False)]; g = e if e in al else al[0] if al else None
        if g: _bate(S, f, g, k, {}, gl, 'levanta batendo')
    if cd and e and e['estado'] == 'pe': e['medo_fontes'][f"{k}:{f['nome']}"] = cd


def _levanta(S, g, q, porque):
    """o caído volta à luta com q do PV máximo"""
    g.update(estado='pe', pv=max(1, int(g['pvmax'] * q)), chao=False, morte=[0, 0], atordoado=0, perde_turno=False); g['pv_visto'] = g['pv']; L.diz(S, f"  {porque}: {g['nome']} se levanta ({g['pv']}/{g['pvmax']})")


def _vigia_caido(S, c):
    """(o Guarda do Caído) uma rodada inteira sem que ninguém chegue nele, e na Plena ele se levanta"""
    dono, q, pct, r = c['uni_vigia_caido']; d = L.por_nome(S, dono)
    if c['estado'] != 'caido' or not d or d['estado'] != 'pe' or L.dist(d, c) > (_n(d, 'guarda_do_caido') or dict(casas=1))['casas']:
        c.pop('uni_vigia_caido'); c.pop('uni_morte', None)
        if d: d.pop('uni_caido', None); (d.get('uni_arma') or {}).pop('guarda_do_caido', None)
    elif pct and S['r'] > r and c['morte'][1] < 3 and not any(_colado(e, c) for e in L.inimigos(S, d)): c.pop('uni_vigia_caido'); d.pop('uni_caido', None); _levanta(S, c, pct, _nm('guarda_do_caido'))


@_faz('medo_para')
def _para_medo(S, f, k, n, quando, quem=None, cd=0, **x):
    """o medo entra e para na porta: ele fica no máximo abalado; da Firmada em diante, quem o assustou testa também"""
    if quando == 'coragem': return n['coragem']
    if quando != 'falhou_a_coragem' or quem is not f or f['fol'] < n['folego_custa']: return None
    f['fol'] -= n['folego_custa']; f['abalado'] = n['medo_ate'] == 'abalado'; f['acuado'] = False; L.diz(S, f"    {_nm(k).upper()}: o medo para na porta de {f['nome']} (abalado, e não mais que isso)")
    _fundo(S, f, k)      # (a equipe, veio)
    if n.get('medo') and n.get('usos') and not _pode(S, f, k, n):
        unica.luta_gasta(S, f, _ch(f, k), n, sem=('folego_custa',)); es = sorted(L.inimigos(S, f), key=lambda e: L.dist(e, f))[:n['alvos']]; [_medo(S, f, e, k, n['medo']) for e in es]
    return True


@_faz('cabeca_parede')
def _cabeca(S, f, k, n, quando, e=None, M=None, **x):
    """ergue o troféu: os vivos daquela espécie testam a coragem; contra ela, os golpes dele entram melhor (NO_GOLPE), ele a lê, e ela o conhece pelo cheiro. O troféu novo se guarda no fim da luta (volta)"""
    if quando == 'golpe': M['ac'] += n['acerto'] if _pendurou(S, f, e) else 0; return None
    if quando == 'defesa': return n['defesa_contra'] if e and _pendurou(S, f, e) else 0
    if quando == 'pendura': return n['pecas']
    if quando == 'luta_comeca':
        for e in {e.get('bicho') or e.get('povo') or e['nome']: e for e in L.inimigos(S, f) if _pendurou(S, f, e)}.values(): L.diz(S, f"  {f['nome']} já pendurou um destes, e lê {n['le']}: {e['nome']}, grau {(TB.ESPECIES.get(e.get('bicho')) or {}).get('grau', '?')}: {', '.join(e.get('tracos') or ()) or 'nenhum traço'}")
        return None
    _anuncia(S, f, k); es = [e for e in L.inimigos(S, f) if _pendurou(S, f, e)]
    for e in es: _medo(S, f, e, k, n['medo'])
    L.diz(S, f"    {', '.join(e['nome'] for e in es)} vê{'em' if len(es) > 1 else ''} o que sobrou dos seus")


def _pendurou(S, f, e): t = f.get('trofeus'); return bool(e.get('bicho') or e.get('povo')) and (e.get('bicho') in t or e.get('povo') in t if t else _bicho(e))      # (quem não tem lista de caça na ficha: a gente do banco)
@_pede('cabeca_parede')
def _pede_cabeca(S, f, n, als, casa, como): return None if any(_pendurou(S, f, e) for e in L.inimigos(S, f)) else 'não há aqui espécie que ele já pendurou'


@_faz('escudo_alto')
def _escudo_alto(S, f, k, n, quando, **x):
    """o escudo entra no caminho do tiro, do sopro e da área que vem nele ou em quem está colado: o que chega, chega menor (_leva e feitico, que dizem quanto)"""
    if quando == 'leva' and f.get('escudo') and not f['chao'] and not _pode(S, f, k, n) and abs(x['g']['x'] - f['x']) <= n['casas']: _gasta(S, f, k, n); L.diz(S, f"    {_nm(k)}: {f['nome']} põe o escudo no caminho (−{round(100 * n['reduz'])}%)"); return n['reduz']
    return None


@_faz('escama_solta')
def _escama(S, f, k, n, quando, alvo=None, **x):
    """olha um turno e acha o lugar que não é armadura; o próximo golpe entra ali (na Plena, olha e bate no mesmo turno)"""
    m = dict(quebra=n['quebra'], vezes=n['vezes']); _anuncia(S, f, k, [alvo], ': procura a escama solta' if n['espera'] else '')
    if n['espera']: _prox(S, f, k, m, alvo['nome'], 1, None); f['resguardo'] = True
    else: _golpeia(S, f, k, dict(m, folego_custa=n['folego_custa']), [alvo])


@_faz('ja_vi_maior', 'golpe_serra')
def _ja_vi(S, f, k, n, quando, quem=None, cd=0, **x):
    """o susto dos seus se rola de novo, e fica o melhor"""
    if quando != 'falhou_a_coragem' or L.dist(f, quem) > n['casas'] or not n['rola_de_novo'] or _pode(S, f, k, n) or f['fol'] < n.get('folego_cada', 0): return None
    _gasta(S, f, k, n); f['fol'] -= n.get('folego_cada', 0); return _de_novo(S, quem, k, cd, n.get('coragem', 0))


@_faz('golpe_ponte')
def _ponte(S, f, k, n, quando, quem=None, de=None, **x):
    """três turnos na ponte: quanto mais colam nele, mais Defesa; quem tenta passar leva o golpe livre"""
    if quando == 'ordem': _anuncia(S, f, k); _poe(S, f, k, f, n['turnos'], dict(defesa_por_colado=n['defesa_por_conta'], defesa_teto=n['defesa_teto'], ponte=1, homens=2)); L.diz(S, f"    Defesa +{n['defesa_por_conta']} por {n['conta']} (até +{n['defesa_teto']}), e quem passar por ele leva um golpe livre ({n['turnos']} turnos)"); return 0
    return _passa_ponte(S, f, n, quem, de) if quando == 'inimigo_chega' and _st(S, f, 'ponte') else None


def _passa_ponte(S, f, n, e, de):
    """e veio para a frente e entrou no alcance de quem segura a ponte, ou passou por ele: um golpe livre em cada um, por rodada → True: para ali"""
    a = max(1, L.arma_de(S, f)['alcance'])
    if L.arma_de(S, f)['distancia'] or f['chao'] or L.dist(f, e) > a or abs(de - f['x']) <= a and (e['x'] - f['x']) * (de - f['x']) > 0 or e.get('uni_ponte') == S['r']: return None
    e['uni_ponte'] = S['r']; r = _bate(S, f, e, 'golpe_ponte', {}, n['golpe_livre'], _nm('golpe_ponte')); return bool(n.get('para') and r and r.get('acertou')) or None


@_faz('golpe_torneio')
def _torneio(S, f, k, n, quando, e=None, M=None, **x):
    """a rodada vira: contra o mesmo homem, sem mais ninguém colado, ele já sabe; a conta sobe"""
    if quando == 'golpe' and n.get('critico_em') and f.get('uni_topo') == e['nome']: M['crit'] = min(M['crit'] or 20, n['critico_em'])
    if quando != 'rodada_vira': return None
    e = next((x for x in L.inimigos(S, f) if x['nome'] == f.get('uni_homem')), None); so = [x for x in L.inimigos(S, f) if _colado(x, f)]
    if e and so == [e] and n.get('folego_custa') and not f.get('uni_rodadas'):      # (a equipe, veio) esta não tem preço, e a FUNDA tem: paga-se cada vez que a conta começa
        if _pode(S, f, k, n): return None
        _gasta(S, f, k, n)
    if e and so == [e]: f['uni_rodadas'] = min(f.get('uni_rodadas', 0) + n['acerto_por_conta'], n['acerto_teto']); _poe(S, f, k, f, 1, dict(acerto=f['uni_rodadas'], defesa=f['uni_rodadas'] // n['acerto_por_conta'] * n['defesa_por_conta'], riposta_livre=1 - n['reacao']), contra=e['nome']); L.diz(S, f"  {_nm(k)}: {f['nome']} já sabe como {e['nome']} luta (+{f['uni_rodadas']} no acerto e +{f['uni_rodadas'] // n['acerto_por_conta'] * n['defesa_por_conta']} na Defesa contra ele, {n['conta']})") if f['uni_rodadas'] < n['acerto_teto'] or f.get('uni_topo') != e['nome'] else None; f['uni_topo'] = e['nome'] if f['uni_rodadas'] >= n['acerto_teto'] else None
    else: f['uni_rodadas'] = 0; f['uni_homem'] = so[0]['nome'] if len(so) == 1 else None
    return None


@_faz('golpe_cerco')
def _cerco(S, f, k, n, quando, **x):
    """baixa o ombro e atravessa a linha até o outro lado, sem golpe livre"""
    _anuncia(S, f, k); dx = L.frente(f); es = [e for e in L.inimigos(S, f) if 0 <= (e['x'] - f['x']) * dx <= n['anda']]; fim = max([(e['x'] - f['x']) * dx for e in es] or [0]) + 1; x0 = f['x']; junto = [g for g in L.de_pe(S, f['lado']) if g is not f and _colado(g, f)][:n['leva_aliado']]
    m = _anda_livre(S, f, dx, min(n['anda'], fim), bool(n['atravessa'])); L.diz(S, f"    {f['nome']} atravessa {m} casa{_s(m)} (casa {f['x']})")
    for g in junto: x0 = g['x']; g['x'] = f['x'] - dx; L.diz(S, f"    {g['nome']} passa atrás dele"); L._pisou(S, g, x0, g['nome'])      # (variedade)
    for e in es:
        if e['estado'] == 'pe' and abs(e['x'] - x0) <= m: _no_alvo(S, f, e, k, {a: n[a] for a in ('afasta', 'derruba') if a in n})


@_pede('golpe_cerco')
def _pede_cerco(S, f, n, als, casa, como): return 'não pode sair do lugar' if L._nao_anda(S, f) else None if any(0 <= (e['x'] - f['x']) * L.frente(f) < n['anda'] for e in L.inimigos(S, f)) else f"não há linha inimiga a menos de {n['anda']} casas à frente"


@_faz('golpe_orcs')
def _orcs(S, f, k, n, quando, quem=None, como=None, **x):
    """quem lhe dá as costas leva o golpe inteiro; na Plena, ele corre para alcançar"""
    if quando == 'luta_comeca': [_medo(S, f, e, k, n['medo']) for e in L.inimigos(S, f) if _orc(e)]; return None
    if quando != 'inimigo_recua' or _pode(S, f, k, n) or f['chao'] or L.arma_de(S, f)['distancia']: return None
    a = max(1, L.arma_de(S, f)['alcance']); d = L.dist(f, quem)
    if d > a:
        if not n['anda'] or d - a > n['anda']: return None
        _anda_livre(S, f, 1 if quem['x'] > f['x'] else -1, d - a)
        if L.dist(f, quem) > a: return None
    _gasta(S, f, k, n); _anuncia(S, f, k, [quem]); _bate(S, f, quem, k, dict(acerto=n['acerto']), n['golpe_livre'], _nm(k), foge=True)
    if n['vale_para'] and n.get('medo') and quem['estado'] == 'pe' and _orc(quem): _medo(S, f, quem, k, n['medo'])
    return quem['estado'] != 'pe' or None


def _orc(e): return 'orc' in (e.get('povo'), e.get('povo_p'), e.get('bicho')) or 'orc' in U.sem_acento(e['nome']).split()


@_faz('licao_virada')
def _licao(S, f, k, n, quando, de=None, w=None, livre=False, alvo=None, **x):
    """o inimigo solta uma técnica (o golpe de uma Arte, de uma única, o declarado): os dois rolam o acerto; se ele vence, ela não sai, e ele responde"""
    if quando != 'inimigo_golpeia' or alvo is not f or livre or w['distancia'] or not (de.get('_uni_tec') or de.get('arte_agora') or de.get('declarada') or de.get('_arte')) or L.dist(f, de) > max(1, L.arma_de(S, f)['alcance']) or _pode(S, f, k, n) or _por_outro(S, f, k, de): return None
    _gasta(S, f, k, n); a = L.jogada(L.arma_de(S, f)['acerto'] + L._fixo(S, f, 'acerto', L.arma_de(S, f), de) + n['soma'])['total']; b = L.jogada(w['acerto'] + L._fixo(S, de, 'acerto', w, f))['total']; ok = a > b; L.diz(S, f"  {f['nome']}: {_nm(k).upper()}: conhece essa técnica ({L._n(a)} contra {L._n(b)}): {'não sai' if ok else 'sai assim mesmo'}")
    if not ok or not n['anula']: return None
    m = de['_uni_tec'][1] if n['devolve'] and de.get('_uni_tec') else {}; de['_uni_tec'] = None; _bate(S, f, de, k, {a_: b_ for a_, b_ in m.items() if a_ in ('dano', 'acerto', 'quebra', 'sangra', 'derruba', 'atordoa', 'queima')}, n['golpe_livre'], _nm(k)); return dict(nega=True)


@_faz('quantos_faltam')
def _quantos(S, f, k, n, quando, quem=None, **x):
    """cada um dos seus que cai pesa no braço dele; cada um que ele derruba lhe devolve fôlego; o último de pé vale mais"""
    if quando == 'derrubei': f['fol'] = min(f['folmax'], f['fol'] + n['folego']); L.diz(S, f"    {_nm(k)}: {f['nome']} toma {n['folego']} de fôlego"); return None
    if quando != 'aliado_caiu' or quem is f: return None
    q = min(n['guarda'], sum(1 for g in S['L'] if g['lado'] == f['lado'] and g is not f and g['estado'] in ('caido', 'morto'))); so = not any(g is not f for g in L.de_pe(S, f['lado'])); q = min(n['guarda'] + 1, q + (n['sozinho_vale'] if so else 0))
    _poe(S, f, k, f, None, dict(acerto=q * n['acerto_por_conta'], dano=round(q * n['dano_por_conta'], 4))); L.diz(S, f"    {_nm(k).upper()}: {f['nome']} conta ({n['conta']}): +{q * n['acerto_por_conta']} no acerto, +{round(100 * q * n['dano_por_conta'])}% de dano")
    if not f.get('uni_contou'): f['uni_contou'] = True; f['cansa_mais'] = f.get('cansa_mais', 0) + n['cansaco']
    _fundo(S, f, k)      # (a equipe, veio)
    if so and n['acoes_mais'] and not f.get('uni_so'): f['uni_so'] = True; f['uni_menos'] = f.get('uni_menos', 0) - n['acoes_mais']
    return None


@_faz('cuspir_brasa')
def _cospe(S, f, k, n, quando, alvo=None, **x):
    """o fogo sai pela boca, em linha: não quer saber de armadura, só de amuleto; e queima um pouco quem o cospe"""
    dx = 1 if alvo['x'] > f['x'] or alvo['x'] == f['x'] and L.frente(f) > 0 else -1; es = [e for e in L.inimigos(S, f) if 0 <= (e['x'] - f['x']) * dx <= n['linha']]; _anuncia(S, f, k, es)
    for e in es:
        _joga(S, f, e, n['dado'], k, 1, True)
        if e['estado'] == 'pe': _no_alvo(S, f, e, k, dict(queima=n['queima'])); _remate(S, f, e, k, 0, None, None, None)
    if n['fogo_nele'] and f['estado'] == 'pe': L._filete(S, f, max(1, int(f['pvmax'] * 0.02 * n['fogo_nele'])), 1, 'fogo', soma=True)


@_faz('mao_goela')
def _goela(S, f, k, n, quando, alvo=None, **x):
    """fecha os dedos: preso, sem voz, sem ar"""
    _anuncia(S, f, k, [alvo]); _no_alvo(S, f, alvo, k, dict(prende=n['prende'], silencia=n['silencia'], folego_tira=n['folego_tira'])); _remate(S, f, alvo, k, 0, None, None, None)
    if n['punho_vale']: _prox(S, f, k, dict(acerto=2, dano=1.2), alvo['nome'], 1, 2)


@_faz('apaga_luz')
def _apaga(S, f, k, n, quando, **x):
    """fecha a mão e a luz some: escuro para todos; para ele, metade da pena, ou nenhuma"""
    _anuncia(S, f, k); novo = 'escuro' not in S['tempo']
    if novo and n['escuro']: S['tempo'] = list(S['tempo']) + ['escuro']; S['uni_escuro'] = S['r'] + n['turnos']
    _poe(S, f, k, f, n['turnos'], dict(escuro_pena=1 - n['escuro_pena']))
    if n['costas']: _prox(S, f, k, dict(costas=1), None, 1, n['turnos'])


@_faz('minha_conta')
def _conta_minha(S, f, k, n, quando, quem=None, a=None, d=0, **x):
    """o golpe que derrubaria um dos seus: ele toma metade para si, e o próximo golpe do devedor nele cobra"""
    if quando != 'leva' or f is quem or d < min(quem['pv'], n['corte_pv'] * quem['pvmax']) or L.dist(f, quem) > n['casas'] or _pode(S, f, k, n) or f['pv'] <= d * n['divide'] * 1.2 and not f.get('controla') or _por_outro(S, f, k, quem): return None
    _gasta(S, f, k, n); q = int(d * n['divide']); L.diz(S, f"    {_nm(k).upper()}: {f['nome']} toma para si {round(100 * n['divide'])}% do golpe em {quem['nome']}"); _paga_pv(S, f, max(1, int(q * (1 - n.get('reduz', 0)))), f"    {f['nome']} leva"); _prox(S, quem, k, dict(acerto=n['acerto'], dano=n['dano']), a['nome'] if a else None, 1, 3, de=f['nome'])
    if n.get('golpe_livre') and a and a['estado'] == 'pe' and f['estado'] == 'pe' and any(q_[0] is a for q_ in L.alvos(S, f, L.arma_de(S, f), cerco=False)): _bate(S, f, a, k, {}, n['golpe_livre'], _nm(k))
    return d - q


def _minha_conta(S, a, e, d):
    for o in L.de_pe(S, e['lado']):
        n = _n(o, 'minha_conta') if o is not e and o.get('unicas') else None
        if n: r = _conta_minha(S, o, 'minha_conta', n, 'leva', quem=e, a=a, d=d); d = r if r is not None else d
        if n and d < e['pv']: break
    return d


@_faz('chao_devolve')
def _devolve(S, f, k, n, quando, de=None, w=None, **x):
    """derrubado ou empurrado, ele usa a queda: levanta batendo"""
    if quando != 'levei_golpe' or f['estado'] != 'pe' or not (f['chao'] or f.get('uni_x', f['x']) != f['x']) or _pode(S, f, k, n): f['uni_x'] = f['x']; return None
    f['uni_x'] = f['x']; perto = de['estado'] == 'pe' and L.dist(f, de) <= max(1, L.arma_de(S, f)['alcance'])
    if not perto and not f['chao']: return None
    _gasta(S, f, k, n); f['chao'] = not n['de_pe']; _anuncia(S, f, k, [de] if perto else []); L.diz(S, f"    {f['nome']} usa a queda e levanta")
    if perto: _bate(S, f, de, k, dict(derruba=n['derruba']) if n.get('derruba') else {}, min(1, n['golpe_livre']), _nm(k)) if n['golpe_livre'] <= 1 else _bate(S, f, de, k, dict(dano=n['golpe_livre'], derruba=n['derruba']), 1, _nm(k))
    return None


@_faz('venham_todos')
def _venham(S, f, k, n, quando, **x):
    """bate no peito e chama: quem falha na Vontade só pode bater nele"""
    _anuncia(S, f, k); q = 0
    for e in _perto(S, f, n, L.outro(f['lado'])):
        if _testa(S, e, n['teste'], n['cd'], _nm(k), k): _poe(S, e, k, f, n['turnos'], dict(so_bate=1)); q += 1
    _poe(S, f, k, f, n['turnos'], dict(defesa_por_colado=n['defesa_por_conta'], defesa_teto=n['defesa_teto'], reduz=n['reduz'], erra_vizinho=n['erra_vizinho'])); L.diz(S, f"    {q} só {'pode' if q == 1 else 'podem'} bater nele; Defesa +{n['defesa_por_conta']} por {n['conta']} (até +{n['defesa_teto']})")


@_faz('montar_bravo')
def _sobe(S, f, k, n, quando, alvo=None, **x):
    """sobe na fera: ela não o alcança bem, ele bate melhor, e a cada turno ela tenta jogá-lo longe"""
    _anuncia(S, f, k, [alvo]); x0 = f['x']; f['x'] = alvo['x']; f['uni_montado'] = [alvo['nome'], f['turnos_n'] + n['turnos'], n['cd'], n['pv_se_cai']]; _poe(S, f, k, f, n['turnos'], dict(acerto=n['acerto'], defesa=-n['acerto_alvo']), contra=alvo['nome']); L._pisou(S, f, x0, f['nome'])      # (variedade) x0, _pisou
    if n['manda']:
        v = next((o for o in L.inimigos(S, f) if o is not alvo and _colado(o, alvo)), None)
        if v: _bate(S, alvo, v, k, {}, 1, 'a fera montada')
    L.diz(S, f"    a cada turno a fera tenta jogá-lo longe ({n['teste']} contra {n['cd']})")


def _monta_segura(S, f):
    nm_, ate, cd, pv = f['uni_montado']; e = L.por_nome(S, nm_)
    if not e or e['estado'] != 'pe' or f['turnos_n'] >= ate: f.pop('uni_montado'); _tira(f, 'montar_bravo'); L.diz(S, f"  {f['nome']} desce de {nm_}"); return
    if not _testa(S, e, 'Força', cd, f"{nm_} tenta jogá-lo longe"): f.pop('uni_montado'); _tira(f, 'montar_bravo'); f['chao'] = True; _paga_pv(S, f, max(1, int(-pv * f['pvmax'])), f"{f['nome']} cai da fera")
    else: x0 = f['x']; f['x'] = e['x']; L.diz(S, f"    {f['nome']} segura-se em cima dela"); L._pisou(S, f, x0, '')      # (variedade) levado pela fera


@_faz('eu_jurei')
def _jurei(S, f, k, n, quando, como=None, **x):
    """diz em voz alta o que não vai fazer: enquanto cumpre, o corpo acredita; quebrou, fica exposto"""
    q = como if como in ('recuo', 'sangue') else 'QUEM'; e = L.por_nome(S, _quem(S, como)) if q == 'QUEM' else None; m = _com(n, **n['opcoes'][q]); _anuncia(S, f, k, [], f" ({'não recuar' if q == 'recuo' else 'não ferir caído nem rendido' if q == 'sangue' else e['nome'] + ' cai primeiro'})"); f['uni_jura'] = [q, e['nome'] if e else None, n['exposto_se_quebra'], n['dias_perde']]
    if q == 'recuo': _poe(S, f, k, f, None, dict(defesa=m['defesa'])); L.diz(S, f"    Defesa +{m['defesa']} enquanto não recuar")
    elif q == 'sangue': _aura(S, f, k, n['casas'], None, dict(coragem=m['coragem'] // 2)); _poe(S, f, k, f, None, dict(coragem=m['coragem'] - m['coragem'] // 2)); L.diz(S, f"    coragem +{m['coragem']}, e os seus a {n['casas']} casas, a metade")
    else: _poe(S, f, k, f, None, dict(dano=round(m['dano'] - 1, 4)), contra=e['nome']); L.diz(S, f"    +{round(100 * (m['dano'] - 1))}% de dano em {e['nome']}, e só bate nele")


def _quem(S, como): return next((e['nome'] for e in S['L'] if como and U.sem_acento(e['nome']) == U.sem_acento(como)), None)
@_pede('virote_guardado')
def _pede_virote(S, f, n, als, casa, como): return 'diga o que espera: `se avança`, `se lança`, `se recua` ou `se golpeia`' if como not in MOVES else None


@_pede('eu_jurei')
def _pede_jurei(S, f, n, als, casa, como):
    if f.get('uni_jura'): return 'já jurou nesta luta'
    if f.get('uni_perjuro'): return f"quebrou o que jurou: a palavra dele não vale por {f['uni_perjuro']} dias"
    if como in ('recuo', 'sangue'): return None
    e = L.por_nome(S, _quem(S, como) or ''); return None if e and e['estado'] == 'pe' and e['lado'] != f['lado'] else 'jura o quê? (`recuo`, `sangue`, ou o NOME de um inimigo de pé)'


def _quebra_palavra(S, f):
    """recuou: a jura de não recuar se quebra, e ele fica exposto"""
    j = f.get('uni_jura')
    if j and j[0] == 'recuo': f.pop('uni_jura'); _tira(f, 'eu_jurei'); L._prazo(S, f, 'exposto', j[2]); f['uni_perjuro'] = j[3]; f.setdefault('unica_cala', {})[_ch(f, 'eu_jurei')] = True; L.diz(S, f"  {f['nome']} recua: quebra o que jurou em voz alta, e fica exposto")
    u = _tem(f, 'jura_gravada')
    if u: _tira(f, 'jura_gravada'); L._prazo(S, f, 'exposto', u['c'].get('quebra', 1)); L.diz(S, f"  {f['nome']} recua: a {_nm('jura_gravada')} se apaga, e ele fica exposto")
    if _tem(f, 'linha_no_chao'): _tira(f, 'linha_no_chao'); S['uni_auras'] = [a for a in S.get('uni_auras') or [] if a['k'] != 'linha_no_chao' or a['de'] != f['nome']]


@_faz('vale_cinco')
def _cinco(S, f, k, n, quando, de=None, w=None, livre=False, dano=0, **x):
    """em número menor, cada golpe que erram nele (na Plena, também o que entra e não abre ferida) ele devolve; e a Defesa dele cresce"""
    if quando == 'luta_comeca': _poe(S, f, k, f, None, dict(defesa_menor=n['defesa'])); return None
    if quando == 'levei_golpe':
        if not n['tambem_leve'] or dano >= f['pvmax'] * T.FERIDA: return None
    elif quando != 'erraram_em_mim': return None
    if livre or w['distancia'] or not _menor(S, f) or not L.dist(f, de) <= max(1, L.arma_de(S, f)['alcance']) or L.arma_de(S, f)['distancia'] or f['chao'] or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); _anuncia(S, f, k, [de]); _bate(S, f, de, k, {}, n['golpe_livre'], _nm(k)); return None


def _menor(S, f): return len(L.de_pe(S, f['lado'])) < len(L.inimigos(S, f))


# ---------- AS DE FUNÇÃO PRÓPRIA: as cruzadas ----------
@_faz('faro_sangue')
def _faro(S, f, k, n, quando, alvo=None, e=None, M=None, **x):
    """marca quem sangra: ele não some, sangra mais, e os golpes dele entram melhor enquanto sangrar (na Plena, a marca pula)"""
    if quando == 'golpe': M['ac'] += n['acerto'] if f.get('uni_faro') == e['nome'] and _sangrando(e) else 0; return None
    if quando == 'pula':
        v = min((o for o in L.inimigos(S, f) if o is not e and _sangrando(o)), key=lambda o: o['pv'] / o['pvmax'], default=None) if n.get('pula') else None
        if v: L.diz(S, f"    {_nm(k)}: a marca pula"); _marca_faro(S, f, v, n)
        return None
    _anuncia(S, f, k, [alvo]); _marca_faro(S, f, alvo, n); _remate(S, f, alvo, k, 0, None, None, None)


def _marca_faro(S, f, e, n): f['uni_faro'] = e['nome']; _poe(S, e, 'faro_sangue', f, None, dict(a_vista=n['nao_se_esconde'], filete_mais=n['filete_mais'], faro=n['acerto'])); L.diz(S, f"    {e['nome']} não some mais: +{n['acerto']} no acerto dele enquanto sangrar")


@_faz('cara_ou_corte')
def _aposta(S, f, k, n, quando, alvo=None, **x):
    """joga a moeda entre os dois: o primeiro sangue de um no outro decide quem treme, e de quem é a prata"""
    _anuncia(S, f, k, [alvo], f": {-n['prata']} de prata no chão"); f['uni_aposta'] = [alvo['nome'], n['turnos'], -n['prata'], dict(acerto=n['acerto_alvo'], coragem=n['coragem_alvo']), n.get('sangra')]; L.diz(S, f"    ({n['vale_para']})")


def _paga_conta(S, a, e, d):
    """o primeiro sangue entre os dois da aposta"""
    for f, o in ((a, e), (e, a)):
        p = f.get('uni_aposta')
        if not p or p[0] != o['nome']: continue
        f.pop('uni_aposta'); L.diz(S, f"    {_nm('cara_ou_corte')}: o primeiro sangue é de {a['nome']}: " + (f"{o['nome']} treme, e a prata volta à bolsa" if f is a else f"a prata fica com {a['nome']}"))
        if f is a: _poe(S, o, 'cara_ou_corte', a, p[1], p[3])
        if f is a:
            f['uni_prata'] = f.get('uni_prata', 0) - p[2]
            if p[4]: _corre(S, a, e, 'cara_ou_corte', p[4], d)
            _remate(S, a, e, 'cara_ou_corte', d, None, None, None)
    u = next((u for u in a.get('uni') or () if u['c'].get('divide_com') and u['ate'] >= a['turnos_n']), None)      # (o Nome no Caderno) quem fere o dono do caderno paga na própria carne
    dono = e if e.get('uni_caderno') else next((o for o in L.de_pe(S, e['lado']) if o.get('uni_caderno') and o.get('uni_caderno_dos') and (o['uni_caderno_dos'] == 2 or _colado(o, e))), e); c = dono.get('uni_caderno')      # (a equipe, catálogo) 2: na Plena, a conta é de todos os dele
    if c and a['lado'] != e['lado'] and c[0] == a['nome'] and a['estado'] == 'pe' and a['turnos_n'] <= c[3]:
        j = c[4] if c[5] == S['r'] else 0; q = min(int(d * c[1]), int(a['pvmax'] * c[2]) - j); dono['uni_caderno'][4:] = [j + max(0, q), S['r']]
        if q > 0: _paga_pv(S, a, q, f"{_nm('nome_no_caderno')}: {a['nome']} paga pelo que fez")
    l = next((u for u in e.get('uni') or () if u['k'] == 'decalque' and u['ate'] >= e['turnos_n']), None)      # (o Traço entre Dois) o que um leva, o outro leva
    if l:
        o = L.por_nome(S, l['c']['outro']) if l['c'].get('outro') else None
        if o and o['estado'] == 'pe': _paga_pv(S, o, int(d * l['c']['traco']), f"{_nm('decalque')}: {o['nome']} sente o golpe em {e['nome']}")


@_faz('gume_que_bebe')
def _bebe(S, f, k, n, quando, como=None, **x):
    """vira o frasco no gume: o próximo golpe que ferir leva junto (o veneno, mais fundo; sem veneno, o que arde)"""
    _anuncia(S, f, k, [], f' ({como})' if como else ''); v = bool(f['arma'].get('veneno')) or como and 'veneno' in U.sem_acento(como); _prox(S, f, k, dict(queima=n['queima']) if not v else dict(sangra=[round(n['queima'][0] * n['veneno_vezes'], 3), n['queima'][1] + 1], folego_tira=1), None, n['golpes'])


@_faz('divida_dois_passos')
def _dois(S, f, k, n, quando, alvo=None, **x):
    """marca a distância com sangue: cada vez que o devedor cruza os dois passos, para dentro ou para fora, paga em carne (_divida)"""
    _anuncia(S, f, k, [alvo]); _poe(S, alvo, k, f, n['turnos'], dict(dois=n['pv_custa_alvo'], dois_casas=n['casas'], dois_para=n.get('para') or 0)); L.diz(S, f"    paga {n['conta']}"); _remate(S, f, alvo, k, 0, None, None, None)


def _divida(S, f, de):
    """f andou (de: de onde): paga a quem lhe marcou os dois passos, se os cruzou"""
    for u in f.get('uni') or ():
        if 'dois' not in u['c'] or u['ate'] < f['turnos_n']: continue
        o = L.por_nome(S, u['de']); c = u['c']['dois_casas']
        if not o or o['estado'] != 'pe' or (abs(de - o['x']) <= c) == (abs(f['x'] - o['x']) <= c): continue
        _paga_pv(S, f, max(1, int(-u['c']['dois'] * f['pvmax'])), f"{_nm(u['k'])}: {f['nome']} cruza a distância e paga"); return bool(u['c']['dois_para']) or f['estado'] != 'pe'
    return False


@_faz('cansar_o_urso')
def _cansa(S, f, k, n, quando, alvo=None, w=None, dano=0, **x):
    """marca a presa; daí, cada golpe dele que a acerta tira fôlego e firmeza, e a conta soma"""
    if quando == 'ordem': _anuncia(S, f, k, [alvo]); f['uni_presa'] = [alvo['nome'], 0]; L.diz(S, f"    conta {n['conta']}"); return 0
    if quando != 'acertei' or not f.get('uni_presa') or f['uni_presa'][0] != alvo['nome'] or alvo['estado'] != 'pe': return None
    f['uni_presa'][1] += 1; q = f['uni_presa'][1]; alvo['fol'] = max(0, alvo['fol'] - n['folego_tira']); p = max(n['acerto_teto'], q * n['acerto_alvo_por_conta']); _poe(S, alvo, k, f, 3, dict(acerto=p)); L.diz(S, f"    {_nm(k)}: {alvo['nome']} cansa ({p} no acerto, −{n['folego_tira']} de fôlego)".replace('-', '−'))
    if n.get('derruba_na_conta') and q == n['derruba_na_conta'] and L._derruba(S, f, alvo): alvo['chao'] = True; L.diz(S, f"    {alvo['nome']} ajoelha")
    if q == 1: _remate(S, f, alvo, k, dano, w, None, None)      # (o remate, uma vez por presa: no primeiro golpe que a cansa)
    return None


@_faz('tombar_tronco')
def _tronco(S, f, k, n, quando, como=None, **x):
    """o que estava de pé vem abaixo sobre a linha: quem está debaixo leva, amigo ou não; depois tapa a passagem e cobre"""
    dx = L.frente(f) * (-1 if como and U.sem_acento(como) == 'tras' else 1); xs = [f['x'] + dx * i for i in range(1, n['linha'] + 1)]; _anuncia(S, f, k, [], f" ({como or 'frente'}: casas {xs[0]} a {xs[-1]})")
    for e in [e for e in L.de_pe(S) if e['x'] in xs and (n['pega_os_seus'] or e['lado'] != f['lado'])]:
        _fere(S, f, e, _medio(S, f, e) * n['dano'], _nm(k))
        if e['estado'] == 'pe': _no_alvo(S, f, e, k, dict(derruba=n['derruba'])); _remate(S, f, e, k, 0, None, None, None) if e['lado'] != f['lado'] else None
    _aura(S, f, k, 1, 3, dict(cobertura=n['cobertura']), xs[0]); f['golpeou_t'] = True


@_faz('seta_de_arreio')
def _arreio(S, f, k, n, quando, alvo=None, **x):
    """a flecha leva a correia: o inimigo vem de arrasto; o aliado caído sai do meio da briga"""
    if alvo['lado'] != f['lado']: _anuncia(S, f, k, [alvo]); _golpeia(S, f, k, _sem(n, 'vale_para'), [alvo]); return 0
    _anuncia(S, f, k, [alvo], f" ({n['vale_para']})"); w = L.arma_de(S, f); _paga_folego(S, f, n, w); f['recarga'] = recarga(S, f, w); dx = 1 if f['x'] > alvo['x'] else -1; q = min(n['puxa'], max(0, L.dist(f, alvo) - 1)); alvo['x'] += dx * q; L.diz(S, f"    {alvo['nome']} vem {q} casas de arrasto"); L._pisou(S, alvo, alvo['x'] - dx * q, ''); return 0      # (variedade)


@_faz('capim_alto')
def _capim(S, f, k, n, quando, **x):
    """some no capim: de longe não o acham, e o primeiro tiro que sai dali entra melhor"""
    _anuncia(S, f, k)
    if n.get('recua') and n.get('sem_golpe_livre'): _anda_livre(S, f, -L.frente(f), n['recua'])
    _poe(S, f, k, f, n['turnos'], dict(defesa_de_longe=n['defesa_de_longe'])); _prox(S, f, k, dict(acerto1=n['acerto1']), None, 1, n['turnos']); f['uni_prox'][-1]['tiro'] = 1; L.diz(S, f"    Defesa +{n['defesa_de_longe']} contra quem atira, e o primeiro tiro com +{n['acerto1']} ({n['turnos']} turnos)")


@_faz('seta_rancorosa')
def _rancor(S, f, k, n, quando, alvo=None, w=None, livre=False, **x):
    """errou: a flecha volta no começo da rodada seguinte"""
    if quando == 'errei' and w['distancia'] and not livre and not _pode(S, f, k, n) and alvo['estado'] == 'pe': _gasta(S, f, k, n); f['uni_seta'] = [alvo['nome'], n['golpe_livre'], n.get('acerto') or 0]; L.diz(S, f"    {_nm(k)}: a flecha tem o nome de {alvo['nome']} e não esquece"); return None
    if quando == 'rodada_vira' and f.get('uni_seta'):
        e = L.por_nome(S, f['uni_seta'][0]); u = f.pop('uni_seta')
        if e and e['estado'] == 'pe': _anuncia(S, f, k, [e]); w = L.arma_de(S, f); f['recarga'], r = 0, f['recarga']; _bate(S, f, e, k, dict(acerto=u[2]), u[1], _nm(k), dict(w, alcance=99) if w['distancia'] else None) if w['distancia'] else None; f['recarga'] = r
    return None


@_faz('corta_corda')
def _corda(S, f, k, n, quando, alvo=None, como=None, **x):
    """não mira o homem: mira o que está pendurado nele. O tiro que acerta não fere: solta a alça, corta a corda, apaga a luz, derruba a bolsa"""
    w = L.arma_de(S, f); m = n['opcoes'][como or 'escudo']; _anuncia(S, f, k, [alvo], f" ({como or 'escudo'})"); j = L.jogada(w['acerto'] + L._fixo(S, f, 'acerto', w, alvo) + n['acerto']); df = alvo['def_fixa'] + L.da_mao(S, alvo, 'defesa') + L._fixo(S, alvo, 'defesa', w, f); _paga_folego(S, f, n, w); f['recarga'] = recarga(S, f, w); ok = j['crit'] or not j['falha'] and j['total'] >= df; L.diz(S, f"    {L._n(j['total'])} contra {L._n(df)}: {'corta' if ok else 'erra'}")
    if not ok: return 0
    if 'escuro' in m and 'escuro' not in S['tempo']: S['tempo'] = list(S['tempo']) + ['escuro']; S['uni_escuro'] = S['r'] + n['turnos']; L.diz(S, '    a luz se apaga')
    if 'sem_escudo' in m: _poe(S, alvo, k, f, m['sem_escudo'], dict(sem_escudo=1)); L.diz(S, f"    o escudo de {alvo['nome']} pende da alça ({m['sem_escudo']} turno{_s(m['sem_escudo'])})")
    if 'tira_acao' in m: alvo['recarga'] = max(alvo['recarga'], m['tira_acao']); L.diz(S, f"    a corda do arco de {alvo['nome']} arrebenta: pôr outra custa uma ação")
    if 'cai_a_bolsa' in m: _no_alvo(S, f, alvo, k, dict(cai_a_bolsa=1))
    _remate(S, f, alvo, k, 0, None, None, None); return 0


@_pede('corta_corda')
def _pede_corda(S, f, n, als, casa, como):
    if not als: return 'de quem?'
    e = als[0]; como = como or 'escudo'; return f"{e['nome']} não tem escudo" if como == 'escudo' and not e.get('escudo') else f"{e['nome']} não atira" if como == 'arco' and not L.arma_de(S, e)['distancia'] else f"{e['nome']} não leva bolsa que valha" if como == 'bolsa' and not (e.get('carga') or e.get('elixires')) else 'já está escuro' if como == 'luz' and 'escuro' in S['tempo'] else None


@_faz('onde_a_seta_cai')
def _cai_ali(S, f, k, n, quando, casa=None, **x):
    """ele está onde a flecha caiu, sem passar pelo meio; quem o seguia perde o passo (a Defesa) e o golpe seguinte dele entra melhor (na Plena, leva um colado)"""
    _anuncia(S, f, k, [], f' na casa {casa}'); g = next((g for g in L.de_pe(S, f['lado']) if g is not f and _colado(g, f)), None) if n.get('leva_aliado') else None; x0 = f['x']; f['x'] = casa; f['agarrado'] = None if n['sem_golpe_livre'] else f.get('agarrado'); _prox(S, f, k, dict(acerto=n['acerto_depois']), None, 1, 2); _poe(S, f, k, f, n['turnos'] + 1, dict(defesa=n['defesa']))      # (quem o tinha na mira ainda olha para onde ele estava)      # (variedade)
    L._pisou(S, f, x0, f['nome'])      # (variedade)
    if g: x0 = g['x']; g['x'] = casa; L.diz(S, f"    {g['nome']} vai junto"); L._pisou(S, g, x0, g['nome'])      # (variedade)
    pisa(S, f)
    e = _melhor(f, [e for e, _ in L.alvos(S, f, f['arma'], cerco=False)]) if f['estado'] == 'pe' and not S['fim'] and f['recarga'] <= 0 and L.arma_de(S, f)['distancia'] else None
    if e and n.get('golpe_livre'): L.diz(S, '    e já tem outra na corda'); _bate(S, f, e, k, {}, n['golpe_livre'], _nm(k))      # (a equipe, veio) a vez a mais do LARGO vem sem a segunda flecha


@_faz('sino_no_ar')
def _sino(S, f, k, n, quando, **x):
    """a flecha canta: o medo dos seus desce; o morto e o maldito erram mais; os outros olham para cima"""
    _anuncia(S, f, k); w = L.arma_de(S, f); f['recarga'] = recarga(S, f, w)
    for g in _perto(S, f, n, f['lado']): _medo_desce(S, g, n['medo_desce']); _poe(S, g, k, f, n['turnos'], dict(coragem=n['coragem']))
    for e in _perto(S, f, n, L.outro(f['lado'])): m = _maldito(S, e); _poe(S, e, k, f, min(n['turnos'], TE.PRAZO_MAX), dict(acerto=n['acerto_malditos']) if m else dict(coragem=n['coragem_alvo'])); L.diz(S, f"    {e['nome']}: {'acerto ' + str(n['acerto_malditos']) if m else 'coragem ' + str(n['coragem_alvo'])}".replace('-', '−'))
    _remate(S, f, None, k, 0, None, None, None)


@_faz('raio_na_vara')
def _vara(S, f, k, n, quando, alvo=None, f_=None, e=None, d=0, **x):
    """a haste chama o feitiço que vinha para um dos seus (feitico); ou, pela ordem, a centelha vai na ponta do próximo golpe"""
    if quando == 'ordem': _anuncia(S, f, k, [alvo]); _junto(S, f, k, dict(dano_raio=n['dano_raio']), [alvo]); return 0
    if quando != 'feitico' or _mao_nao(S, f, ('haste',), L.arma_de(S, f)) or abs(f['x'] - e['x']) > n['casas'] or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); L.diz(S, f"    {_nm(k).upper()}: {f['nome']} chama o feitiço para a vara (−{round(100 * n['reduz_feitico'])}%)")
    v = next((o for o in L.inimigos(S, f) if _colado(o, f)), None) if n.get('segundo_alvo') else None
    if v: _fere(S, f, v, d * n['segundo_alvo'], _nm(k))
    return n['reduz_feitico']


# ---------- AS DA MAGIA ----------
FORMAS = ('corça', 'javali', 'lobo', 'urso')
PELE_PEDE = 2               # quantos daquele bicho o ermo do laço tem de ter vivos para a Pele Emprestada pedir a pele (o preço escrito: "pelo menos 2")
@_faz('pele_emprestada')
def _pele(S, f, k, n, quando, como=None, **x):
    """veste a pele: a corça corre e sai sem golpe livre; o javali arremete; o lobo morde quem outro já cercou; o urso leva menos"""
    como = como or 'lobo'; m = n['opcoes'][como]; _anuncia(S, f, k, [], f' ({como})'); c = {}
    if 'casas' in m: c['casas'] = m['casas']
    if 'sem_golpe_livre' in m: c['sem_golpe_livre'] = 1
    if 'acerto' in m: c['lobo'] = m['acerto']
    if 'pv_abaixo' in m: c['lobo_fraco'] = m['pv_abaixo']      # (a equipe, catálogo) a presa ferida
    if 'reduz' in m: c['reduz'] = m['reduz']
    if 'dano' in m: _prox(S, f, k, dict(dano=m['dano'], derruba=m['derruba']), None, 1, n['turnos'])
    _poe(S, f, f'{k}:{como}', f, n['turnos'], c or dict(pele=1))      # (a equipe, catálogo) cada pele é uma: na Plena, com dois usos, ele veste duas


@_pede('pele_emprestada')
def _pede_pele(S, f, n, als, casa, como):
    if como and como not in n['opcoes']: return f"ainda não veste {'o ' if como != 'corça' else 'a '}{como}"
    if _tem(f, f"pele_emprestada:{como or 'lobo'}"): return f"já veste {'o ' if como != 'corça' else 'a '}{como or 'lobo'}"      # (a equipe, catálogo) a segunda pele é outra
    lc = f.get('uni_laco'); b = como or 'lobo'              # (o que o `traz` contou no ermo do laço ao abrir a luta; a gente do banco, que não vem do mundo, não tem a conta: None)
    if lc is not None and lc.get(b, 0) < PELE_PEDE: return ('não tem laço com ermo nenhum, e não há de quem pedir' if not lc.get('_laco') else f"no ermo do laço {'só resta ' + str(lc.get(b, 0)) if lc.get(b, 0) else 'não resta'} {b}{'' if lc.get(b, 0) else ' nenhum' if b != 'corça' else ' nenhuma'}: não há de quem pedir (pede {PELE_PEDE} vivos)")
    return None


@_faz('palavra_na_boca')
def _boca(S, f, k, n, quando, alvo=None, casa=None, **x):
    """a palavra que ele trouxe pronta na boca: o feitiço sai sem gastar ação nem Mana (já foi paga quando ele a guardou). Quem o jogador não comanda guarda a sua ao ver a briga chegar"""
    import magia
    if quando == 'luta_comeca':
        if f.get('uni_guardada') or f.get('controla') or not f.get('feiticos') or _pode(S, f, k, n): return None
        fs = [x for x in f['feiticos'] if x in TM.FEITICOS and T.FEITICOS[x]['grau'] <= n['grau_max'] and TM.FEITICOS[x]['tipo'] in ('dano', 'poe') and magia.custo(f, x) <= f['mana']]
        if fs: fk = max(fs, key=lambda x: (T.FEITICOS[x]['grau'], TM.FEITICOS[x]['tipo'] == 'dano', x)); f['mana'] -= magia.custo(f, fk); f['uni_guardada'] = [fk]; L.diz(S, f"  {f['nome']} fecha a boca com uma palavra dentro")
        return None
    fk = f['uni_guardada'][0]; f['uni_guardada'] = None; _anuncia(S, f, k, [alvo] if alvo else [], f' ({magia.nome(fk)})'); f['uni_conj'] = n['conjuracao']; f['uni_boca'] = fk
    try: magia.lanca(S, f, fk, alvo=alvo['nome'] if alvo else None, casa=casa if casa is not None else alvo['x'] if alvo and TM.FEITICOS[fk]['tipo'] == 'area' else None, preco=0)
    finally: f.pop('uni_conj', None); f.pop('uni_boca', None); _poe(S, f, k + ':eu', f, 1, dict(defesa=n['defesa']))      # quem solta a palavra solta também a guarda


@_pede('palavra_na_boca')
def _pede_boca(S, f, n, als, casa, como): u = f.get('uni_guardada'); return 'não há palavra guardada na boca (guarda-se antes da luta: `magia_mundo.py guarda FEITIÇO`; dura ' + n['dura'] + ')' if not u else f"a palavra guardada é de grau alto demais (até {n['grau_max']})" if T.FEITICOS[u[0]]['grau'] > n['grau_max'] else 'esse feitiço não vai numa casa: diga em quem (`em ALVO`)' if casa is not None and TM.FEITICOS[u[0]]['tipo'] != 'area' else None      # (a equipe, acertos)


def _mana_engolida(f, k, q):
    """(a equipe, veio) a Mana que a Palavra Engolida pede: a do feitiço, vezes o preço do veio (o FUNDO saía pelo preço de todo mundo)"""
    c = _ch(f, k) or k; return int(q * __import__('veio').vezes_da_mana(f, c)) if (f['unicas'].get(c) or {}).get('v') else q


@_faz('palavra_engolida')
def _engole(S, f, k, n, quando, alvo=None, quem=None, ac=None, **x):
    """termina por dentro a frase do outro: Conjuração contra Conjuração, e o feitiço não sai (custa a Mana dele e a reação; perdeu, metade à toa). O que engoliu, aprende; na Plena, solta depois. Contra quem não lança, é o susto"""
    import magia
    if quando == 'ordem':
        _anuncia(S, f, k, [alvo]); fk = f.pop('uni_engoliu', None)
        if not fk or f['turnos_n'] > fk[1]: _poe(S, alvo, k, f, 1, dict(acerto=n['acerto_alvo'])); L.diz(S, f"    {alvo['nome']} perde o fio do golpe ({n['acerto_alvo']} no próximo turno)".replace('-', '−')); return 0
        f['uni_boca'] = fk[0]
        try: magia.lanca(S, f, fk[0], alvo=alvo['nome'], casa=alvo['x'] if TM.FEITICOS[fk[0]]['tipo'] == 'area' else None)
        finally: f.pop('uni_boca', None)
        return 0
    fk = ac[1] if quando == 'inimigo_lanca' and ac and len(ac) > 1 else None; q = T.FEITICOS[fk]['mana'] if fk in T.FEITICOS else 0
    if not q or T.FEITICOS[fk]['grau'] > n['grau_max'] or L.dist(f, quem) > n['casas'] or (f.get('mana') or 0) < (custa := _mana_engolida(f, k, q)) or _pode(S, f, k, _sem(n, 'mana_custa')): return None
    _gasta(S, f, k, _sem(n, 'mana_custa')); a, b = magia.jogada(magia.conj(S, f, fk)[0]), magia.jogada(magia.conj(S, quem, fk)[0]); ok = not a['falha'] and a['total'] >= b['total']
    L.diz(S, f"  {_nm(k).upper()}: {f['nome']} diz {magia.nome(fk)} antes de {quem['nome']}: {L._n(a['total'])} contra {L._n(b['total'])}: {'o feitiço não sai' if ok else 'a voz do outro chega primeiro'}")
    f['mana'] -= custa if ok else custa // 2
    if not ok: return None
    f['mana'] = min(f['mana_max'], f['mana'] + int(q * n['devolve_mana'])); e_ = f.setdefault('uni_estudo', {}); e_[fk] = e_.get(fk, 0) + n['blocos_de_estudo']; quem['mana'] = max(0, (quem.get('mana') or 0) - q)
    if n['solta_depois']: f['uni_engoliu'] = [fk, f['turnos_n'] + 2]; L.diz(S, f"    {f['nome']} fica com ela na garganta (`fazer engole em ALVO`, em até 2 turnos)")
    return True


@_faz('nome_no_caderno')
def _caderno(S, f, k, n, quando, alvo=None, **x):
    """escreve o nome: por uns turnos, parte do que ele fizer ao dono do caderno, ele paga (_paga_conta; com teto por rodada)"""
    _anuncia(S, f, k, [alvo])
    if not _lance(S, f, alvo, k, n['conjuracao']): return 0
    f['uni_caderno_deve'] = n['divida']      # (a equipe, veio) o que dobra é a dívida DESTE nome: na LARGA, usada uma vez, dobrava a da vez a mais, que nem tinha saído
    f['uni_caderno_dos'] = 2 if 'todos' in n['conta'] else 'aliados' in n['conta']; f['uni_caderno'] = [alvo['nome'], n['paga'], n['teto_do_pv_por_rodada'], alvo['turnos_n'] + min(n['turnos'], TE.PRAZO_MAX), 0, S['r']]; L.diz(S, f"    {alvo['nome']} paga {round(100 * n['paga'])}% d{n['conta']}"); _remate(S, f, alvo, k, 0, None, None, None)


@_pede('nome_no_caderno')
def _pede_caderno(S, f, n, als, casa, como): return None if not als or _gente(als[0]) or 'bicho' in n['vale_para'] else f"só em {n['vale_para']}"


@_faz('modo_rubro')
def _rubro(S, f, k, n, quando, como=None, **x):
    """o sangue faz o serviço da Mana: o que falta de Mana sai do PV, os feitiços saem mais fortes e a lâmina bate melhor"""
    _anuncia(S, f, k); f['uni_rubro'] = [n['mana_em_pv'], n['grau_mais'], n['grau_max'], f['turnos_n'] + n['turnos'] - 1, n['folego'], n['cura_vale']]; _poe(S, f, k, f, n['turnos'], dict(dano=round(n['dano'] - 1, 4), rubro=1)); L.diz(S, f"    por {n['turnos']} turnos: +{round(100 * (n['dano'] - 1))}% no ferro, o feitiço mais fundo, e a cura nele quase não pega")


def rubro(f): u = f.get('uni_rubro'); return u if u and u[3] >= f['turnos_n'] else None
def sangue_vale(f):
    """quantos pontos de Mana o robô aceita pagar com o sangue aceso: o que o PV acima de um terço paga"""
    u = rubro(f); return int(max(0, f['pv'] / f['pvmax'] - 0.34) / (f.get('vs_pv', TM.SEM_MANA_PV) * u[0])) if u and u[0] else 0      # (variedade) vs_pv


@_faz('gotas')
def _gotas(S, f, k, n, quando, alvo=None, e=None, **x):
    """`gota`: a gota guardada paga o rito (a Mana dele); `gota em si`: fecha um filete dela. Quem cai sangrando perto deixa a gota no frasco ('caiu')"""
    if quando == 'caiu':
        if L.dist(f, e) <= n['casas'] and f.get('uni_gotas', 0) < n['guarda'] and f['estado'] == 'pe': f['uni_gotas'] = f.get('uni_gotas', 0) + 1; f['uni_gotas_secam'] = n['seca_dias']; L.diz(S, f"    {_nm(k)}: {f['nome']} guarda uma gota de {e['nome']} ({f['uni_gotas']} no frasco; seca em {n['seca_dias']} dias)")
        return None
    f['uni_gotas'] -= 1; _anuncia(S, f, k, [alvo] if alvo else [])
    if alvo: g = _cura(S, f, f['pvmax'] * n['cura_pct'], f, k); _fecha(S, f, n['fecha_filete']) if _sangrando(f) else None; L.diz(S, f"    a gota volta para o corpo (+{g}: {f['pv']}/{f['pvmax']}){', e fecha um filete' if n['fecha_filete'] else ''}")      # (variedade)
    else: q = n['mana'] * n['paga_rito']; f['mana'] = min(f['mana_max'], f['mana'] + q); f['uni_grau'] = n['grau_mais']; f['uni_conj'] = n['conjuracao']; f['uni_da_gota'] = 1; f['_uni_mais'] = f.get('_uni_mais', 0) + n['acoes_mais']; L.diz(S, f"    a gota paga o próximo rito (+{q} de Mana: {f['mana']}/{f['mana_max']}): sai um grau mais forte, com +{n['conjuracao']} na Conjuração, e sem gastar a ação")


@_pede('gotas')
def _pede_gota(S, f, n, als, casa, como):
    if f.get('uni_gotas', 0) <= 0: return 'não há gota no frasco'
    if als: return 'só em si (`fazer gota em si`)' if als[0] is not f else 'não há ferida a fechar' if f['pv'] >= f['pvmax'] and not _sangrando(f) else None
    return None if f.get('mana_max') else 'a gota paga feitiço, e ele não lança'


@_faz('acende_tudo')
def _acende(S, f, k, n, quando, **x):
    """as peças encantadas dos seus soltam na hora o feitiço que têm, sem gastar a carga"""
    import magia
    _anuncia(S, f, k); q = 0
    for g in _perto(S, f, n, f['lado']):
        for i, e in enumerate(g.get('encantos') or ()):
            if q >= n['pecas'] or S['fim']: break
            if e.get('dorme') or not L.inteiro(S, e['item']): continue
            fk = e.get('feitico') or e.get('f')
            if not fk or fk not in T.FEITICOS: continue
            t = TM.FEITICOS[fk]['tipo']; seu = t not in magia.HOSTIS; al = min(L.de_pe(S, g['lado']), key=lambda o: o['pv'] / o['pvmax']) if seu else min((o for o in L.inimigos(S, g)), key=lambda o: L.dist(g, o), default=None)
            if al is None: continue
            q += 1; L.diz(S, f"    {g['nome']}: {e.get('nome') or magia.nome(fk)} se acende"); g['uni_grau'] = n['grau_mais']; magia.resolve(S, g, fk, al['nome'], al['x'] if t == 'area' else None, fonte=i); g.pop('uni_grau', None); G.avisa('luta.lancou', S, g, fk, al) if S.get('var') else None      # (variedade)
            e.update(carregado=False, dorme=bool(n['muda_dias'])); iid = S['itens'][e['item']].get('id'); magia._lista(g, 'encantos_gastos').append([iid, e['idx']]) if iid else None      # (muda até a manhã: gasta, como a que já soltou hoje)
    L.diz(S, '    nenhuma peça encantada respondeu') if not q else None


@_pede('acende_tudo')
def _pede_acende(S, f, n, als, casa, como): return None if any(g.get('encantos') for g in _perto(S, f, n, f['lado'])) else f"não há peça encantada nos seus a {n['casas']} casas"


@_faz('mao_feitico')
def _mao(S, f, k, n, quando, e=None, d=0, fk=None, **x):
    """fecha a mão no feitiço que vinha nele ou num colado; o que segurou vai no próximo golpe"""
    if quando != 'feitico' or abs(f['x'] - e['x']) > n['casas'] or fk in T.FEITICOS and T.FEITICOS[fk]['grau'] > n['grau_max'] or _pode(S, f, k, n): return None
    _gasta(S, f, k, n); q = int(d * n['reduz_feitico'] * n['devolve']); f['uni_mao'] = [q, k]; L.diz(S, f"    {_nm(k).upper()}: {f['nome']} fecha a mão nele (−{round(100 * n['reduz_feitico'])}%) e guarda o resto"); return n['reduz_feitico']


def _solta_mao(S, a, e):
    q, k = a.pop('uni_mao')
    if e is not None and e['estado'] == 'pe' and e['lado'] != a['lado']: _fere(S, a, e, q, f'{_nm(k)}: o feitiço volta')
    elif e is None: a['uni_mao'] = [q, k]                   # (errou: ainda está na mão)


# ---------- O USO PEQUENO NA LUTA das que são do ofício, da gente e da magia ----------
@_faz('risco_giz')
def _giz(S, f, k, n, quando, alvo=None, como=None, **x):
    """o risco no meio da briga: a brasa vai no próximo golpe dele, a pedra guarda do primeiro, a luz mostra quem se esconde"""
    g = alvo or f; m = n['opcoes'][como or 'brasa']; _anuncia(S, f, k, [g], f" ({como or 'brasa'})")
    if 'queima' in m: _prox(S, g, k, dict(queima=m['queima']), None, 1, de=f['nome'])
    if 'reduz' in m: _poe(S, g, k, f, 3, dict(reduz=m['reduz']), g=1)
    if 'nao_se_esconde' in m: [_poe(S, e, k, f, m['turnos'], dict(a_vista=1, acerto_em=m['acerto_do_aliado'])) for e in L.inimigos(S, f) if L.dist(g, e) <= m['casas']]


@_faz('avesso')
def _avesso(S, f, k, n, quando, **x):
    """a pele crua no braço: o próximo golpe de corte ou de ponta contra ele chega menor"""
    _anuncia(S, f, k); _poe(S, f, k, f, None, dict(reduz=n['reduz']), g=1, tipo=['corte', 'perfuração', 'ponta']); L.diz(S, f"    o próximo corte ou ponta nele: −{round(100 * n['reduz'])}%")


@_faz('brasa_na_cinza')
def _cinza_fria(S, f, k, n, quando, alvo=None, **x):
    """a cinza fria: o fogo que arde nele se apaga, e o próximo que pegar dura menos"""
    g = alvo or f; _anuncia(S, f, k, [g]); _nos_seus(S, f, g, k, {a: n[a] for a in ('apaga_fogo', 'folego') if n.get(a)}); _poe(S, g, 'brasa_na_cinza:x', f, None, dict(filete_menos=n['filete_menos']))


@_faz('bolso_falso')
def _bolso(S, f, k, n, quando, **x):
    """tira do bolso e usa sem gastar ação: a poção que falta (ou a outra arma). Na Plena, a placa costurada ali atrás segura a primeira ferida grave do tronco ('grave'), e o bolso se rasga"""
    import magia
    if quando == 'grave':
        if not n.get('grave_vira_leve') or f.get('uni_rasgou'): return None
        f['uni_rasgou'] = True; L.diz(S, f"    {_nm(k)}: a placa atrás do bolso segura o golpe, e o bolso se rasga"); return True
    _anuncia(S, f, k); b = _que_frasco(f, None, True) if (f.get('carga') or f.get('elixires')) and f['pv'] < f['pvmax'] * 0.7 else None
    if b is not None: magia.bebe(S, f, b)
    elif f['sem_arma'] and f.get('arma2'): f['sem_arma'] = False; f['arma'], f['arma2'] = f['arma2'], f['arma']; L.segue_mao(S, f); L.diz(S, f"    {f['nome']} saca {f['arma']['nome']}")
    else: _troca_arma(S, f)


@_pede('bolso_falso')
def _pede_bolso(S, f, n, als, casa, como): return 'o bolso se rasgou' if f.get('uni_rasgou') else None if f.get('arma2') or (f.get('carga') or f.get('elixires')) and f['pv'] < f['pvmax'] else 'não há o que tirar do bolso (poção de cura que sirva, ou outra arma)'


@_faz('nome_fica')
def _nome(S, f, k, n, quando, **x):
    """chama a peça pelo nome: ela volta à mão, e o primeiro golpe com ela entra melhor"""
    _anuncia(S, f, k)
    if n['recolhe_livre'] and f['sem_arma']: f['sem_arma'] = False; L.diz(S, f"    {f['arma']['nome']} volta à mão de {f['nome']}")
    _prox(S, f, k, dict(acerto1=n['acerto1']), None, 1)


@_pede('nome_fica')
def _pede_nome(S, f, n, als, casa, como): return None if f['sem_arma'] else 'a peça já está na mão'


@_faz('desafio')
def _desafio(S, f, k, n, quando, alvo=None, **x):
    """chama pelo nome: os dois ficam presos um ao outro; quem bate em outro erra mais e leva o golpe livre do desafiado"""
    _anuncia(S, f, k, [alvo]); _poe(S, alvo, k, f, n['turnos'], dict(desafio=n['acerto_fora'], livre=n['golpe_livre'])); _poe(S, f, k, f, n['turnos'], dict(desafio=n['acerto_fora'], livre=0)); f['uni'][-1]['de'] = alvo['nome']
    if n['acerto']: _poe(S, f, k + ':a', f, n['turnos'], dict(acerto=n['acerto']), contra=alvo['nome'])
    L.diz(S, f"    {f['nome']} e {alvo['nome']} ficam presos um ao outro por {n['turnos']} turnos")


def _castiga(S, a, u):
    d = L.por_nome(S, u['de'])
    if u['c'].get('livre') and d and d['estado'] == 'pe' and d['lado'] != a['lado'] and L.dist(d, a) <= max(1, L.arma_de(S, d)['alcance']) and not L.arma_de(S, d)['distancia'] and not d['chao'] and d.get('uni_castigou') != S['r']: d['uni_castigou'] = S['r']; _bate(S, d, a, 'desafio', {}, u['c']['livre'], _nm('desafio'))


@_faz('olha_a_freguesia', 'porta_em_porta', 'trecho_na_frente', 'pelo_telhado', 'faixa_vespera')
def _se_mexe(S, f, k, n, quando, alvo=None, casa=None, **x):
    """o banco tombado, a porta que ele conhece, a saída do mato, a viga: sair do aperto sem golpe livre (ou parar quem vinha)"""
    _anuncia(S, f, k, [alvo] if alvo else [])
    if 'para' in n and n['para']: [_poe(S, e, k, f, 1, dict(anda_menos=1)) for e in _perto(S, f, dict(casas=2), L.outro(f['lado'])) if n.get('vale_para') != 'gente' or _gente(e)]; L.diz(S, '    quem vinha perde o passo')
    if 'cobertura' in n: _aura(S, f, k, 1, n['turnos'], dict(cobertura=n['cobertura'])); L.diz(S, f"    cobertura: Defesa +{n['cobertura']} contra tiro")
    if 'recua' in n and n['sem_golpe_livre']:
        junto = [g for g in L.de_pe(S, f['lado']) if g is not f and _colado(g, f)][:n['alvos']] if n.get('leva_aliado') else []; q = _anda_livre(S, f, -L.frente(f), n['recua']); L.diz(S, f"    {f['nome']} sai {q} casa{_s(q)}, sem golpe livre")
        for g in junto: q = _anda_livre(S, g, -L.frente(f), n['recua']); L.diz(S, f"    {g['nome']} vai atrás ({q})")
    if 'atravessa' in n and n['sem_golpe_livre']:
        ate = casa if casa is not None else f['x'] - L.frente(f) * n['casas']; q = min(n['casas'], abs(ate - f['x'])); m = _anda_livre(S, f, 1 if ate > f['x'] else -1, q, bool(n['atravessa'])); L.diz(S, f"    {f['nome']} passa por cima: {m} casa{_s(m)} (casa {f['x']})")
    if 'anda' in n:
        g = alvo or f; m = _anda_livre(S, f, 1 if g['x'] > f['x'] else -1, min(n['anda'], max(0, L.dist(f, g) - 1))) if g is not f else 0; L.diz(S, f"    {f['nome']} corre {m} casa{_s(m)}") if m else None
        if L.dist(f, g) <= 1: q = _fecha(S, g, n['fecha_filete']); L.diz(S, f"    ata {q} filete{_s(q)} de {g['nome']}")


@_pede('trecho_na_frente', 'porta_em_porta', 'pelo_telhado')
def _pede_mexe(S, f, n, als, casa, como): return 'não pode sair do lugar' if L._nao_anda(S, f) or f['chao'] else f"a casa {casa} está longe demais (até {n['casas']})" if casa is not None and isinstance(n.get('casas'), int) and abs(casa - f['x']) > n['casas'] else None


@_pede('faixa_vespera')
def _pede_faixa(S, f, n, als, casa, como): return None if _sangrando(als[0] if als else f) else 'não há sangue a estancar'


@_faz('lamparina_acesa')
def _lamparina(S, f, k, n, quando, **x):
    """a luz no chão: o morto e o maldito erram mais perto dela; os seus enxergam"""
    _anuncia(S, f, k); _aura(S, f, k, n['casas'], n['turnos'], dict(escuro_pena=1 - n['escuro_pena']), f['x']); S['uni_luz'] = (S.get('uni_luz') or []) + [[f['x'], n['casas'], n['acerto_malditos'], S['r'] + n['turnos'], f['lado']]]; L.diz(S, f"    morto, espírito e maldito a {n['casas']} casas: {n['acerto_malditos']} no acerto".replace('-', '−'))


@_faz('decalque')
def _traco(S, f, k, n, quando, alvos=(), **x):
    """o traço entre dois: parte do golpe que um leva, o outro também leva"""
    a, b = alvos; _anuncia(S, f, k, [a, b]); [_poe(S, u, k, f, n['turnos'], dict(traco=n['segundo_alvo'], outro=v['nome'])) for u, v in ((a, b), (b, a))]; L.diz(S, f"    {round(100 * n['segundo_alvo'])}% do que um levar, o outro leva ({n['alvos']} presos no mesmo traço)")


@_pede('decalque')
def _pede_traco(S, f, n, als, casa, como): return None if len(als) == n['alvos'] else 'pede dois alvos (`em ALVO e ALVO`)'


@_faz('tala_de_ferro', 'ler_o_bolso')
def _contra(S, f, k, n, quando, alvo=None, **x):
    """lê (ou apara) um homem só: mais Defesa, só contra ele"""
    _anuncia(S, f, k, [alvo]); _poe(S, f, k, f, n['turnos'] + 1, dict(defesa=n['defesa_contra']), contra=alvo['nome'], **({'g': 1} if k == 'ler_o_bolso' else {})); L.diz(S, f"    Defesa +{n['defesa_contra']} contra {alvo['nome']}")


@_faz('chave_um_dente')
def _bota(S, f, k, n, quando, alvo=None, **x):
    """o ferro curto que ninguém contou: um golpe livre com ele"""
    _anuncia(S, f, k, [alvo]); w = L.arma_de(S, f); _bate(S, f, alvo, k, {}, n['golpe_livre'], _nm(k), dict(w, distancia=False, recarga=0, alcance=1, haste=False) if w['distancia'] else w); _remate(S, f, alvo, k, 0, None, None, None)


@_faz('runa_no_remendo')
def _remendo(S, f, k, n, quando, **x):
    """a runa do remendo na frente do próximo feitiço"""
    _anuncia(S, f, k); _poe(S, f, k, f, None, dict(firmeza=n['firmeza']), g=1); L.diz(S, f"    Firmeza +{n['firmeza']} contra o próximo feitiço")


@_faz('gole_de_prova', 'meia_dose')
def _da_de_beber(S, f, k, n, quando, alvo=None, como=None, **x):
    """a poção na boca do outro sem perder o tempo dela (o Gole); ou o frasco partido em dois (a Meia Dose)"""
    import magia
    b = _que_frasco(f, como, True); g = alvo or f; _anuncia(S, f, k, [g]); nm_, c, eid = magia._pocao(f, b)
    if 'cura_vale' in n:
        pv0 = g['pv']; magia.bebe(S, f, b, g['nome']); q = _cura(S, g, (g['pv'] - pv0) * (n['cura_vale'] - 1), f, k) if nm_ == 'cura' else 0; L.diz(S, f"    provada antes, pega melhor (+{q}: {g['pv']}/{g['pvmax']})") if q else None; return 0      # (variedade)
    if eid is None: f['carga'][b] -= 1; z = f.setdefault('gastou', {}); z[b] = z.get(b, 0) + 1; f['carga'][b] or f['carga'].pop(b)
    else: f['elixires'] = [e for e in f['elixires'] if e['id'] != eid]; f.setdefault('elixires_gastos', []).append(eid)
    for o in (g, f)[:n['pessoas']]: _frasco_pega(S, f, o, nm_, c, n['cada_um_vale'])


@_faz('ferida_repartida')
def _reparte(S, f, k, n, quando, alvo=None, **x):
    """parte do que o aliado levar cai nele, já menor (_leva)"""
    _anuncia(S, f, k, [alvo]); _poe(S, alvo, k, f, n['turnos'] + 1, dict(divide=n['divide'], menor=n['reduz'])); L.diz(S, f"    {round(100 * n['divide'])}% do que {alvo['nome']} levar cai em {f['nome']}, já {round(100 * n['reduz'])}% menor")


@_faz('frasco_de_centelha')
def _centelha(S, f, k, n, quando, casa=None, **x):
    """o raio sai do vidro e pula em quem estiver ali e do lado, amigo ou inimigo"""
    es = sorted((e for e in L.de_pe(S) if e is not f and abs(e['x'] - casa) <= 1 and (n['pega_os_seus'] or e['lado'] != f['lado'])), key=lambda e: abs(e['x'] - casa))[:n['alvos']]; _anuncia(S, f, k, es)
    for e in es: _raio(S, f, e, n['dano_raio'], k)


@_faz('pedra_de_tropeco')
def _tropeco(S, f, k, n, quando, casa=None, como=None, **x):
    """o feitiço fica no chão e sai no primeiro que pisar"""
    import magia
    fk = _feitico_de(f, como, n['grau_max']); f['mana'] -= T.FEITICOS[fk]['mana']; _anuncia(S, f, k, [], f' na casa {casa} ({magia.nome(fk)})'); _arma_chao(S, f, k, dict(feitico=fk, turnos=n['turnos']), [casa])


def _feitico_de(f, como, grau):
    import magia
    fs = [k for k in f.get('feiticos') or () if T.FEITICOS[k]['grau'] <= grau and TM.FEITICOS[k]['tipo'] in magia.HOSTIS]; return next((k for k in fs if not como or U.sem_acento(como) in U.sem_acento(magia.nome(k)) or como == k), None)


@_pede('pedra_de_tropeco')
def _pede_tropeco(S, f, n, als, casa, como): k = _feitico_de(f, como, n['grau_max']); return f"não sabe feitiço de ferir que sirva (até o grau {n['grau_max']})" if not k else 'falta Mana para ele' if T.FEITICOS[k]['mana'] > (f.get('mana') or 0) else None


@_faz('jura_gravada')
def _jura_g(S, f, k, n, quando, **x):
    """jura não recuar: mais Defesa enquanto cumprir; recuou, perde e fica exposto (_quebra_palavra)"""
    _anuncia(S, f, k); _poe(S, f, k, f, n['turnos'], dict(defesa=n['defesa'], quebra=n['exposto_se_quebra'])); L.diz(S, f"    Defesa +{n['defesa']} enquanto não recuar ({n['turnos']} turnos)")


@_faz('nome_penhorado')
def _penhora(S, f, k, n, quando, alvo=None, **x):
    """assina no ar o nome do outro: não lança; se não é de lançar, golpeia pior"""
    _anuncia(S, f, k, [alvo])
    if _lance(S, f, alvo, k): _no_alvo(S, f, alvo, k, dict(silencia=n['silencia']) if alvo.get('mana') and alvo.get('feiticos') else dict(acerto_alvo=n['acerto_alvo'], turnos=n['turnos'])); _remate(S, f, alvo, k, 0, None, None, None)


# ---------- AS QUE SÃO SEMPRE (as passivas) ----------
@_faz('pe_mato')
def _pe_mato(S, f, k, n, quando, **x):
    """no ermo, o primeiro recuo da luta anda mais; na Plena, o golpe livre de quem o vê sair entra pior"""
    if S.get('ermo') is None or S.get('masmorra'): return 0
    if quando == 'golpe_livre': return n.get('golpe_livre') or 0
    if quando != 'passo' or f.get('uni_mato'): return 0
    f['uni_mato'] = True; L.diz(S, f"  {f['nome']} sabe por onde o mato abre (+{n['casas']} casa)"); return n['casas']


@_faz('recarga_muralha')
def _muralha(S, f, k, n, quando, **x):
    """a besta recarrega sem gastar ação, tantas vezes por luta; e mirar a fresta pede menos"""
    if quando == 'fresta': return n['fresta']
    if quando != 'recarga' or f.get('uni_recargas', 0) >= n['recargas']: return None
    f['uni_recargas'] = f.get('uni_recargas', 0) + 1; L.diz(S, f"    {f['nome']} já tem outro virote na corda"); return 0


@_faz('ps_haste_distancia')
def _passo_medido(S, a, k, n, quando, e=None, w=None, M=None, livre=None, **x):
    """na Plena, o golpe livre em quem entra no alcance da haste entra melhor (a Defesa é do classe.luta_defesa)"""
    if quando == 'golpe' and n.get('golpe_livre') and livre and _cam(S, w) == 'haste': M['ac'] += n['golpe_livre']


@_faz('mao_casa', 'ps_trad_mana')
def _mana_curta(S, f, k, n, quando, fk=None, **x):
    """a bênção (a Mão de Casa) e o feitiço miúdo da tradição (a mão que já o fez mil vezes) custam menos Mana, no mínimo 1"""
    if k == 'mao_casa': return n['mana_menos'] if TM.FEITICOS[fk]['tipo'] == 'bencao' else 0
    return n['mana_menos'] if T.FEITICOS[fk]['grau'] <= n['grau_max'] and T.FEITICOS[fk]['de'] == f.get('tradicao') else 0


@_faz('runa_volta')
def _volta_runa(S, f, k, n, quando, e=None, i=0, **x):
    """o encanto que ele gravou solta mais uma vez na mesma luta, com menos força"""
    if quando != 'encanto' or e.get('de_novo', 0) >= n['solturas_mais'] or (f.get('mana') or 0) < n['mana_custa']: return None
    e['de_novo'] = e.get('de_novo', 0) + 1; f['mana'] = (f.get('mana') or 0) - n['mana_custa']; e['carregado'] = True; e['forca_depois'] = n['forca']; L.diz(S, f"    {_nm(k)}: a runa de {e['nome']} ainda tem um traço ({'inteira' if n['forca'] == 1 else 'pela metade'})"); return True


@_faz('marca_ser')
def _marcado(S, a, k, n, quando, e=None, M=None, **x):
    """contra o ser que ele marcou e a cria dele: entra melhor, e o crítico abre mais cedo"""
    if quando == 'golpe' and _e_marcado(a, e): M['ac'] += n['acerto']; M['crit'] = min(M['crit'] or 20, n['critico_em'])
    return bool(n['sem_surpresa'] and _e_marcado(a, e)) if quando == 'surpresa' else None


def _e_marcado(a, e): m = a.get('ser_marcado'); return bool(m) and m in (e['nome'], e.get('bicho'), e.get('povo'))


@_faz('golpe_ruina', 'lua_costas', 'molde')
def _primeiro(S, a, k, n, quando, e=None, w=None, M=None, livre=None, **x):
    """o primeiro golpe da luta: na ruína, pelas costas; de noite, mais fundo; na peça que ele mesmo fez, na junta que ele conhece"""
    if quando != 'golpe' or a.get('classe_bateu') or livre: return
    if k == 'golpe_ruina': _soma(S, a, e, w, M, k, dict(costas=n['costas']) if S.get('masmorra') else dict(acerto1=n['acerto1']))
    elif k == 'lua_costas' and ('escuro' in S['tempo'] or S.get('noite')) and not _pode(S, a, k, n): unica.luta_gasta(S, a, _ch(a, k), n); L.diz(S, f"    {_nm(k)}: a lua está com {a['nome']}"); _soma(S, a, e, w, M, k, dict(acerto1=n['acerto1'], vezes=n['vezes']))
    elif k == 'molde' and _obra_dele(S, a, e) and not _pode(S, a, k, n): unica.luta_gasta(S, a, _ch(a, k), n); L.diz(S, f"    {_nm(k)}: {a['nome']} conhece a peça de {e['nome']}: foi ele quem fez"); _soma(S, a, e, w, M, k, dict(acerto1=n['acerto1'], protecao_alvo=n['protecao_alvo']))


def _obra_dele(S, a, e): q = a.get('id'); return bool(q) and any((S['itens'].get(i) or {}).get('feito_por') == q for i in [pc['item'] for pc in e['partes'].values()] + [e['arma']['item']] if isinstance(i, str))


@_faz('porta_minha')
def _porta(S, f, k, n, quando, **x):
    """em corredor ou porta, os seus não se atrapalham: o golpe com um aliado no caminho não perde acerto"""
    return bool(n['aliado_nao_atrapalha'] and (S['lugar'].get('largura') or S.get('masmorra')))


@_faz('pedra_conta')
def _pedra(S, f, k, n, quando, e=None, **x):
    """em lugar fechado, o cerco não lhe tira Defesa (na Plena, nem a um aliado colado)"""
    return bool(n['sem_flanco'] and (S['lugar'].get('largura') or S.get('masmorra'))) and (e is f or n['vale_para'] != 'ele' and _colado(e, f))


@_faz('nao_treme')
def _treme(S, f, k, n, quando, j=None, df=0, **x):
    """os dois 1 (e, na Plena, o golpe que errou por pouco) rolam de novo: a mão não treme"""
    if quando != 'dado' or not (j['falha'] and n['anula_um'] or n.get('rola_de_novo') and not j['crit'] and 0 < df - j['total'] <= 2) or _pode(S, f, k, n): return False
    unica.luta_gasta(S, f, _ch(f, k), n); L.diz(S, f"  {_nm(k)} ({n['vale_para']}): a mão de {f['nome']} não treme ({'os dois 1' if j['falha'] else 'errava por pouco'}), e o dado rola de novo"); return True


@_faz('couro_fervido')
def _fervido(S, f, k, n, quando, **x):
    """o primeiro fogo (ou veneno) que pegar nele dura menos"""
    if quando != 'fogo' or _pode(S, f, k, n): return 0
    unica.luta_gasta(S, f, _ch(f, k), n); L.diz(S, f"    {_nm(k)}: pega pouco em {f['nome']}"); return n['filete_menos']


@_faz('vigilia_brasa')
def _vigilia(S, f, k, n, quando, **x):
    """de noite ou no escuro (na Plena, também de dia), o golpe que lhe tiraria o turno pela cabeça só lhe tira a ação"""
    if quando != 'cabeca' or not ('escuro' in S['tempo'] or S.get('noite') or n.get('de_dia')) or _pode(S, f, k, n) or not n['so_perde_acao']: return None
    unica.luta_gasta(S, f, _ch(f, k), n); L.diz(S, f"    {_nm(k)}: {f['nome']} não apaga: perde só uma ação"); return True


# ---------- as que disparam sozinhas, no uso pequeno ----------
@_faz('encomenda_rei', 'mortos_falam')
def _chega_antes(S, f, k, n, quando, **x):
    """a luta começa, e o nome já fez o serviço: o soldado do reino testa a coragem; o morto que falha na Vontade não o ataca na primeira rodada"""
    if quando != 'luta_comeca': return None
    if k == 'encomenda_rei':
        es = [e for e in L.inimigos(S, f) if e.get('soldado') or 'soldado' in U.sem_acento(e['nome']) or 'guarda' in U.sem_acento(e['nome'])]
        if es and not _pode(S, f, k, n): unica.luta_gasta(S, f, _ch(f, k), n); _anuncia(S, f, k, es); [_medo(S, f, e, k, n['medo']) for e in es]
        return None
    for e in L.inimigos(S, f):
        if _maldito(S, e) and _testa(S, e, n['teste'], n['cd'], _nm(k)): _poe(S, e, k, f, n['turnos'], dict(nao_golpeia=n['nao_o_golpeia'])); L.diz(S, f"    {e['nome']} não o ataca, enquanto ele não bater")
    return None


@_faz('ferro_inimigo', 'cheiro_do_bando', 'veneno_com_dono')
def _de_quem_bate(S, f, k, n, quando, de=None, w=None, livre=False, alvo=None, **x):
    """o que acontece a quem o golpeia: a trinca na arma, o faro que hesita, a baforada"""
    if k == 'cheiro_do_bando' and quando == 'inimigo_golpeia':
        if alvo is not f or not _bicho(de) or _pode(S, f, k, n): return None
        unica.luta_gasta(S, f, _ch(f, k), n); L.diz(S, f"    {_nm(k)}: {de['nome']} cheira a pele e hesita ({n['acerto_alvo']} no acerto)".replace('-', '−')); return dict(acerto=n['acerto_alvo'])
    if quando != 'levei_golpe' or w['distancia'] or w.get('area') or _pode(S, f, k, n): return None
    if k == 'veneno_com_dono' and _colado(f, de): unica.luta_gasta(S, f, _ch(f, k), n); de['fol'] = max(0, de['fol'] - n['folego_tira']); L.diz(S, f"    {_nm(k)}: {de['nome']} leva a baforada (−{n['folego_tira']} de fôlego)")
    elif k == 'ferro_inimigo' and not de.get('bicho') and 'mãos' not in de['arma']['nome'] and not de['sem_arma']:
        unica.luta_gasta(S, f, _ch(f, k), n); it = S['itens'].get(de['arma']['item'])
        if it and it.get('dur'): L._gasta(S, de, de['arma'], max(1, int(it['dur'][0] * (1 - n['durabilidade_vezes']))))
        _poe(S, de, k, f, None, dict(dano_m=n['dano_alvo'])); L.diz(S, f"    {_nm(k)}: {f['nome']} acha a trinca: {de['arma']['nome']} bate {round(-100 * n['dano_alvo'])}% mais fraco até o fim da luta")
    return None


# ---------- O REMATE do trio e O SABOR do feito torto ----------
def _remate(S, f, e, k, d, w, parte, j):
    """a única pegou: a do trio puxa o remate do terceiro caminho; a do feito torto, o sabor do caminho de quem o fez"""
    q = _ch(f, k)
    if not q: return
    if '+' in q:
        o = U.hab(q); r = o.get('remate') if o and U.da_luta(o) else None      # (a do ofício tem o remate no ofício)
        z, m = (r['caminho'], r['numeros'][U.GRAUS[_nivel(f, k)]]) if r else (None, None)
        if r and e is None and z in COM_ALVO: f.setdefault('uni_na_mao', []).append([z, m]); L.diz(S, f"    o remate ({U.REMATES[z]['palavras'][0]}) fica na mão: vai no próximo golpe que entrar")      # (a única sem alvo: o remate acha o dele)
        elif r and (z not in COM_ALVO or e['estado'] == 'pe'): _remata(S, f, e, z, m, d, w, parte, j)
    if f['unicas'][q].get('torto'):
        for s in [s for s in f['unicas'] if s.startswith('sabor_')]:
            n = unica.luta_n(f, s); m = unica.luta_n(f, q); cu = (m.get('folego_custa') or 0, m.get('mana_custa') or 0)
            if s == 'sabor_pacto' and (not any(cu) or f['pv'] < f['pvmax'] * 0.15): continue      # (o pacto troca um preço pelo outro: sem preço a trocar, não cobra nada)
            if n.get('por') == 'uso' or not unica.luta_pode(S, f, s, n): unica.luta_gasta(S, f, s, n); f.setdefault('uni_na_mao', []).append([s, n]) if e is None and any(x in n for x in ('sangra', 'afasta', 'atordoa', 'anda_menos', 'anda')) else _sabor(S, f, e, s, n, d, w, parte, custo=cu)      # (sem alvo, o sabor do golpe espera o próximo que entrar)


COM_ALVO = ('fio', 'haste', 'peso', 'tiro', 'forja', 'comércio', 'alquimia', 'caça', 'arcano', 'verde')      # os remates que se põem em alguém


def _remata(S, f, e, z, n, d=0, w=None, parte=None, j=None):
    """o que cada caminho deixa: pouco, e sempre depois de a única pegar"""
    vivo = e is not None and e['estado'] == 'pe'; k = 'remate_' + U.sem_acento(z); L.diz(S, f"    o remate ({U.REMATES[z]['palavras'][0]})")
    if z in ('fio', 'haste', 'peso', 'tiro', 'forja', 'comércio', 'alquimia') and vivo: _no_alvo(S, f, e, k, {a: n[a] for a in ('sangra', 'anda_menos', 'derruba', 'acerto_do_aliado', 'durabilidade_alvo', 'coragem_alvo', 'acerto_alvo', 'turnos') if a in n}, d, w, parte, j)
    elif z == 'couro': _poe(S, f, k, f, n['turnos'] + 1, dict(defesa=n['defesa']))
    elif z == 'encanto': _poe(S, f, k, f, n['turnos'] + 1, dict(firmeza=n['firmeza']))
    elif z == 'caça' and vivo: _poe(S, e, k, f, 2, dict(a_vista=n['nao_se_esconde'], defesa_livre=n['acerto_livre']))
    elif z == 'coleta': f['fol'] = min(f['folmax'], f['fol'] + n['folego'])
    elif z == 'cura': g = min((g for g in L.de_pe(S, f['lado']) if L.dist(f, g) <= 1), key=lambda g: g['pv'] / g['pvmax']); q = _cura(S, g, g['pvmax'] * n['cura_pct'], f, k); L.diz(S, f"    {g['nome']} recupera {q}") if q else None      # (variedade)
    elif z == 'manha' and n['sem_golpe_livre']: q = _anda_livre(S, f, -L.frente(f), n['recua']); L.diz(S, f"    {f['nome']} sai {q} casa{_s(q)} sem golpe livre") if q else None
    elif z == 'arcano' and e is not None:
        v = next((o for o in L.inimigos(S, f) if o is not e and _colado(o, e)), None)
        if v: _raio(S, f, v, n['dano_raio'], k)
    elif z == 'fé': [_poe(S, g, k, f, n['turnos'] + 1, dict(coragem=n['coragem'])) for g in L.de_pe(S, f['lado']) if L.dist(f, g) <= 3]
    elif z == 'verde' and vivo and n['prende'] and _testa(S, e, n['teste'], n['cd'], 'a raiz', k): _poe(S, e, k, f, n['prende'], dict(preso=1)); L.diz(S, f"    {e['nome']} fica preso")
    elif z == 'pacto':
        q = _cura(S, f, d * n['cura_do_dano'], f, k) if d else 0; f['fol'] = f['fol'] if d else min(f['folmax'], f['fol'] + 1); L.diz(S, f"    {f['nome']} recupera {q}" if d else f"    {f['nome']} toma 1 de fôlego")      # (variedade)


@_faz('sabor_fio', 'sabor_haste', 'sabor_peso', 'sabor_tiro', 'sabor_couro', 'sabor_cura', 'sabor_encanto', 'sabor_manha', 'sabor_arcano', 'sabor_fe', 'sabor_verde', 'sabor_pacto')
def _sabor(S, f, e, k, n, d=0, w=None, parte=None, custo=(0, 0), **x):
    """o sabor do caminho de quem fez o feito torto: vai junto da única dele, uma vez por luta (na Plena, a cada uso)"""
    vivo = e is not None and e['estado'] == 'pe'; L.diz(S, f"    {_nm(k)}")
    if 'sangra' in n and vivo: _corre(S, f, e, k, n['sangra'], d or _medio(S, f, e))
    if ('afasta' in n or 'atordoa' in n or 'anda_menos' in n) and vivo: _no_alvo(S, f, e, k, {a: n[a] for a in ('afasta', 'atordoa', 'anda_menos', 'turnos') if a in n}, d, w, parte)
    if 'acerto' in n: _prox(S, f, k, dict(acerto=n['acerto']), None, 1)
    if 'defesa' in n: _poe(S, f, k, f, n['turnos'] + 1, dict(defesa=n['defesa']))
    if 'fecha_filete' in n: _fecha(S, f, n['fecha_filete'])
    if 'mana' in n and f.get('mana_max'): f['mana'] = min(f['mana_max'], f['mana'] + n['mana'])
    if 'solturas_mais' in n:
        for i in (f.get('encantos') or ()):
            if not i['carregado'] and not i.get('de_novo') and not i['dorme']: i['carregado'] = True; i['de_novo'] = n['solturas_mais']; break
    if 'anda' in n and vivo and L.dist(f, e) > 1: _anda_livre(S, f, 1 if e['x'] > f['x'] else -1, n['anda'])
    if 'coragem' in n: [_poe(S, g, k, f, n['turnos'] + 1, dict(coragem=n['coragem'])) for g in _perto(S, f, n, f['lado'])]
    if n.get('mana_em_pv'): f['fol'] = min(f['folmax'], f['fol'] + custo[0]); f['mana'] = min(f.get('mana_max') or 0, (f.get('mana') or 0) + custo[1]); L.diz(S, '    o sangue pagou: ' + ' e '.join(([f'{custo[0]} de fôlego'] if custo[0] else []) + ([f'{custo[1]} de Mana'] if custo[1] else [])) + ' de volta')


def ferida(S, e, parte):
    """uma ferida abriu em e: a da cabeça faz sair à toa a palavra que ele guardava na boca (luta._ferida)"""
    if parte == 'cabeça' and e.get('uni_guardada'): e['uni_guardada'] = None; L.diz(S, f"    a palavra que {e['nome']} guardava na boca sai à toa")


def grave(S, e, parte):
    """a ferida grave que abriria em e vira leve? (a Pele de Brasa; o Bolso Falso na Plena, no tronco) (luta._ferida)"""
    return bool(_passiva(S, e, 'pele_brasa', 'grave', False) or parte == 'tronco' and _passiva(S, e, 'bolso_falso', 'grave', False))


def fecha(S, e, parte):
    """a ferida leve que fecha antes de abrir (a Pele de Brasa) (luta._ferida)"""
    return bool(_passiva(S, e, 'pele_brasa', 'leve', False))


def carga(S, e, fam):
    """a barra encheu, e a carga não pega: o mestre rola de novo e aguenta; a da cabeça que lhe tiraria o turno só lhe tira a ação, a quem vigia a brasa (luta._carga)"""
    if _passiva(S, e, 'firmeza_mestre', 'carga', False): return True
    if fam == 'cabeca' and _passiva(S, e, 'vigilia_brasa', 'cabeca', False): e['atordoado'] = max(e['atordoado'], 1); return True
    return False


# ---------- QUEM AMPARA: antes do dado do golpe em `e`, o que `o` (ele, ou um dos seus) faz ----------
def _ampara(S, o, a, e, w, livre):
    """o que se põe na frente (o Por Cima de Mim), a flecha de quem vigia (o Quem Tocar Nele)"""
    out = {}; v = o.get('uni_vigia')
    if v and o['estado'] == 'pe' and v[0] == e['nome'] and v[1] > 0 and o['turnos_n'] <= v[2] and not livre:
        lw = L.arma_de(S, o); v[1] -= 1; out['acerto'] = v[4]; L.diz(S, f"  {_nm('quem_tocar_nele')}: {o['nome']} viu a mão de {a['nome']} se levantar ({v[4]} no golpe dele)".replace('-', '−'))
        if lw['distancia'] and any(x[0] is a for x in L.alvos(S, o, lw, cerco=False)): _bate(S, o, a, 'quem_tocar_nele', {}, v[3], _nm('quem_tocar_nele'))
        else: L.diz(S, f"    {o['nome']} não tem o tiro")
    if o is not e and o['estado'] == 'pe' and a['estado'] == 'pe':
        c = next((u['c'] for u in o.get('uni') or () if u['c'].get('chama') and u['ate'] >= o['turnos_n']), None)
        if c and abs(o['x'] - e['x']) <= c['chama_casas'] and (w['distancia'] or L.dist(a, o) <= max(1, w['alcance'])): out['alvo'] = o; L.diz(S, f"    {_nm('por_cima_de_mim')}: {o['nome']} se põe na frente de {e['nome']}")
    return out


def _passiva(S, f, k, quando, padrao=None, **x):
    """o que a passiva k de f diz ali (padrao: ele não a tem, ou o motor não a faz)"""
    if not f.get('unicas'): return padrao
    n = _n(f, k)
    if not n: return padrao
    r = unica.feita(k, 'luta')(S, f, k, n, quando, **x); return padrao if r is None else r


def _pedra_conta(S, e): return any(_passiva(S, o, 'pedra_conta', 'cerco', False, e=e) for o in L.de_pe(S, e['lado']) if o.get('unicas') and (o is e or _colado(o, e)))
def _tiro_da_luz(S, a):
    """(a Lamparina Acesa) o morto e o maldito que golpeia perto da luz"""
    return sum(c[2] for c in S.get('uni_luz') or () if c[3] > S['r'] and c[4] != a['lado'] and abs(a['x'] - c[0]) <= c[1] and _maldito(S, a))


# ---------- A MÃO CERTA (as ligas dos pares) ----------
def _par(k): return str((U.hab(k) or {}).get('classe') or '').partition(':')[2].split('+')
MAOS = ('fio', 'haste', 'peso', 'tiro')
def piso(p, chave):
    """(a liga da Mão Dupla) na única do par de duas armas, a mão mais baixa das duas luta como a mais alta: {o caminho da mais baixa: o acerto que falta}. (unica.ficha)"""
    ms = [m for m in _par(chave) if m in MAOS]
    if len(ms) < 2: return None
    import tabelas_habilidades as H, pessoas
    v = {m: max(pessoas._maestria(p, x) for x in H.ARTE_ARMAS[m]) for m in ms}; t = max(v.values()); return {m: t - q for m, q in v.items() if q < t} or None


@unica.faz('liga:mao_dupla', onde='luta')
def _mao_dupla(f, k, w, S):
    q = _ch(f, k); return ((f['unicas'][q].get('piso') or {}).get(_cam(S, w)) or 0) if q and f['unicas'][q].get('piso') else 0


@unica.faz('liga:troca_ligeira', onde='luta')
def _troca_certa(S, f, k, faz=False):
    """na única do par de duas armas, a ordem já traz a arma certa para a mão, sem ação: a de antes, ou a que ela pede"""
    if k not in FEITIO or f.get('bicho') or not f.get('arma2') or f['sem_arma'] or len([m for m in _par(k) if m in MAOS]) < 2: return L.arma_de(S, f)
    w = f['arma']; w2 = f['arma2']
    if _mao_nao(S, f, FEITIO[k][3], w) is None or _mao_nao(S, f, FEITIO[k][3], w2) is not None: return L.arma_de(S, f)
    if faz: _troca_arma(S, f); return L.arma_de(S, f)
    return w2


@unica.faz('liga:arma_foco', onde='luta')
def _foco_na_mao(S, f, k, b, c):
    """na única do par de arma e tradição, a arma da mão serve de foco (um degrau abaixo dela), se é melhor que o foco que ele traz"""
    w = L.arma_de(S, f); q = max(0, (w.get('cat') or 0) - 1); ms = _par(k); return b + max(0, T.BON[q] - T.BON[c]) if any(m in MAOS for m in ms) and any(m in T.TRADICOES for m in ms) and not w.get('corpo') else b


unica.faz('liga:oficio_luta', onde='luta')(_generica)      # o sabor do ofício está nos números de cada única do par, e é o executor que o põe
unica.faz('liga:golpe_rito_liga', onde='luta')(_paga_se)    # vê o acerto e só então paga: o jeito junto_se


@unica.faz('liga:luta_oficio', onde='luta')
def traz(E, pid):
    """(estado.lutador) o que a gente do mundo leva à luta para as únicas dela: a carga e a prata (o que elas gastam sai daí), a palavra na boca e as gotas que não secaram, os troféus, o ser que o marcou, as peças de bicho que veste,
    a jura que quebrou"""
    p = E['gente'][pid]; m = p.get('marca') or {}; dia = E['relogio']['dia']; d = dict(leva=dict(carga=dict(p.get('carga') or {}), prata=p.get('moedas', 0)))
    g = m.get('gotas')
    if isinstance(g, dict) and g.get('ate', 0) >= dia: d['uni_gotas'] = g['n']
    if m.get('trofeus') is not None: d['trofeus'] = list(m['trofeus'])
    elif unica.tem(p, 'cabeca_parede'): d['trofeus'] = []
    if isinstance(m.get('marca_ser'), dict) and m['marca_ser'].get('ser'): d['ser_marcado'] = m['marca_ser']['ser']
    if unica.tem(p, 'parentela'): d['pecas_fera'] = sum(1 for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') and it.get('material') in ('couro', 'osso'))
    if isinstance(m.get('seta'), dict) and m['seta'].get('ate', 0) >= dia: d['uni_seta_espera'] = m['seta']['nome']
    if m.get('perjuro', 0) >= dia: d['unica_cala'] = {'eu_jurei': True}; d['uni_perjuro'] = m['perjuro'] - dia
    if unica.tem(p, 'pele_emprestada'):                      # (a Pele Emprestada) os bichos vivos no ermo do laço, contados quando a luta abre: com menos de 2 daquele, não há de quem pedir (_pede_pele)
        l = E['lugares'].get(p['laco'].get('ermo')) if isinstance(p.get('laco'), dict) else None; bs = (l or {}).get('bichos') if isinstance(l, dict) else None
        d['uni_laco'] = dict({e: int(q) for e, q in (bs or {}).items() if e in FORMAS and isinstance(q, (int, float))}, _laco=1 if isinstance(l, dict) else 0)
    return d


def _deixa(E, S, f, pid, p):
    """o que as únicas da luta deixam no mundo: a gota no frasco, o troféu, o que ele aprendeu da frase do outro, o que o morto cobra, quem viu o fingimento, quem ficou devendo a vida, a jura quebrada"""
    ef = []; dia = E['relogio']['dia']; m = p.get('marca') or {}; de_quem = {o['nome']: o.get('id') for o in S['L']}
    vivo = lambda nm: (lambda q: q if q in E['gente'] and E['gente'][q].get('estado') == 'vivo' and next((o for o in S['L'] if o.get('id') == q), {}).get('estado') != 'morto' and not E['gente'][q].get('jogador') else None)(de_quem.get(nm))
    if 'uni_gotas' in f and f['uni_gotas'] != (m.get('gotas') or {}).get('n', 0): ef.append(['pessoa', pid, 'marca.gotas', 'poe', dict(n=f['uni_gotas'], ate=dia + f.get('uni_gotas_secam', 1) - 1) if f['uni_gotas'] else None])
    teto = _passiva(S, f, 'cabeca_parede', 'pendura', 0)
    if teto:
        ts = list(m.get('trofeus') or []); novos = [e for e in dict.fromkeys(o['bicho'] for o in S['L'] if o.get('bicho') and o['lado'] != f['lado'] and o['estado'] in ('morto', 'caido') and o.get('agressor') == f['nome']) if e not in ts][:max(0, teto - len(ts))]
        if novos: ef.append(['pessoa', pid, 'marca.trofeus', 'poe', ts + novos])
    if f.get('uni_estudo'): est = dict(m.get('estudo') or {}); [est.__setitem__(x, est.get(x, 0) + q) for x, q in f['uni_estudo'].items() if x not in (p.get('feiticos') or [])]; ef += [['pessoa', pid, 'marca.estudo', 'poe', est]] if est else []
    if f.get('uni_seta_dia') or m.get('seta'): ef.append(['pessoa', pid, 'marca.seta', 'poe', dict(nome=f['uni_seta_dia'][0], ate=dia + f['uni_seta_dia'][1]) if f.get('uni_seta_dia') else None])
    if f.get('uni_morto'):
        q, v = f['uni_morto']; ef += [['ferida', pid, 'repousa', q]] if p.get('feridas') else []
        if v: E['turno']['notas'].append(f"(só o Mestre) {p['nome']} segurou a peça do morto: esta noite sonha o que ele viveu, e o sonho responde {v} pergunta sobre o morto")
    import gente
    for nm, q in f.get('uni_viu') or (): ef += gente.lembra(E, vivo(nm), pid, 'fingiu que se rendia, no meio da luta', q) if vivo(nm) else []
    for nm in f.get('uni_favores') or (): ef += gente.lembra(E, vivo(nm), pid, 'poupou-me e cuidou da ferida que me fez: devo-lhe um favor', 2) if vivo(nm) else []
    if isinstance(f.get('uni_perjuro'), int) and m.get('perjuro', 0) < dia: ef.append(['pessoa', pid, 'marca.perjuro', 'poe', dia + f['uni_perjuro']])
    return ef


def _dia_de_luta(E, S, f, pid):
    """a única do par de arma e ofício pegou, e a luta foi vencida: naquele dia, uma vez, o ofício rende um passo a mais (quem o lê: unica_oficio, por marca.dia_de_luta)"""
    if S.get('fim') != f['lado'] or not f.get('uni_pegou'): return []
    of = next((o['dia_de_luta'] for k in f['uni_pegou'] for o in [U.hab(k)] if o and o.get('dia_de_luta')), None); return [['pessoa', pid, 'marca.dia_de_luta', 'poe', dict(oficio=of, dia=E['relogio']['dia'])]] if of else []


# ---------- FORA DA LUTA: o que as desta casa mudam no corpo, na sintonia e na bancada ----------
@unica.passiva('barriga_vazia', 'fome')
def _fome(E, p, n, **x):
    """(corpo.py) a fome demora mais a pesar nele"""
    return n['fome_limiar']


@unica.passiva('peca_mao', 'sintonia')
def _sintonia(E, p, n, **x):
    """(pessoas.ficha) a peça de lenda ocupa um lugar só na sintonia dele"""
    return n['sintonia_simples']


@unica.passiva('ferro_partido', 'conserto')
def _conserta(E, p, n, oficio=None, **x):
    """(unica_oficio.conserto) os pontos por bloco na bancada: ele sabe onde o ferro cedeu"""
    import tabelas_oficio as TO
    return round(TO.CONSERTO_BLOCO / n['blocos_vezes']) if oficio == 'forja' else 0


# ---------- A ORDEM ----------
def _da_palavra(f, palavra):
    w = U.sem_acento(palavra); return next((k for k, u in (f.get('unicas') or {}).items() if w in u['pal'] or w == k), None)


def _minha(k, fn=None): fn = fn or unica.feita(k, 'luta'); return bool(getattr(fn, 'feitio', False)) and _b(k) in FEITIO      # a que este arquivo faz (as provas do núcleo põem outra no lugar)
def _forma(f, o, pal):
    if _b(o['chave']) == 'virote_guardado': return f'fazer {pal} em ALVO se avança|lança|recua|golpeia'
    fixas, solta = U.formas(o); ch = _ch(f, _b(o['chave'])); tem = (unica.luta_n(f, ch).get('opcoes') if ch else None) or {}; fixas = tuple(x for x in fixas if not tem or x in tem)      # (só as escolhas do DEGRAU dele: a Pele Emprestada da Recebida mostrava `corça|javali|lobo|urso`, e o javali e o urso são dos degraus de cima)
    q = FEITIO.get(_b(o['chave']), ('?',))[0]; alvo = {'ini': ' em ALVO', 'ini2': ' em ALVO [e ALVO]', 'ali': ' [em ALIADO]', 'soali': ' em ALIADO', 'quem': ' em ALVO' + (' | casa N' if _b(o['chave']) in LE_CASA else ''), 'caido': ' em ALIADO', 'casa': ' casa N', 'si': '', 'nada': '', '-': ' [em ALVO]'}.get(q, ' [em ALVO]')
    return f"fazer {pal}" + (f" {'|'.join(fixas + (('NOME',) if solta else ()))}" if fixas or solta else '') + alvo


def _le(S, f, o, pal, r):
    """o resto da ordem → (o COMO, os alvos (um, ou dois: `em A e B`), a casa). Recusa o que não se lê, com a forma certa"""
    fixas, solta = U.formas(o); forma = f"a ordem é `{f['nome']}: {_forma(f, o, pal)}`"
    i = next((i for i, w in enumerate(r) if U.sem_acento(w) in U.LIGA and not (U.sem_acento(w) == 'de' and 'em' in r[i:])), len(r)); como = ' '.join(r[:i]) or None; r = r[i:]
    if como:
        fixa = next((x for x in fixas if U.sem_acento(x) == U.sem_acento(como)), None)
        if not fixa and not solta: sys.exit(f'{o["nome"]}: não entendi "{como}": {forma}')
        como = fixa or como
    if r and U.sem_acento(r[0]) != 'casa': r = r[1:]; r = r or sys.exit(f'{o["nome"]}: falta o alvo: {forma}')
    if not r: return como, [], None
    if U.sem_acento(r[0]) == 'casa' or len(r) == 1 and r[0].lstrip('-').isdigit():
        if not r[-1].lstrip('-').isdigit() or len(r) > 2: sys.exit(f'{o["nome"]}: qual casa? {forma}')
        return como, [], int(r[-1])
    vivos = [x for x in S['L'] if x['estado'] in ('pe', 'caido')]; acha = lambda t: f if U.sem_acento(t) == 'si' else next((x for x in vivos if x['nome'].lower() == t.lower()), None)
    t = ' '.join(r); g = acha(t)
    if g: return como, [g], None
    for j in range(1, len(r) - 1):                          # dois alvos: `em Rui e Ana`
        if r[j] == 'e' and acha(' '.join(r[:j])) and acha(' '.join(r[j + 1:])): return como, [acha(' '.join(r[:j])), acha(' '.join(r[j + 1:]))], None
    sys.exit(f'{o["nome"]} em quem? Não há "{t}" na luta: {", ".join(x["nome"] for x in vivos if x["estado"] == "pe")}')


def desarma(S, f, resto):
    """`sem PALAVRA` e `com PALAVRA` em qualquer ordem desarmam e rearmam a que dispara sozinha (o "deixa ir" é o de quem segura quem foge). Devolve a ordem sem elas"""
    pal = resto.split(); out = []; i = 0
    if resto.strip().lower() == 'deixa ir' and _ch(f, 'golpe_orcs'): pal = ['sem', U.palavras(U.hab('golpe_orcs'))[0] if U.palavras(U.hab('golpe_orcs')) else 'golpe_orcs']
    while i < len(pal):
        k = _da_palavra(f, pal[i + 1]) if pal[i] in ('sem', 'com') and i + 1 < len(pal) else None
        if k: f.setdefault('unica_cala', {})[k] = pal[i] == 'sem'; L.diz(S, f"  {f['nome']}: {U.hab(k)['nome']} {'des' if pal[i] == 'sem' else ''}{'armado' if U.hab(k)['nome'].startswith('o ') else 'armada'}"); (f.get('uni_sempre') or {}).pop(k, None) if pal[i] == 'sem' else None; i += 2
        else: out.append(pal[i]); i += 1
    return ' '.join(out)


def _completa(S, f, k, n, als, ordem_=None, como=None):
    """o alvo que a ordem não disse: o da ordem de antes, o único que há, ou ele mesmo"""
    q = FEITIO[k][0]
    if q == 'ini2' and len(als) == 1 and n.get('vale_para') == 'dois alvos':      # (as Duas na Corda, até a Firmada) cada flecha num homem: quem disse um só leva a segunda no outro inimigo mais perto (o registro diz os dois)
        o = min((e for e in L.inimigos(S, f) if e is not als[0]), key=lambda e: (L.dist(f, e), e['nome']), default=None); return als + [o] if o else als
    if als or q in ('si', 'nada', 'casa', '-'): return als
    if q == 'ali': return [f]
    if q == 'caido': cs = [g for g in S['L'] if g['lado'] == f['lado'] and g['estado'] == 'caido']; return cs if len(cs) == 1 else []
    if q == 'soali': cs = [g for g in L.de_pe(S, f['lado']) if g is not f]; return cs if len(cs) == 1 else []
    a = L.por_nome(S, (ordem_ or {}).get('alvo') or '')
    if a and a['estado'] == 'pe' and a['lado'] != f['lado']: return [a]
    es = L.inimigos(S, f); return es if len(es) == 1 else []


def ordem(S, f, resto):
    """a ordem do jogador é de uma única dele? True: é, e está dada (conferida inteira, antes de qualquer dado). False: não é (segue o habilidade.ordem)"""
    _luta(); pal = resto.split()
    if len(pal) < 2 or pal[0] != 'fazer': return False
    if pal[1] == 'remate': return _ordem_remate(S, f, pal[2:])
    k = _da_palavra(f, pal[1])
    if not k: return False
    o = U.hab(k); minha = _minha(k); post = pal.pop() if pal[-1] in T.POSTURAS and len(pal) > 2 and pal[-1] not in U.formas(o)[0] else None; semp = pal.pop() if len(pal) > 2 and pal[-1] == 'sempre' else None
    r = pal[2:]; w0 = None
    if _b(k) == 'virote_guardado': w0 = next((x for x in r if x in MOVES), None); r = [x for x in r if x not in MOVES and x != 'se']
    if _b(k) == 'passo_raio' and r and U.sem_acento(r[0]) == 'ate' and len(r) > 1: r = r if U.sem_acento(r[1]) == 'casa' or r[1].lstrip('-').isdigit() else ['em'] + r[1:]; r = r[1:] if U.sem_acento(r[0]) == 'ate' and U.sem_acento(r[1]) == 'casa' else r
    como, alvos, casa = _le(S, f, o, pal[1], r); antes = S['ordens'].get(f['nome']); antes = antes.get('antes') if antes and antes.get('acao') in ('fazer', 'unica', 'atar', 'animar', 'sede', 'dobrar', 'puxar') else antes; n = unica.luta_n(f, k); m = None
    if FEITIO.get(_b(k), ('', '', ''))[2] == 'passiva' and minha or o.get('quando') == 'passiva' and not U.palavras(o): sys.exit(f"{o['nome']} vale por si, sem ordem na luta" + (f" (a ordem é de fora: `{o['ordem']}`)" if o.get('ordem') else '') + '. Nada rolou.')      # (a equipe, acertos) era aceita e não fazia nada, calada (a Mão de Casa e o feitiço miúdo quebravam o programa no meio da rodada)
    if casa is not None and FEITIO.get(_b(k), ('',))[0] != 'casa' and _b(k) not in LE_CASA: sys.exit(f"{o['nome']} não vai numa casa: a ordem é `{f['nome']}: {_forma(f, o, pal[1])}`. Nada rolou.")      # (a equipe, acertos) a casa dita não valia nada, e a mesa não dizia
    if minha:
        b = _b(k); como = w0 or como
        if b == 'estacas_na_lama' and casa is None and not alvos: casa = f['x'] + L.frente(f)      # (a equipe, acertos) o livro diz `fazer estacas`: na casa da frente
        if FEITIO[b][2] == 'reage' or b == 'palavra_engolida' and not r: por = _so_por(f, b, o, pal[1], alvos); f.setdefault('unica_cala', {})[k] = False; f.setdefault('uni_arma', {}).update({b: SEMPRE} if b == 'amanha_eu_pago' else {}); L.diz(S, f"  {f['nome']}: {o['nome']} {'armado' if o['nome'].startswith('o ') else 'armada'}{por}"); return True      # (a equipe, acertos) o `por`: a quem ela foi guardada
        alvos = alvos if casa is not None and b in LE_CASA else _completa(S, f, b, n, alvos, antes, como); w = _troca_certa(S, f, b); w0, f['arma'] = f['arma'], w if w is f.get('arma2') else f['arma']
        try: m = _nao(S, f, b, n, alvos, casa, como)
        finally: f['arma'] = w0
        if m == LONGE: m = None
        elif m: m += f' (a ordem é `{_forma(f, o, pal[1])}`)' if 'em quem' in m or 'que casa' in m else ''
    else: m = unica.luta_pode(S, f, k, alvo=alvos[0] if alvos else None)
    if m: sys.exit(m + '. Nada rolou.')
    p = S['ordens'].get(f['nome']); post = post or (antes or {}).get('postura')      # (a postura da ordem de golpe vale também na ação em que a única sai: `atacar Fulano defensiva` e, junto, `fazer casaco`)
    nova = dict(acao='unica', unica=k, como=como, alvos=[x['nome'] for x in alvos], casa=casa, antes=antes, dada=_momento(S), **({'postura': post} if post else {}), **({'sempre': True} if semp else {}))
    if isinstance(p, dict) and p.get('acao') == 'unica' and p.get('remate') and p.get('dada') == nova['dada']: _com_remate(S, f, nova, p); return True      # (a equipe, acertos) escrita junto do remate: valem as duas
    if isinstance(p, dict) and p.get('acao') == 'unica' and (p.get('unica') != k or p.get('remate')): larga(S, f, p, 'a ordem nova tomou o lugar dele' if p.get('remate') else 'é uma `fazer` de cada vez, e a segunda tomou o lugar da primeira')      # (a primeira sumia calada)
    elif isinstance(p, dict) and p.get('acao') == 'unica' and any(p.get(q) != nova[q] for q in ('como', 'alvos', 'casa')): larga(S, f, p, 'é a mesma técnica dita de novo, em outro alvo ou de outro jeito, e vale a última')      # (a equipe, acertos)
    f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = nova; return True


ESCOLHE = {'licao_virada': False, 'minha_conta': True}      # (a equipe, acertos) as que disparam sozinhas e o livro deixa escolher por quem: um dos seus (True) ou um inimigo (False)
def _so_por(f, b, o, pal, alvos):
    """(a equipe, acertos) `fazer licao em ALVO` "espera por um só" e `fazer conta em ALIADO` "escolhe por quem": o livro o dizia, e o nome dito não valia nada. Sem nome, volta a valer para quem vier"""
    (f.get('uni_por') or {}).pop(b, None); q = alvos[0] if alvos else None
    if not q: return ''
    if b not in ESCOLHE: return ' (dispara sozinha, com quem vier: nela não se escolhe em quem)'
    if q is f or (q['lado'] == f['lado']) != ESCOLHE[b]: sys.exit(f"{o['nome']}: {'é por um dos seus' if ESCOLHE[b] else 'é contra um inimigo'}: a ordem é `{f['nome']}: fazer {pal} em {'ALIADO' if ESCOLHE[b] else 'ALVO'}`. Nada rolou.")
    f.setdefault('uni_por', {})[b] = q['nome']; return f", só {'por' if ESCOLHE[b] else 'contra'} {q['nome']} enquanto estiver de pé (`fazer {pal}`, sem nome, volta a valer para quem vier)"


def _por_outro(S, f, k, q):
    """a que dispara sozinha está guardada para outro, que ainda está de pé?"""
    nm = (f.get('uni_por') or {}).get(k); o = L.por_nome(S, nm) if nm and nm != q['nome'] else None; return bool(o) and o['estado'] == 'pe'


MOVES = {'avança': 'inimigo_chega', 'avanca': 'inimigo_chega', 'lança': 'inimigo_lanca', 'lanca': 'inimigo_lanca', 'recua': 'inimigo_recua', 'golpeia': 'inimigo_golpeia'}      # o que o Virote Guardado espera


def _ordem_remate(S, f, r):
    """(o trio, na Plena) `fazer remate em ALVO`: o remate do terceiro caminho, solto: 1 ação e 1 de fôlego, uma vez por luta"""
    k = next((k for k in f['unicas'] if '+' in k and _nivel(f, k) == 2 and (U.hab(k) or {}).get('remate')), None)
    if not k: sys.exit(f"{f['nome']} não tem remate para soltar (só o trio, na Plena). Nada rolou.")
    if f.get('uni_remate'): sys.exit('O remate já foi solto nesta luta. Nada rolou.')
    if f['fol'] < 1: sys.exit('O remate pede 1 de fôlego. Nada rolou.')
    como, als, casa = _le(S, f, U.hab(k), 'remate', r); als = als or _completa(S, f, 'faro_sangue', {}, [], S['ordens'].get(f['nome'])); 
    if not als or als[0]['lado'] == f['lado'] or als[0]['estado'] != 'pe' or L.dist(f, als[0]) > max(1, L.arma_de(S, f)['alcance']): sys.exit('O remate é em um inimigo ao alcance da arma. Nada rolou.')
    f['controla'] = True; ant = S['ordens'].get(f['nome']); nova = dict(acao='unica', unica=k, como='remate', alvos=[als[0]['nome']], casa=None, antes=ant.get('antes') if ant and ant.get('acao') in ('fazer', 'unica') else ant, remate=True, dada=_momento(S))
    if ant and ant.get('acao') == 'unica' and not ant.get('remate'):      # (a equipe, acertos) a única que esperava a vez sumia calada debaixo do remate: escritas juntas (ou a que não gasta ação e pode sair já), valem as duas; senão, o registro diz
        if fica(S, f, ant): _com_remate(S, f, ant, nova); return True
        larga(S, f, ant, 'o remate tomou o lugar dela (ela gasta a ação, ou ainda tinha de chegar ao alvo; para as duas, escreva-as juntas)')
    S['ordens'][f['nome']] = nova; return True


def _com_remate(S, f, u, r):
    """(a equipe, acertos) A ÚNICA `u` E O REMATE `r` NA MESMA FILA: primeiro a que não gasta ação; as duas gastando, o remate depois dela (é o fecho). Debaixo das duas, a ordem que fica"""
    baixo = next((x for x in (u.get('antes'), r.get('antes')) if isinstance(x, dict) and x.get('acao') != 'unica'), None)
    r['antes'] = baixo; u['antes'] = r; f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = u


# ---------- A DECISÃO: a ordem do jogador; o juízo de quem ele não comanda ----------
def _momento(S): return [S['r'], len(S['fila'])]      # o momento da luta entre dois passos: as ordens escritas juntas (o mesmo `luta roda`) têm a mesma marca; a luta andou, a marca é outra


def fica(S, f, p):
    """(o luta.ordem pergunta, quando chega outra ordem de quem o jogador comanda) a única que ele mandou e AINDA NÃO SAIU fica na frente, e a ordem nova passa a ser a que vale depois dela (o `antes`)?
    Fica a que vai JUNTO da ordem nova: a escrita na mesma leva (`Pim: fazer casaco` e `Pim: atacar Fulano`, em qualquer ordem de escrita: a segunda apagava a primeira, calada), e a que não gasta ação
    e pode sair já (ela ficou esperando o turno dele, e a ordem da parada seguinte a apagava). A que gasta a ação, ou que ainda tem de andar até o alvo, cede à ordem que veio DEPOIS de a luta andar
    (o jogador mudou de ideia): aí o `larga` diz que ela ficou sem efeito"""
    _luta()
    if not isinstance(p, dict) or p.get('acao') != 'unica' or p.get('unica') not in (f.get('unicas') or {}): return False
    if p.get('dada') == _momento(S): return True
    k = p['unica']; n = unica.luta_n(f, k); b = _b(k)
    if p.get('remate') or not _minha(k) or (n.get('acao') or 0): return False
    als = [x for x in (L.por_nome(S, nm) for nm in p.get('alvos') or []) if x]; w = _troca_certa(S, f, b); w0, f['arma'] = f['arma'], w if w is f.get('arma2') else f['arma']
    try: return _nao(S, f, b, n, als, p.get('casa'), p.get('como')) != LONGE
    finally: f['arma'] = w0


def larga(S, f, p, porque):
    """a única que o jogador tinha mandado e que outra ordem tirou do lugar antes de ela sair: o registro diz (ela sumia calada)"""
    _luta(); k = p['unica']; pal = 'remate' if p.get('remate') else (((f.get('unicas') or {}).get(k) or {}).get('pal') or [k])[0]
    L.diz(S, f"  {f['nome']}: a ordem `fazer {pal}` ({'o remate' if p.get('remate') else _nm(_b(k))}) ficou sem efeito: {porque}")


def _volta_antes(S, f, o):
    if o.get('antes'): S['ordens'][f['nome']] = o['antes']
    else: S['ordens'].pop(f['nome'], None)


def decide(S, f, o, pagou):
    """a ação de f é uma única? ('unica', chave, [alvos], casa, como), ('anda', ...) até o alvo dela, ou None. A ordem do jogador; e a escolha de quem ele não comanda (o robô, o rival, a gente do mundo).
    A que NÃO GASTA AÇÃO (sem `acao` no degrau, ou 0) acontece aqui mesmo, e ele segue para a ação de sempre: é assim que ela vai junto da ordem de golpe (a de antes, que volta a valer)"""
    S['uni_vez'] = f['nome']; _luta()
    if not f.get('controla'): return _robo(S, f) if any(_minha(k) for k in f['unicas']) else None
    if o.get('acao') != 'unica': return _de_sempre(S, f, o)
    k = o['unica']; als = [x for x in (L.por_nome(S, nm) for nm in o.get('alvos') or []) if x]; n = unica.luta_n(f, k); b = _b(k); minha = _minha(k); ac = ('unica', k, o.get('alvos') or [], o.get('casa'), o.get('como'))
    if o.get('remate'):
        if f.get('_a_mais'): return None                    # (a equipe, acertos) a ação a mais do esforço só golpeia: o remate espera o turno que vem (saía da fila sem se fazer, calado)
        _volta_antes(S, f, o); e = als[0] if als else None      # (a equipe, acertos) o alvo é conferido de novo na hora: o que caiu ou saiu do alcance não leva o remate, e a mesa diz (ele fica para a próxima ordem)
        if e is None or e['estado'] != 'pe' or L.dist(f, e) > max(1, L.arma_de(S, f)['alcance']) or f['fol'] < 1:
            m = 'falta 1 de fôlego' if e is not None and e['estado'] == 'pe' and f['fol'] < 1 else f"{(o.get('alvos') or ['o alvo'])[0]} não está mais ao alcance"; L.diz(S, f"  {f['nome']}: o remate não saiu ({m}); não foi gasto"); L._para(S, f, f"o remate de {f['nome']} não saiu: {m}", so_controlado=True); return None
        return ac
    if minha: _troca_certa(S, f, b, True); m = _nao(S, f, b, n, als, o.get('casa'), o.get('como'))
    else: m = unica.luta_pode(S, f, k, alvo=als[0] if als else None)
    if minha and (m is None or m == LONGE) and (n.get('acao') or 0) > f.get('_uni_ra', 2): return None      # pede o turno inteiro: espera o próximo, e por ora vale a ordem de antes
    if m == LONGE:
        e = als[0]; dx = L._rumo(S, f, L.arma_de(S, f), e) if e['lado'] != f['lado'] else 1 if e['x'] > f['x'] else -1
        if dx and (L._livre(S, f, f['x'] + dx, True) if e['lado'] != f['lado'] else True): return ('anda', dx, dx == -L.frente(f), e)
        m = f"{_nm(b)}: não há caminho até {e['nome']}"
    _volta_antes(S, f, o)
    if m: L.diz(S, f"  {f['nome']}: {m}"); L._para(S, f, f"a ordem de {f['nome']} não pôde: {m}", so_controlado=True) if minha else None; return None
    if o.get('sempre'): f.setdefault('uni_sempre', {})[k] = [o.get('alvos') or [], o.get('casa'), o.get('como')]
    if not (n.get('acao') or 0):
        faz(S, f, ac)
        if S.get('magia'): __import__('magia').sem_ordem(S, f)      # (a equipe, leitura) O MAGO NÃO ANDA SOZINHO (40.8): mandada só a única, ele ia ao inimigo bater de adaga com a vez que sobrava
        return None
    return ac


def _de_sempre(S, f, o):
    """`sempre`: a que pode de novo sai sozinha, uma por turno, no alvo da ordem de agora"""
    for k, (nomes, casa, como) in list((f.get('uni_sempre') or {}).items()):
        if f.get('uni_sp') == [f['turnos_n'], k] or (f.get('unica_cala') or {}).get(k) or o.get('acao') in ('recuar', 'folego'): continue
        b = _b(k); minha = _minha(k); n = unica.luta_n(f, k); als = [x for x in (L.por_nome(S, nm) for nm in nomes) if x and x['estado'] == 'pe'] or minha and _completa(S, f, b, n, [], o, como) or [e for e, _ in L.alvos(S, f, L.arma_de(S, f), cerco=False)][:1]
        if (n.get('acao') or 0) > f.get('_uni_ra', 2) or (_nao(S, f, b, n, als, casa, como) if minha else unica.luta_pode(S, f, k, alvo=als[0] if als else None)): continue      # (a equipe, acertos) a que não é deste arquivo (a do núcleo, a da gente) quebrava aqui
        f['uni_sp'] = [f['turnos_n'], k]; ac = ('unica', k, [x['nome'] for x in als], casa, como)
        if n.get('acao'): return ac
        faz(S, f, ac)
    return None


def faz(S, f, ac):
    """a única acontece. Devolve as ações A MAIS que ela gastou (as do número `acao` além da deste passo, e as que a função disser). A função recebe quando='ordem' e x: alvo (o lutador ou None), alvos
    (todos), casa, como. A deste arquivo já chega paga (a que espera, ou só se paga no acerto, se paga depois)"""
    k = ac[1]; n = unica.luta_n(f, k); fn = unica.feita(k, 'luta'); als = [x for x in (_luta().por_nome(S, nm) for nm in ac[2]) if x]; S['uni_vez'] = f['nome']
    if ac[4] == 'remate' and '+' in k and f.get('uni_remate') is None and _b(k) in FEITIO and als: f['uni_remate'] = True; f['fol'] -= 1; r = U.hab(k)['remate']; L.diz(S, f"  {f['nome']}: o REMATE ({r['palavra']}) em {als[0]['nome']}"); _remata(S, f, als[0], r['caminho'], r['numeros']['plena'], _medio(S, f, als[0]), L.arma_de(S, f), None, None); return 0
    if not fn: return 0
    if not _minha(k, fn): r = fn(S, f, k, n, 'ordem', alvo=als[0] if als else None, alvos=als, casa=ac[3], como=ac[4])
    else:
        b = _b(k); ft = FEITIO[b]
        if ft[2] not in ('arma', 'reage', 'junto_se') and not (b == 'troco' and ac[4] == 'junta'): _gasta(S, f, b, n)
        if b not in (f.get('uni_pegou') or ()): f.setdefault('uni_pegou', []).append(k)
        r = fn(S, f, b, n, 'ordem', alvo=als[0] if als else None, alvos=als, casa=ac[3], como=ac[4])
    return max(0, (n.get('acao') or 0) - 1) + (r if isinstance(r, int) and not isinstance(r, bool) else 0)


# ---------- O JUÍZO (o robô, o rival, o bando, a gente do mundo) ----------
FORA_DO_ROBO = set()        # as que o robô não sabe usar (hoje, nenhuma)
def _vai_fazer(S, e):
    """o que e deve fazer no turno dele (a leitura de quem aponta): lança, golpeia ou avança"""
    if e['chao'] or e['atordoado'] or e['fugiu']: return None
    if e.get('feiticos') and (e.get('mana') or 0) >= 2: return 'lança'
    w = L.arma_de(S, e); return 'golpeia' if not (w['distancia'] and e['recarga'] > 0) and L.alvos(S, e, w, cerco=False) else None if w['distancia'] else 'avança'


SO_DE_APERTO = ('ja_morri', 'barriga_vazia', 'bebe_do_meu')      # o que cobra depois: só quando o aperto é de verdade
def _vale(k): p = U.hab(k).get('pontos_estimados'); p = list(p.values()) if isinstance(p, dict) else p; return (sum(p) / len(p) if isinstance(p, (list, tuple)) else p) or 3


def _robo(S, f):
    if f['chao'] or f.get('canaliza') or f['estado'] != 'pe' or f['fugiu'] or f.get('acuado'): return None
    if (any(_armada(f, k) for k in GOLPE_NA_CHEGADA if k in f['unicas']) or any(c['k'] == 'estacas_na_lama' and c['de'] == f['nome'] and any((x - f['x']) * L.frente(f) > 0 for x in c['x']) for c in S.get('uni_chao') or ())) and not L.alvos(S, f, L.arma_de(S, f), cerco=False) and any(not L.arma_de(S, e)['distancia'] for e in L.inimigos(S, f)): return ('espera',)      # quem fincou as estacas, ou firmou a ponta para quem vem, não corre: espera
    t = f['turnos_n']; u = f.get('uni_t'); u = f['uni_t'] = u if u and u[0] == t else [t, 0, 0]; es = L.inimigos(S, f)
    if not es or u[1] and u[2]: return None
    cs = []
    for q in f['unicas']:
        k = _b(q)
        if k not in FEITIO or k in FORA_DO_ROBO or FEITIO[k][2] in ('passiva', 'reage') or not _minha(q): continue
        n = unica.luta_n(f, q); ac = n.get('acao') or 0
        if S.get('boca') and __import__('sombra').tira_do_lugar(S, f, k, n): continue      # (a equipe, sombra) quem segura a boca da escada não usa, por conta própria, a que o tira do lugar
        if u[2 if ac else 1] or ac > f.get('_uni_ra', 2) or (n.get('pv') or 0) < 0 and f['pv'] < f['pvmax'] * 0.45: continue
        _troca_certa(S, f, k); r = _julga(S, f, k, n, es)
        if r and _nao(S, f, k, n, r[0], r[1], r[2]) is None: cs.append((_vale(q), q, r))
    for v, q, (als, casa, como) in sorted(cs, key=lambda c: (-c[0], c[1])):
        n = unica.luta_n(f, q); ac = n.get('acao') or 0
        if u[2 if ac else 1] or ac and _nao(S, f, _b(q), n, als, casa, como): continue
        u[2 if ac else 1] = 1; x = ('unica', q, [e['nome'] for e in als], casa, como)
        if ac: return x
        faz(S, f, x)
        if S['fim'] or f['estado'] != 'pe': return ('espera',)
        if FEITIO[_b(q)][2] in ('junto', 'junto_se') and als and als[0]['estado'] == 'pe' and f['fol'] >= L.arma_de(S, f)['folego']: return ('golpe', als[0])
    return None


def _julga(S, f, k, n, es):
    """quando rende: ([os alvos], a casa, o como), ou None"""
    quem, alc, jeito, pede = FEITIO[k]; w = L.arma_de(S, f); al = [e for e, _ in L.alvos(S, f, w, cerco=False)] if not (w['distancia'] and f['recarga'] > 0) else []; a = _alc(S, f, k, n); ali = [g for g in L.de_pe(S, f['lado']) if g is not f]; perto = min(L.dist(f, e) for e in es)
    if k in JUIZO: return JUIZO[k](S, f, n, es, al, ali, perto)
    if jeito in ('golpe', 'junto', 'junto_se'):
        if jeito != 'golpe' and not al: return None
        if f['fol'] < max(w['folego'], n.get('folego_custa') or 0): return None
        cs = [e for e in (es if alc != 'arma' else al) if L.dist(f, e) <= a and _alvo_nao(S, f, e, k, pede, n) is None and (e['pv'] > e['pvmax'] * 0.25 or n.get('dano', 0) > 1)]
        if quem == 'ini2' and len(cs) >= 2: return sorted(cs, key=lambda e: e['pv'])[:2], None, None
        e = _melhor(f, cs); return ([e], None, next(iter(n['opcoes'])) if 'opcoes' in n else None) if e else None
    if jeito == 'efeito':
        cs = [e for e in es if L.dist(f, e) <= a and _alvo_nao(S, f, e, k, pede, n) is None and e['pv'] > e['pvmax'] * 0.3 and not _tem(e, k)]
        if 'mana_tira' in n: cs = [e for e in cs if e.get('mana')]
        if 'pv_abaixo' in n: cs = [e for e in es if L.dist(f, e) <= a and _alvo_nao(S, f, e, k, pede, n) is None and e['pv'] <= e['pvmax'] * n['pv_abaixo']]
        if 'sem_folego' in n or 'folego_tira' in n: cs = [e for e in cs if 'sem vida' not in (e.get('tracos') or ())]
        e = max(cs, key=lambda e: (e['nivel'], e['pv']), default=None); return ([e], None, None) if e else None
    if jeito == 'seus':
        if set(n) & {'cura_pct', 'fecha_filete', 'cura_por_rodada'} and k != 'ponto_escrito':
            cs = [g for g in [f] + ali if L.dist(f, g) <= a and (g['pv'] < g['pvmax'] * 0.6 or len(g['filetes']) + bool(g['sangra']) > 0 and g['pv'] < g['pvmax'] * 0.85)]
            if quem == 'soali': cs = [g for g in cs if g is not f]
            g = min(cs, key=lambda g: g['pv'] / g['pvmax'], default=None); return ([g], None, None) if g and (perto > 1 or g['pv'] < g['pvmax'] * 0.45) else None
        if 'tira_estados' in n or 'de_pe' in n or 'medo_desce' in n:
            cs = [g for g in [f] + ali if L.dist(f, g) <= a and (_travado(S, g) and ('tira_estados' in n or 'de_pe' in n) or g['abalado'] and 'medo_desce' in n) and not (quem == 'soali' and g is f)]; return (cs[:1] if quem != 'nada' else [], None, None) if cs else None
        if k in SO_DE_APERTO: return ([f] if quem != 'nada' else [], None, None) if f['pv'] < f['pvmax'] * 0.6 and perto <= max(1, w['alcance']) or 'folego' in n and f['fol'] < f['folmax'] * 0.3 else None
        if 'folego' in n and not set(n) & {'defesa', 'acerto', 'dano', 'sem_deslocar'}: g = min((g for g in [f] + ali if L.dist(f, g) <= a and not (quem == 'soali' and g is f)), key=lambda g: g['fol'] / max(1, g['folmax']), default=None); return ([g], None, None) if g and g['fol'] < g['folmax'] * 0.4 else None
        if quem == 'soali': g = next((g for g in ali if L.dist(f, g) <= a and any(_colado(g, e) for e in es)), None); return ([g], None, None) if g else None
        if 'defesa_de_longe' in n or 'cobertura' in n: return ([f], None, None) if any(L.arma_de(S, e)['distancia'] for e in es) else None
        if 'recua' in n: return ([f], None, None) if f['pv'] < f['pvmax'] * 0.35 and perto <= 1 and w['distancia'] else None
        return ([f] if quem in ('ali', 'si') else [], None, None) if perto <= max(2, w['alcance']) else None
    if jeito == 'aura': c = n['casas']; return ([], None, next(iter(n['opcoes'])) if 'opcoes' in n else None) if perto <= 4 and (any(L.dist(f, g) <= c for g in ali) or not ali and set(n) & {'defesa', 'dano', 'acerto', 'opcoes'}) and not any(x['de'] == f['nome'] and (x['k'] == k or k in UMA_VOZ and x['k'] in UMA_VOZ) for x in S.get('uni_auras') or ()) else None
    if jeito == 'todos': q = [e for e in es if L.dist(f, e) <= (n.get('casas') if isinstance(n.get('casas'), int) else a) and e.get('moral') != 'firme']; return ([], None, None) if len(q) >= min(2, len(es)) else None
    if jeito == 'chao':
        v = [e for e in es if L.dist(f, e) >= 2] or (es if n.get('folego_tira_por_turno') else [])
        if not v: return None
        e = min(v, key=lambda e: L.dist(f, e)); dx = L.frente(f); casa = e['x'] if n.get('folego_tira_por_turno') or 'mana_a_mais' in n else max(f['x'] + 1, e['x'] - 1) if dx > 0 else min(f['x'] - 1, e['x'] + 1); q = n.get('linha') or 1
        return ([], casa, None) if abs(casa - f['x']) <= a and not any(abs(g['x'] - casa) <= (q if isinstance(q, int) else 1) for g in [f] + ali if n.get('pega_os_seus')) and ('mana_a_mais' not in n or any(e.get('mana') for e in es)) and ('acerto_malditos' not in n or any(_maldito(S, e) for e in es)) else None
    if jeito == 'arma':
        if k == 'guarda_do_caido': c = next((g for g in S['L'] if g['lado'] == f['lado'] and g['estado'] == 'caido' and L.dist(f, g) <= n['casas'] and max(g['morte']) < 3), None); return ([c], None, None) if c and not f.get('uni_caido') else None
        if _armada(f, k): return None
        if k == 'casaco_vazio': return [], None, None
        vem = any(2 <= L.dist(f, e) - max(1, w['alcance'] if not w['distancia'] else 1) + 1 <= 4 and not L.arma_de(S, e)['distancia'] for e in es); return ([], None, None) if vem and (not al or not n.get('acao')) else None
    if quem in ('ini', 'ini2'): e = _melhor(f, [e for e in es if L.dist(f, e) <= a and _alvo_nao(S, f, e, k, pede, n) is None and e['pv'] > e['pvmax'] * 0.3]); return ([e], None, next(iter(n['opcoes'])) if 'opcoes' in n else None) if e else None
    if quem == 'ali': return [f], None, next(iter(n['opcoes'])) if 'opcoes' in n else None
    return ([], None, None) if perto <= 2 else None


def _melhor(f, cs): return next((e for e in cs if e['nome'] == f['agressor'] and e['pv'] < e['pvmax'] * 0.8), None) or min(cs, key=lambda e: (e['pv'] / e['pvmax'], e['nome']), default=None)
def _que_pele(S, f, n, al, ali):
    """(a equipe, catálogo) a pele que o robô pede agora: o lobo com a presa cercada ou ferida, o urso, o javali de perto, a corça só a quem fere de longe; nunca a que já veste. None: espera"""
    longe = L.arma_de(S, f)['distancia'] or bool(f.get('feiticos')); quer = (['lobo'] if ali or any(presa_facil(e, n['opcoes']['lobo'].get('pv_abaixo')) for e in al) else []) + ['urso'] + (['corça'] if longe else ['javali'])
    c = next((b for b in quer if b in n['opcoes'] and not _tem(f, f'pele_emprestada:{b}')), None); return ([], None, c) if c else None
def _cercado(S, f, q=2): return sum(1 for e in L.inimigos(S, f) if L.dist(f, e) <= 2) >= q
_SI = ([], None, None)
JUIZO = {                   # o juízo próprio de quem o jeito não cobre
    'linha_no_chao': lambda S, f, n, es, al, ali, p: _SI if p <= 2 and not L.arma_de(S, f)['distancia'] else None,
    'convite': lambda S, f, n, es, al, ali, p: _SI if p <= 1 and not L.arma_de(S, f)['distancia'] and f['pv'] > f['pvmax'] * 0.4 and f['reac'] > 0 else None,
    'por_cima_de_mim': lambda S, f, n, es, al, ali, p: _SI if f['pv'] > f['pvmax'] * 0.45 and any(_colado(g, f) and g['pv'] / g['pvmax'] <= f['pv'] / f['pvmax'] and any(L.dist(e, g) <= max(1, L.arma_de(S, e)['alcance']) for e in es) for g in ali) else None,
    'virote_guardado': lambda S, f, n, es, al, ali, p: None if f['recarga'] > 0 or not L.arma_de(S, f)['distancia'] or _armada(f, 'virote_guardado') else next((([e], None, q) for e in sorted(al, key=lambda e: e['pv']) for q in [_vai_fazer(S, e)] if q), None),
    'frasco_atirado': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in sorted(ali + [f], key=lambda g: g['pv'] / g['pvmax']) if g['pv'] < g['pvmax'] * 0.5 and L.dist(f, g) <= n['casas'] and g.get('curado', 0) < g['pvmax'] * T.CURA_TETO), None) if f.get('carga') else None,
    'salto_da_vara': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in es if L.dist(f, e) <= n['casas'] and not L._nao_anda(S, f) and f['fol'] >= 4), None),
    'refrao': lambda S, f, n, es, al, ali, p: (([_melhor(f, es)], None, None) if TM.FEITICOS[f['uni_feitico'][0]]['tipo'] in ('dano', 'poe') else None) if f.get('uni_feitico') and f['uni_feitico'][1] >= f['turnos_n'] - 1 else None,
    'quem_tocar_nele': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in sorted(ali + [f], key=lambda g: g['pv'] / g['pvmax']) if any(_colado(g, e) and e in al for e in es)), None),
    'troco': lambda S, f, n, es, al, ali, p: None if not al else ([_melhor(f, al)], None, None) if f.get('uni_troco0') is not None and (_guardou(f, n) >= min(n['guarda'], 3) or _guardou(f, n) >= 2 and f['pv'] < f['pvmax'] * 0.4) else ([], None, 'junta') if f.get('uni_troco0') is None or not _tem(f, 'troco') else None,
    'cara_ou_corte': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in es if _gente(e) and L.dist(f, e) <= 3 and e['pv'] == e['pvmax']), None) if f['pv'] == f['pvmax'] and not f.get('uni_aposta') and (_carga_de(f) is not None or not f.get('lugar')) else None,
    'passo_raio': lambda S, f, n, es, al, ali, p: next((([], e['x'] - L.frente(f), None) for e in sorted(es, key=lambda e: L.dist(f, e)) if 2 <= L.dist(f, e) <= n['anda'] + 1 and not al and not L.arma_de(S, f)['distancia']), None),
    'seta_de_arreio': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in S['L'] if g['lado'] == f['lado'] and g['estado'] == 'caido' and max(g['morte']) < 3 and any(_colado(g, e) for e in es) and L.dist(f, g) > 1), None) or next((([e], None, None) for e in sorted(al, key=lambda e: -L.dist(f, e)) if p > 1 and L.dist(f, e) >= 3 and (L.arma_de(S, e)['distancia'] or e.get('feiticos')) and not any(_colado(g, e) for g in ali)), None),
    'tiro_de_aviso': lambda S, f, n, es, al, ali, p: None if f['recarga'] > 0 or _armada(f, 'tiro_de_aviso') else next((([e], None, None) for e in sorted(al, key=lambda e: L.dist(f, e)) if _vai_fazer(S, e) == 'avança' and L.dist(f, e) >= 2), None),
    'estacas_na_lama': lambda S, f, n, es, al, ali, p: ([], f['x'] + L.frente(f), None) if p >= 2 and any(not L.arma_de(S, e)['distancia'] and L.dist(f, e) <= 7 for e in es) and not any(not L.arma_de(S, g)['distancia'] for g in ali) else None,
    'chamar_fera': lambda S, f, n, es, al, ali, p: _SI if S.get('ermo') else None,
    'toma_ferro': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in ali if L.dist(f, g) <= n['casas'] and not L.arma_de(S, g)['distancia'] and L.alvos(S, g, L.arma_de(S, g), cerco=False)), None) or next((([e], None, None) for e in es if L.dist(f, e) <= n['casas'] and not ali), None),
    'eco': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in sorted(al, key=lambda e: e['pv'])), None),
    'cabeca_parede': lambda S, f, n, es, al, ali, p: _SI if any(_pendurou(S, f, e) for e in es) else None,
    'de_pe': lambda S, f, n, es, al, ali, p: _SI if sum(1 for g in ali if L.dist(f, g) <= n['casas'] and (g['chao'] or g['abalado'] or g.get('acuado'))) >= 1 else None,
    'golpe_ponte': lambda S, f, n, es, al, ali, p: _SI if p <= 4 and not _st(S, f, 'ponte') and sum(1 for e in es if not L.arma_de(S, e)['distancia']) >= 2 else None,
    'golpe_cerco': lambda S, f, n, es, al, ali, p: _SI if len(es) >= 3 and any(L.arma_de(S, e)['distancia'] for e in es) else None,
    'cuspir_brasa': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in es if L.dist(f, e) <= n['linha']), None),
    'barriga_vazia': lambda S, f, n, es, al, ali, p: _SI if f['fol'] < f['folmax'] * 0.35 else None,
    'apaga_luz': lambda S, f, n, es, al, ali, p: _SI if p <= 2 and len(es) > len(ali) and 'escuro' not in S['tempo'] else None,
    'venham_todos': lambda S, f, n, es, al, ali, p: _SI if f['pv'] > f['pvmax'] * 0.6 and ali and sum(L.dist(f, e) <= n['casas'] for e in es) >= 2 else None,
    'eu_jurei': lambda S, f, n, es, al, ali, p: ([], None, 'recuo') if p <= 2 else None,
    'gume_que_bebe': lambda S, f, n, es, al, ali, p: _SI if al else None,
    'onde_a_seta_cai': lambda S, f, n, es, al, ali, p: ([], f['x'] - L.frente(f) * min(n['casas'], 4), None) if p <= 1 and f['arma']['distancia'] else None,
    'capim_alto': lambda S, f, n, es, al, ali, p: _SI if any(L.arma_de(S, e)['distancia'] for e in es) else None,
    'corta_corda': lambda S, f, n, es, al, ali, p: next((([e], None, 'arco' if L.arma_de(S, e)['distancia'] else 'escudo') for e in al if L.arma_de(S, e)['distancia'] and e['recarga'] <= 0 or e.get('escudo') and not _st(S, e, 'sem_escudo')), None),
    'tombar_tronco': lambda S, f, n, es, al, ali, p: _SI if sum(0 < (e['x'] - f['x']) * L.frente(f) <= n['linha'] for e in es) >= 2 and not any(0 < (g['x'] - f['x']) * L.frente(f) <= n['linha'] for g in ali) else None,
    'sino_no_ar': lambda S, f, n, es, al, ali, p: _SI if any(g['abalado'] for g in ali + [f]) or any(_maldito(S, e) and L.dist(f, e) <= n['casas'] and any(L.dist(e, g) <= 3 for g in ali + [f]) and not any(u['k'] == 'sino_no_ar' and u['ate'] >= e['turnos_n'] for u in e.get('uni') or ()) for e in es) else None,      # (a equipe, catálogo) o morto tem de ouvir e estar perto de bater, e o sino de antes já ter calado
    'pele_emprestada': lambda S, f, n, es, al, ali, p: _que_pele(S, f, n, al, ali) if p <= 2 or ali and any(_colado(g, e) for g in ali for e in es) else None,
    'ponto_mole': lambda S, f, n, es, al, ali, p: (lambda cs: ([max(cs, key=lambda c: (c[0], c[1]['pv']))[1]], None, None) if cs else None)([(q, e) for e in es if e.get('bicho') and L.dist(f, e) <= 8 and e['pv'] > e['pvmax'] * 0.5 for q in [sum(1 for g in [f] + ali if any(x[0] is e for x in L.alvos(S, g, L.arma_de(S, g), cerco=False)[:1]))] if q >= min(2, 1 + len(ali))]),
    'hora_emprestada': lambda S, f, n, es, al, ali, p: _SI if f['fol'] >= L.arma_de(S, f)['folego'] * 3 and any(e['pv'] < e['pvmax'] * (1 if not n['acoes_depois'] else 0.5) for e in al) else None,
    'palavra_na_boca': lambda S, f, n, es, al, ali, p: ([_melhor(f, es)] if TM.FEITICOS[f['uni_guardada'][0]]['tipo'] in ('dano', 'area', 'poe', 'medo') else [min(ali + [f], key=lambda g: g['pv'] / g['pvmax'])], None, None) if f.get('uni_guardada') and p <= 6 else None,
    'nome_no_caderno': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in sorted(es, key=lambda e: -e['nivel']) if (_gente(e) or 'bicho' in n['vale_para']) and L.dist(f, e) <= 8), None) if not f.get('uni_caderno') else None,
    'modo_rubro': lambda S, f, n, es, al, ali, p: _SI if (p <= 2 or f.get('feiticos') and p <= 8 and S['r'] >= 2) and not rubro(f) and f['pv'] > f['pvmax'] * 0.4 else None,
    'gotas': lambda S, f, n, es, al, ali, p: None if f.get('uni_gotas', 0) <= 0 else ([f], None, None) if f['pv'] < f['pvmax'] * 0.4 else _SI if f.get('feiticos') and p <= 8 and not f.get('uni_grau') or f.get('mana_max') and f['mana'] < f['mana_max'] * 0.4 else None,
    'acende_tudo': lambda S, f, n, es, al, ali, p: _SI if sum(len(g.get('encantos') or ()) for g in ali + [f] if L.dist(f, g) <= n['casas']) >= 1 and p <= 5 else None,
    'bolso_falso': lambda S, f, n, es, al, ali, p: _SI if f['pv'] < f['pvmax'] * 0.5 and (f.get('carga') or f.get('elixires')) and _que_frasco(f, None, True) else None,
    'nome_fica': lambda S, f, n, es, al, ali, p: _SI if f['sem_arma'] else None,
    'olha_a_freguesia': lambda S, f, n, es, al, ali, p: _SI if any(L.arma_de(S, e)['distancia'] for e in es) and p > 1 else None,
    'trecho_na_frente': lambda S, f, n, es, al, ali, p: None, 'porta_em_porta': lambda S, f, n, es, al, ali, p: None,
    'pelo_telhado': lambda S, f, n, es, al, ali, p: _SI if p <= 1 and L.arma_de(S, f)['distancia'] else None,
    'faixa_vespera': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in ali + [f] if _sangrando(g) and L.dist(f, g) <= n['anda'] + 1 and L._ataveis_rodada(g) >= g['pvmax'] * 0.03), None),
    'lamparina_acesa': lambda S, f, n, es, al, ali, p: _SI if any(_maldito(S, e) for e in es) or 'escuro' in S['tempo'] else None,
    'decalque': lambda S, f, n, es, al, ali, p: (sorted((e for e in es if L.dist(f, e) <= n['casas']), key=lambda e: -e['pv'])[:2], None, None) if sum(L.dist(f, e) <= n['casas'] for e in es) >= 2 else None,
    'risco_giz': lambda S, f, n, es, al, ali, p: next((([g], None, 'pedra' if 'pedra' in n['opcoes'] else None) for g in sorted(ali + [f], key=lambda g: g['pv'] / g['pvmax']) if L.dist(f, g) <= 1 and any(_colado(g, e) for e in es)), None),
    'avesso': lambda S, f, n, es, al, ali, p: _SI if p <= 1 else None,
    'um_pelo_outro': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in es if L.dist(f, e) <= n['casas'] and _alvo_nao(S, f, e, 'um_pelo_outro', ('bolsa',), n) is None), None) if f['abalado'] and f['pv'] < f['pvmax'] * 0.4 else None,      # (é para sair dali: quem ainda briga perde o passo)
    'cheiro_de_gente': lambda S, f, n, es, al, ali, p: _SI if p <= 3 and ('escuro' in S['tempo'] or sum(L.dist(f, e) <= 2 for e in es) >= 2) else None,
    'correia_cintura': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in ali if 1 < L.dist(f, g) <= n['casas'] and (g['chao'] or g['pv'] < g['pvmax'] * 0.4) and any(_colado(g, e) for e in es) and not al), None),      # (puxa o seu do aperto, quando ele mesmo não tem em quem bater)
    'brasa_na_cinza': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in [f] + ali if L.dist(f, g) <= 1 and (any(x[2] == 'fogo' for x in g['filetes']) or g.get('queimando'))), None),
    'runa_no_remendo': lambda S, f, n, es, al, ali, p: _SI if any(e.get('feiticos') and e.get('mana') for e in es) else None,
    'gole_de_prova': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in ali + [f] if L.dist(f, g) <= 1 and g['pv'] < g['pvmax'] * 0.5 and f.get('carga')), None),
    'meia_dose': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in ali if L.dist(f, g) <= 1 and g['pv'] < g['pvmax'] * 0.6 and f['pv'] < f['pvmax'] * 0.75 and f.get('carga')), None),
    'ferida_repartida': lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in ali if L.dist(f, g) <= 1 and g['pv'] < g['pvmax'] * 0.5 and f['pv'] > f['pvmax'] * 0.6), None),
    'frasco_de_centelha': lambda S, f, n, es, al, ali, p: next((([], e['x'], None) for e in es if L.dist(f, e) <= n['casas'] and not any(abs(g['x'] - e['x']) <= 1 for g in ali) and sum(abs(o['x'] - e['x']) <= 1 for o in es) >= 2), None),
    'pedra_de_tropeco': lambda S, f, n, es, al, ali, p: ([], f['x'] + 2 * L.frente(f), None) if p >= 3 and _feitico_de(f, None, n['grau_max']) else None,
    'jura_gravada': lambda S, f, n, es, al, ali, p: _SI if p <= 1 and not L.arma_de(S, f)['distancia'] else None,
    'parentela': lambda S, f, n, es, al, ali, p: _SI if p <= 1 and not _tem(f, 'parentela') else None, 'montar_bravo': lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in es if L.dist(f, e) <= 1 and _alvo_nao(S, f, e, 'montar_bravo', ('montaria',), n) is None), None),
}


# ---------- O QUE A MESA VÊ ----------
def _pena(n, b):
    """o que o uso tira DELE MESMO, em palavras (a linha das ORDENS DE AGORA escondia: o Quebra-Dedo sai com −2 no acerto e 75% do dano, e ela dizia só "1 ação"): o acerto e o dano a menos do golpe
    que a única dá, a Defesa que ela abre. O Salto da Vara não entra: o fator dele é o de um golpe pelas costas, que sai MAIS forte que o golpe comum (medido), e "70% do dano" diria o contrário"""
    j = FEITIO[b][2] if b in FEITIO else None; golpe = j in ('golpe', 'junto', 'junto_se') or b in ('corta_corda', 'seta_de_arreio'); t = n.get('turnos'); ac = n.get('acerto') or 0; d = n.get('dano'); df = n.get('defesa') or 0; out = []
    if ac < 0 and (golpe or j == 'seus'): out.append(f"{ac} no acerto" + (f" por {t} turno{_s(t)}" if j == 'seus' and t else ''))
    if isinstance(d, (int, float)) and not isinstance(d, bool) and d < 1 and golpe and not n.get('costas'): out.append(f"{round(100 * d)}% do dano")
    if out and b == 'duas_na_corda': out = [' e '.join(out) + ' em cada flecha']
    if df < 0 and (b in ('convite', 'palavra_na_boca') or j == 'seus'):
        out.append(f"{df} na Defesa" + (' até o primeiro golpe de perto que lhe derem (ninguém vindo, por duas rodadas)' if b == 'convite' else f" por {t} turno{_s(t)}" if j == 'seus' and t else ' até o próximo turno dele'))
    return [x.replace('-', '−') for x in out]


def _preco(n, b=None):
    """o preço em palavras (com a chave da única, também o que o uso tira dele: _pena)"""
    out = [f"{n['acao']} ação" if n.get('acao') == 1 else f"{n['acao']} ações" if n.get('acao') else 'sem gastar ação']
    if n.get('folego_custa'): out.append(f"{n['folego_custa']} de fôlego")
    if n.get('mana_custa'): out.append(f"{n['mana_custa']} de Mana")
    if (n.get('pv') or 0) < 0: out.append(f"{unica._pc(-n['pv'])}% do PV")
    if n.get('reacao'): out.append('a reação')
    if (n.get('prata') or 0) < 0: out.append(f"{-n['prata']} de prata")
    if n.get('divida'): out.append(f"{n['divida']} de dívida")
    if (n.get('cansaco') or 0) > 0: out.append(f"{n['cansaco']} de cansaço")
    if n.get('fome'): out.append(f"{n['fome']} de fome")
    return ', '.join(out + [_quanto(m, q) + (' (um frasco de poção qualquer)' if m == 'dose' else '') for m, q in (n.get('materia_custa') or {}).items()] + (_pena(n, b) if b else []))


def _exata(S, f, b, n, o, pal):
    """A ORDEM EXATA de uma única, para as ORDENS DE AGORA: a escolha e o alvo que a luta aceita AGORA (o inimigo que ele já mirava, senão o mais perto; dos seus, o mais ferido; a casa mais
    perto de um inimigo). Devolve (a ordem escrita, ou None; por que não, ou None; as outras escolhas que também servem agora; a escolha que foi na ordem). Não rola nem muda nada: pergunta ao `_nao`, como a ordem"""
    quem = FEITIO[b][0]; fixas, _ = U.formas(o); tem = n.get('opcoes') or {}; ops = [x for x in tem if not x.isupper() and x != 'si']
    comos = ops + [None] + [x for x in fixas if x not in ops and (not tem or x in tem)]
    ant = S['ordens'].get(f['nome']); ant = ant if isinstance(ant, dict) else {}; mira = ant.get('alvo') or next(iter(ant.get('alvos') or ()), None)
    ini = sorted(L.inimigos(S, f), key=lambda e: (e['nome'] != mira, L.dist(f, e), e['nome']))
    seus = sorted((g for g in S['L'] if g['lado'] == f['lado'] and g['estado'] in ('pe', 'caido')), key=lambda g: (g['estado'] != 'caido', max(0, g['pv']) / max(1, g['pvmax']), g is not f, g['nome']))
    em = lambda *gs: ' em ' + ' e '.join(g['nome'] for g in gs)
    if quem in ('si', 'nada', '-'): cs = [([], None, '')]
    elif quem == 'casa': a = _alc(S, f, b, n); cs = [([], x, f' casa {x}') for x in sorted({f['x'] + d for d in range(-a, a + 1)}, key=lambda x: (min((abs(x - e['x']) for e in ini), default=0), abs(x - f['x']), x))]
    elif quem == 'ini': cs = [([e], None, em(e)) for e in ini]
    elif quem == 'ini2': um = [([e], None, em(e)) for e in ini]; dois = [([e, c], None, em(e, c)) for i, e in enumerate(ini) for c in ini[i + 1:]]; cs = dois + um if n.get('vale_para') == 'dois alvos' else um + dois      # (até a Firmada, cada flecha num homem: a linha mostra o par)
    elif quem == 'quem': cs = [([e], None, em(e)) for e in ini + seus]
    elif quem == 'ali': cs = [([g], None, '' if g is f else em(g)) for g in seus]
    elif quem == 'soali': cs = [([g], None, em(g)) for g in seus if g is not f]
    elif quem == 'caido': cs = [([g], None, em(g)) for g in seus if g['estado'] == 'caido']
    else: cs = [([], None, '')] + [([e], None, em(e)) for e in ini]
    if b == 'virote_guardado': comos = ['avança', 'lança', 'recua', 'golpeia']; cs = [([e], None, em(e)) for e in ini]      # a que espera: `fazer virote em ALVO se avança|lança|recua|golpeia`
    certa = longe = por = None; outras = []
    for como in comos:
        for als, casa, txt in cs:
            m = _nao(S, f, b, n, als, casa, como)
            if m is None:
                if certa is None: certa = (como, txt)
                elif como and como != certa[0]: outras.append(como)
                break
            if m == LONGE: longe = longe or (como, txt)
            else: por = por or m
    certa = certa or longe
    if not certa: return None, por or ('ninguém dos seus caiu' if quem == 'caido' else 'não há um dos seus por perto' if quem == 'soali' else 'ninguém ao alcance'), [], None
    if b == 'virote_guardado': return f"fazer {pal}{certa[1]} se {certa[0]}", None, outras, certa[0]
    return f"fazer {pal}" + (f' {certa[0]}' if certa[0] else '') + certa[1], None, outras, certa[0]


class _Parado:
    """o dado do ensaio: não rola (devolve sempre o menor), para que ler as ordens não gaste nem mostre dado nenhum"""
    @staticmethod
    def randint(a, b): return a


def _ensaio(S, f, k, n, alvo=None, como=None):
    """(a única que OUTRO módulo faz na luta) o ensaio da ordem numa CÓPIA da luta, com o dado parado: None se ela aconteceria agora (o uso se gasta), ou o que ela diria para não acontecer.
    A luta de verdade não muda e nenhum dado rola: o que a função pede está nela, e é a ela que se pergunta"""
    import copy
    fn = unica.feita(k, 'luta'); S2 = copy.deepcopy(S); S2['quieto'] = False; S2['log'] = []; f2 = L.por_nome(S2, f['nome']); e2 = L.por_nome(S2, alvo['nome']) if alvo else None
    antes = list((f2.get('unica_usos') or {}).get(k) or [0, 0, 0]); r0 = L.D.r; L.D.r = _Parado
    try: fn(S2, f2, k, n, 'ordem', alvo=e2, alvos=[e2] if e2 else [], casa=None, como=como)
    except SystemExit as x: return str(x.code)
    finally: L.D.r = r0
    if list((f2.get('unica_usos') or {}).get(k) or [0, 0, 0]) != antes: return None
    dito = (S2['log'] or ['não pode agora'])[-1].strip(); return dito.split(': ', 1)[-1] if ': ' in dito else dito


def _de_outro(S, f, k, u):
    """AS ORDENS DE AGORA da única que OUTRO módulo faz na luta (as da gente: o que ela pede está na função dela, não na tabela daqui). A que dispara sozinha vem armada. A que se manda: as formas
    `fazer PALAVRA ...` do catálogo, com o alvo de agora (dos seus, o que mais precisa; dos outros, o que ele já mirava ou o mais perto), cada uma ENSAIADA; a que não aconteceria diz por quê"""
    o = U.hab(k)
    if o.get('quando') == 'passiva' or not u.get('pal'): return []
    texto = (o.get('ordem') or '') + ' ; ' + (o.get('luta_extra') or ''); pal = next((w for w in u['pal'] if re.search(r'fazer ' + re.escape(w) + r'\b', texto)), u['pal'][0])      # a palavra que o catálogo escreve
    n = unica.luta_n(f, k); us = (f.get('unica_usos') or {}).get(k) or [0, 0, 0]; q = n.get('usos'); m = unica.luta_pode(S, f, k)
    resta = None if q is None else max(0, q - (us[1] if us[2] == S['r'] else 0)) if (n.get('por') or 'luta') == 'rodada' else max(0, q - us[0] - (f.get('unicas_dia') or {}).get(k, 0))
    faz = o['faz'] if re.search(r'(^|; ?|")fazer ', o.get('ordem') or '') or not o.get('luta_extra') else o['luta_extra']
    base = dict(k=k, nome=o['nome'], preco=_preco(n), resta=resta, faz=faz, ou=[], como=None)
    if o.get('quando') != 'ativa': cala = (f.get('unica_cala') or {}).get(k); return [dict(base, porte='desarmada' if cala else 'armada', ordem=f"{'com' if cala else 'sem'} {pal}", pode=not m and not cala, porque=m or ('desarmada' if cala else ''))]
    formas = list(dict.fromkeys(x.group(0).replace(' em si', ' si') for x in re.finditer(r'fazer ' + re.escape(pal) + r'(?: em (?:ALIADO|ALVO|si)\b| si\b)?', texto))) or [f'fazer {pal}']
    if len(formas) > 1: formas = [x for x in formas if x != f'fazer {pal}'] or formas      # (a palavra solta num texto não é outra forma)
    ant = S['ordens'].get(f['nome']); ant = ant if isinstance(ant, dict) else {}; mira = ant.get('alvo') or next(iter(ant.get('alvos') or ()), None)
    ini = sorted(L.inimigos(S, f), key=lambda e: (e['nome'] != mira, L.dist(f, e), e['nome']))
    seus = sorted((g for g in S['L'] if g['lado'] == f['lado'] and g['estado'] in ('pe', 'caido') and g is not f), key=lambda g: (g['estado'] != 'caido', max(0, g['pv']) / max(1, g['pvmax']), g['nome']))
    out = []
    for fo in formas:
        cs = [(None, 'si', f'fazer {pal} si')] if fo.endswith(' si') else [(g, None, f"fazer {pal} em {g['nome']}") for g in seus] + [(f, None, f'fazer {pal} em si')] if fo.endswith('ALIADO') else \
             [(e, None, f"fazer {pal} em {e['nome']}") for e in ini + seus] + [(f, None, f'fazer {pal} em si')] if fo.endswith('ALVO') else [(None, None, fo)]
        if k == 'ja_estava_atras':                          # dita antes da primeira rodada: o ensaio da ação não serve (ela só some quando a luta começa)
            m2 = m or ('só se diz antes da primeira rodada' if S['r'] >= 1 and not f.get('uni_some') else None if any(g['estado'] == 'pe' for g in seus) else 'está sozinho: não há entre quem sumir') or (None if ini else 'ninguém ao alcance')
            out.append(dict(base, porte='única', ordem=f"fazer {pal} em {ini[0]['nome']}" if ini else fo, forma=fo, pode=not m2, porque=m2 or '')); continue
        certa = por = None; lado = lambda x: 'dos seus' in x                                   # (o porquê que serve: o de quem ela podia pegar, não o "não é dos seus" do primeiro que se tentou)
        for e, como, od in cs if not m else []:
            m2 = _ensaio(S, f, k, n, e, como)
            if m2 is None: certa = od; break
            por = m2 if por is None or lado(por) and not lado(m2) else por
        out.append(dict(base, porte='única', ordem=certa or fo, forma=fo, pode=bool(certa), porque='' if certa else m or por or 'ninguém ao alcance', **({'faz': o['luta_extra']} if fo.endswith(' si') and o.get('luta_extra') else {})))
    return out


def agora(S, f):
    """AS ÚNICAS DE QUEM O JOGADOR COMANDA, para as ORDENS DE AGORA da parada (a forma do habilidade.artes_agora): [dict(k, nome, porte, ordem (o que se escreve, EXATA: com a escolha e o alvo
    de agora), forma (a ordem com as maiúsculas a trocar), ou (as outras escolhas que servem), preco, resta (os usos que faltam), pode, porque (por que não agora, ou ''), faz (o texto))].
    A que dispara sozinha vem com o porte 'armada' (ou 'desarmada'), e a ordem dela é a que a desarma (`sem PALAVRA`) ou arma de novo (`com PALAVRA`)"""
    _luta(); out = []; ant = S['ordens'].get(f['nome'])
    for k, u in (f.get('unicas') or {}).items():
        fn = unica.feita(k, 'luta')
        if not fn or k.startswith('sabor_'): continue
        if not _minha(k, fn): out += _de_outro(S, f, k, u); continue      # (a junção da etapa) as da gente: a função é de outro módulo, e é a ela que se pergunta
        if FEITIO[_b(k)][2] == 'passiva': continue
        o = U.hab(k); b = _b(k); n = unica.luta_n(f, k); j = FEITIO[b][2]; us = (f.get('unica_usos') or {}).get(k) or [0, 0, 0]; por = n.get('por') or 'luta'; q = n.get('usos'); pal = (u['pal'] or [k])[0]
        resta = None if q is None else max(0, q - (us[1] if us[2] == S['r'] else 0)) if por == 'rodada' else max(0, q - us[0] - (f.get('unicas_dia') or {}).get(k, 0))
        if j == 'reage': cala = (f.get('unica_cala') or {}).get(k); m = unica.luta_pode(S, f, k); out.append(dict(k=k, nome=o['nome'], porte='desarmada' if cala else 'armada', ordem=f"{'com' if cala else 'sem'} {pal}", preco=_preco(n, b), resta=resta, pode=not m and not cala, porque=m or ('desarmada' if cala else ''), faz=o['luta_extra'] if o.get('luta_extra') else o['faz'])); continue
        w = _troca_certa(S, f, b); w0 = f['arma']; f['arma'] = w if w is f.get('arma2') else w0; od = como = None; ou = []
        try:
            m = _pode(S, f, b, n) or _falta(S, f, n) or _mao_nao(S, f, FEITIO[b][3], L.arma_de(S, f))
            if not m: od, m, ou, como = _exata(S, f, b, n, o, pal)
        finally: f['arma'] = w0
        na_boca = b == 'palavra_na_boca' and (f.get('uni_guardada') or [None])[0]      # (a linha contava como se guarda a palavra, e não qual está na boca nem o que a ordem faz)
        out.append(dict(k=k, nome=o['nome'], porte='única', ordem=od or _forma(f, o, pal), forma=_forma(f, o, pal), ou=ou, como=como, preco=_preco(n, b), resta=resta, pode=not m, porque=m or '',
                        faz=f"solta {T.nome_feitico(na_boca)}, que está na boca desde antes da luta" + (f" ({n['conjuracao']} na Conjuração)".replace('-', '−') if n.get('conjuracao') else '') if na_boca else o['luta_extra'] if o.get('luta_extra') and o['dominio'] != 'luta' else o['faz']))
        if '+' in k and _nivel(f, k) == 2 and not f.get('uni_remate'):
            r = o['remate']; e = next((e for e in sorted(L.inimigos(S, f), key=lambda e: (L.dist(f, e), e['nome'])) if L.dist(f, e) <= max(1, L.arma_de(S, f)['alcance'])), None); m = 'falta fôlego' if f['fol'] < 1 else '' if e else 'nenhum inimigo ao alcance da arma'
            out.append(dict(k=k + ':remate', nome=f"o remate ({r['palavra']})", porte='única', ordem=f"fazer remate em {e['nome']}" if e else 'fazer remate em ALVO', forma='fazer remate em ALVO', ou=[], preco='1 ação, 1 de fôlego', resta=1, pode=not m, porque=m, faz=r['faz']))
    if any(u.get('v') for u in (f.get('unicas') or {}).values()): import veio; veio.nas_ordens(f, out, S)      # (a equipe, veio) a dele com os números e o preço do veio
    return out


def _nao_agora(S, f, k):
    """por que a única de ordem não pode agora, sem olhar o alvo: o uso, o preço, a matéria, a arma que ela pede; na que não tem alvo, a conta inteira (o ermo do laço sem bicho: o quadro oferecia
    `fazer pele`, e a tabela dizia por que não). É a conta da tabela das ORDENS DE AGORA, para a linha do quadro dizer o mesmo que ela"""
    b = _b(k); n = unica.luta_n(f, k); w = _troca_certa(S, f, b); w0, f['arma'] = f['arma'], w if w is f.get('arma2') else f['arma']
    try: return _pode(S, f, b, n) or _falta(S, f, n) or _mao_nao(S, f, FEITIO[b][3], L.arma_de(S, f)) or (_exata(S, f, b, n, U.hab(k), '')[1] if FEITIO[b][0] in ('si', 'nada', '-') else None)
    finally: f['arma'] = w0


def linha(S, f):
    """na linha do lutador, no quadro da parada: as únicas de quem o jogador comanda, prontas ou gastas (só as que o motor faz), e o que as únicas puseram nele"""
    out = []
    if f.get('unicas') and f.get('controla'):
        for k, u in f['unicas'].items():
            if u['q'] == 'passiva' or not unica.feita(k, 'luta') or _minha(k) and FEITIO[_b(k)][2] == 'passiva': continue
            o = U.hab(k); m = unica.luta_pode(S, f, k); cala = (f.get('unica_cala') or {}).get(k); b = _b(k); j = FEITIO[b][2] if _minha(k) else None; p = S['ordens'].get(f['nome'])
            v = f", {__import__('veio').NOME(u['v'])}" if u.get('v') else ''      # (a equipe, veio) "o Convite, FUNDO (armada)"
            if j is None: out.append(o['nome'] + v + (' (desarmada)' if cala else f" (`fazer {u['pal'][0]}`)" if u['q'] == 'ativa' and u['pal'] and not m else ' (armada)' if not m else ' (não agora)')); continue
            # (a que este arquivo faz) o que vale é o JEITO dela na luta, e não o `quando` do uso de fora: o Casaco Vazio (reação lá fora, declarado aqui) aparecia "(armada)" desde a rodada 0, sem ordem
            # nenhuma, e o Some no Mato "(armada)" fora do ermo, com a tabela das ORDENS DE AGORA dizendo "só vale no ermo". Armada é a que dispara sozinha, ou a declarada que está de fato armada (_armada)
            m = m or (None if j == 'reage' else _nao_agora(S, f, k))
            out.append(_nm(k) + v + (' (desarmada)' if cala else f" (armada{', só para ' + f['uni_por'][b] if (f.get('uni_por') or {}).get(b) else ''})" if j == 'arma' and _armada(f, b) or j == 'reage' and not m else ' (mandada: sai no turno dele)' if isinstance(p, dict) and p.get('acao') == 'unica' and p.get('unica') == k else ' (não agora)' if m else f" (`fazer {u['pal'][0]}`)" if u['pal'] else ' (armada)'))
    us = [u for u in f.get('uni') or () if u['ate'] >= f['turnos_n'] and any(a in DIZ for a in u['c'])]; est = '; '.join(f"{_nm(u['k'].split(':')[0]) if U.hab(u['k'].split(':')[0]) else 'o remate'}: " + ', '.join(f'{DIZ[a]}{_mais(a, b)}' for a, b in u['c'].items() if a in DIZ) for u in us)
    return (' · única: ' + ', '.join(out) if out else '') + (f' · [{est}]' if est else '')


# ---------- O FIM ----------
def volta(E, S, f, pid, ja=()):
    """(ato.luta_fecha) a luta volta ao estado: os usos cujo limite é maior que a luta (o preço em cansaço e em dívida já vai pelos campos de sempre), a matéria e a prata que ela gastou da carga, a fome, o dia de luta"""
    ef = unica.da_luta(E, f); p = E['gente'][pid]; ja_ = {e[2][6:]: -e[4] for e in ja if len(e) > 4 and e[1] == pid and str(e[2]).startswith('carga.') and e[3] == 'soma'}
    for b, q in (f.get('uni_gasto') or {}).items():
        q = min(q, (p.get('carga') or {}).get(b, 0) - ja_.get(b, 0))
        if q > 0: ef.append(['pessoa', pid, 'carga.' + b, 'soma', -q])
    q = min(max(0, f.get('uni_prata', 0)), p['moedas'] + sum(e[4] for e in ja if len(e) > 4 and e[1] == pid and e[2] == 'moedas' and e[3] == 'soma'))
    if q: ef += [['pessoa', pid, 'moedas', 'soma', -q], ['estoque', p['lugar'], 'prata', 'soma', q]]      # a prata não some do mundo: fica no lugar
    if f.get('uni_fome'): ef.append(['pessoa', pid, 'fome', 'soma', f['uni_fome']])
    ef += _deixa(E, S, f, pid, p)
    return ef + _dia_de_luta(E, S, f, pid)


# ---------- AS DA GENTE QUE SÃO DA LUTA (a função, que também paga, é do unica_gente; aqui, em quem vai, de que distância, e quando o robô a quer) ----------
FEITIO.update(linha_tripa=('soali', 'casas', 'arma', ()), vai_conta=('ini', '8', 'arma', ('gente',)), hoje_nao=('-', '0', 'reage', ()))
PEDE['linha_tripa'] = lambda S, f, n, als, casa, como: 'a lâmina está seca (só no turno em que feriu, ou no seguinte)' if (f.get('uni_fresco') or [-9])[0] < f['turnos_n'] - 1 else None
JUIZO['linha_tripa'] = lambda S, f, n, es, al, ali, p: next((([g], None, None) for g in sorted((g for g in S['L'] if g['lado'] == f['lado'] and g is not f and L.dist(f, g) <= n['casas']), key=lambda g: g['pv'] / g['pvmax']) if g['estado'] == 'caido' and n['levanta'] and max(g['morte']) < 3 or g['estado'] == 'pe' and (g['pv'] < g['pvmax'] * 0.7 or g['sangra'])), None)
JUIZO['vai_conta'] = lambda S, f, n, es, al, ali, p: next((([e], None, None) for e in sorted(es, key=lambda e: -e['pv']) if _gente(e) and e.get('moral') != 'firme' and e['pv'] <= e['pvmax'] * n['pv_abaixo'] and e['pv'] > e['pvmax'] * 0.15 and not e['preso'] and S['lugar'].get('sem_saida') != e['lado']), None)


# ---------- O REGISTRO: as que o feitio cobre, e os remates do trio ----------
for _z in U.REMATES: unica.faz('remate:' + _z, onde='luta')(_remata)
for _k, (_q, _a, _j, _p) in FEITIO.items():
    if not unica.FEITAS.get((_k, 'luta')): unica.faz(_k, onde='luta')(_generica)
