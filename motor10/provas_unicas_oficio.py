#!/usr/bin/env python3
# MOTOR 10 — AS PROVAS DAS ÚNICAS DO OFÍCIO (a etapa 310, a parte 10): a seção CU7 a CU9 do provas_unicas.py, que as chama. Tudo em mundo de rascunho, na memória
"""CU7 todas as ordens do ofício funcionam (a bancada, a runa, a botica, o ermo, a estrada, a masmorra), nos três degraus: a ordem faz o que diz, o mundo confere, o limite recusa antes do dado e
não muda nada, quem não tem a classe não a usa, e as passivas entram na conta · CU8 a obra e a escada (a conta exata, com e sem; a peça rubra pára só para quem tem o que fazer, e retomar não rola)
· CU9 a estação (nenhuma vira mina).
  python3 provas_unicas.py [N] so=CU7,CU8,CU9"""
import contextlib, copy, io, json, os, sys
import tabelas_unicas as U
import tabelas_classes as TC
import unica

SEM = 7
DO_OFICIO = ('obra', 'coleta', 'rastro', 'viagem')
SECRETAS = ('forja', 'couro', 'caça', 'coleta', 'comércio')
_CL = {}


def _pu(): import provas_unicas; return provas_unicas


def classe_de(k):
    """uma classe que traz esta única (a do núcleo, a do par, a da crônica; ou a Secreta de um feito torto)"""
    if not _CL:
        cr = _pu().CRONICA
        for c in TC.catalogo(SEM, cr):
            for o in unica.da_classe(c, dict(relogio=dict(semente=SEM), mundo=dict(cronica=cr))): _CL.setdefault(o['chave'], c)
        for t in TC.TORTOS:
            for w in SECRETAS:
                f = TC.gera(SEM, f'S:{t}:{w}')
                for q in tuple((f or {}).get('P') or ()) + tuple((f or {}).get('ps') or ()): _CL.setdefault(q, f'S:{t}:{w}')
    return _CL.get(k)


def mundo(k=None, g=0):
    """a vila de prova com o personagem vestido da classe que traz a única k, no degrau g, com a carga cheia; ao lado, uma aldeia, uma estrada com bando, uma cripta e gente pobre"""
    import vila_teste, estado, masmorra
    PU = _pu(); E = PU.quieto(vila_teste.cria, semente=SEM); eu = estado.eu(E); PU._rico(E, eu); p = E['gente'][eu]; p.pop('classe', None)
    if k and classe_de(k): PU._veste(E, eu, classe_de(k), g)
    elif k:                                                  # (o golpe da Lendária que a crônica desta prova não gera: a Lendária da crônica, com a técnica dele)
        PU._veste(E, eu, classe_de('pedra_do_rio'), g)
        for ch in TC.catalogo(SEM, PU.CRONICA):
            if ch.split(':')[0] in ('L', 'I') and ch not in TC.NUCLEO:
                p['classe'].update(chave=ch, P=[k], ps=[])
                if unica.tem(p, k, E): break
    for m in ('metal', 'couro', 'osso', 'madeira', 'erva', 'peçonha'):
        for z in (1, 2): p['carga'][f'{m}:{z}'] = 300
    p['carga']['tocha'] = 20
    aplica(E, ['lugar', 'vila', 'runas', 'poe', 2], ['lugar', 'vila', 'botica', 'poe', 2])
    for ef in (['lugar', 'nasce', 'b', dict(nome='Beta', tipo='aldeia', vizinhos=[], estoque={})],
               ['lugar', 'nasce', 'e', dict(nome='a estrada de Alfa a Beta', tipo='estrada', ponta=['vila', 'b'], longe=6, perigo=3, bando=8, passa='mata', estoque=dict(prata=60))],
               ['pessoa', 'nasce', 'pob', dict(nome='Pobre', nivel=1, atributos={a: 50 for a in p['atributos']}, lugar='b', moedas=2)]): estado.aplica(E, 'gera', [ef], texto='a prova')
    estado.aplica(E, 'gera', masmorra.poe(E, masmorra.cripta(E, 'vila')), texto='a prova')
    for l in E['lugares'].values():
        if l.get('tipo') == 'sala' or 'atento' in l or l.get('masmorra'): l['bichos'] = {}; l.pop('chefe', None)
        if l.get('tipo') == 'masmorra': l['vagantes'] = {'ratazana': 2}
    p['pv'] = estado.pv_max(p); return E, eu


def aplica(E, *ef): import estado; estado.aplica(E, 'mestre', list(ef), texto='a prova')
def P(E): import estado; return E['gente'][estado.eu(E)]
def m(E, *ks):
    x = P(E).get('marca') or {}
    for k in ks: x = (x or {}).get(k)
    return x


def cmd(E, linha):
    """roda um comando do jogo sobre E, na memória (a mesa que sai; a recusa vem como "RECUSA: ...")"""
    import estado; a = linha if isinstance(linha, list) else linha.split(' '); mod = __import__(a[0]); c, g = estado.carrega, estado.grava
    estado.carrega = lambda *x, **y: E; estado.grava = lambda *x, **y: None; b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): mod.main(a[1:])
        return b.getvalue().strip()
    except SystemExit as e: return b.getvalue() + 'RECUSA: ' + str(e)
    finally: estado.carrega, estado.grava = c, g


def vira(E, n=1):
    import ato, estado, tabelas_mundo as M
    for _ in range(n): estado.aplica(E, 'tempo', [['relogio', M.BLOCOS_DIA]], texto='um dia'); _pu().quieto(ato._mundo_vira, E); E['_novos'].clear() if '_novos' in E else None


def descansa(E, eu=None): P(E)['corpo'].update(sono=0, cansaco=0, fome=0)
def retrato(E): return json.dumps({k: v for k, v in E.items() if not k.startswith('_')}, sort_keys=True, ensure_ascii=False, default=str)


# ---------- os preparos (o que o mundo tem de ter para a ordem caber) ----------
def nasce(*a, uso=None, **kw):
    def f(E, eu): import oficio; aplica(E, ['item', 'nasce', oficio.item(*a, dono=eu, **kw)]); E['_it'] = f"i{E['itens']['seq']:04d}"
    return f
def feitico(E, eu): import tabelas as T; p = P(E); p['feiticos'] = list(p.get('feiticos') or []) + ['prender']; p['maestria_magia'] = {x: 6 for x in T.TRADICOES}
def gasta_as_pecas(E, eu): aplica(E, *[['item', i, 'dur', 'soma', -4] for i in ('i0028', 'i0029', 'i0030')])
def enc(esp='lobo', viu='bicho', n=1):
    def f(E, eu): s = m(E, 'caca'); s.update(fase='encontro', encontro=dict(especie=esp, n=n, viu=viu, margem=3, escuro=False, investe=False, persegue=False))
    return f
def sem_enc(E, eu):
    s = m(E, 'caca')
    if s and s.get('fase') == 'encontro': s.update(fase='procura', encontro=None)
def carcaca(esp='lobo'):
    def f(E, eu): import estado; s = m(E, 'caca'); s.update(fase='procura', encontro=None, carcaca=dict(id=f'{esp}.1.{estado.agora(E)}', especie=esp, n=1, bens={'couro:0': 2, 'osso:0': 1}, quando=estado.agora(E)))
    return f
def abateu(esp): return lambda E, eu: E['_novos'].append(dict(id=99999, tipo='cacar', quem=[eu], efeitos=[['lugar', 'mata', 'bichos.' + esp, 'soma', -1]]))
def noite(E, eu): E['relogio']['bloco'] = 5
def metal(E, eu): E['lugares']['mata']['coleta'].update({'metal:0': 60, 'metal:1': 10}); E['lugares']['mata']['coleta_teto'].update({'metal:0': 60, 'metal:1': 10})
def inimigo(E, eu): import gente; aplica(E, *gente.lembra(E, 'bento', eu, 'a prova', -3))
def ferido(E, eu): aplica(E, ['ferida', 'bento', 'abre', 'pernas', False])
def nucleo(E, eu): from itens import item; aplica(E, ['item', 'nasce', dict(item('nucleo', 3), dono=eu)]); E['_it'] = f"i{E['itens']['seq']:04d}"
def ate_fechar(E, eu):
    for _ in range(30):
        if not E['itens']['obras'] or any(o.get('dados') for o in E['itens']['obras'].values()): return
        descansa(E); cmd(E, 'oficio continua')
def anda(E, eu):
    """segue a estrada até chegar (paga ou foge do que aparecer)"""
    for _ in range(20):
        v = m(E, 'viagem')
        if not isinstance(v, dict): return
        descansa(E); cmd(E, 'viagem ' + ('segue' if v['fase'] != 'encontro' else 'pagar' if v['encontro']['tipo'] == 'bando' else 'fugir'))
def falha_na(script, *a):
    """a obra de magia que falha (a mão ruim)"""
    def f(E, eu):
        P(E)['atributos']['Afinidade'] = 1; P(E)['maestria'] = {}; cmd(E, f'{script} ' + ' '.join(a)); ate_fechar(E, eu)
    return f


IT = lambda E, i=None: E['itens']['itens'][i or E['_it']]
UN = lambda E, k, i=None: (IT(E, i).get('unicas') or {}).get(k)
ULT = lambda E: list(E['itens']['itens'].values())[-1]
FOR = lambda peca, *un: [f'oficio pede {peca} ' + ' '.join(un), f'oficio forjar {peca} ' + ' '.join(un), ate_fechar]
curso = lambda E, k, q=None: next((c for c in ((E['gente'][q] if q else P(E)).get('marca') or {}).get('em_curso') or [] if c.get('de') == k), None)

# ---------- CASOS: a única → (os passos (um comando, ou um preparo), a prova: (o mundo depois, o que a mesa disse, o mundo antes da última ordem) → certo?) ----------
SP = 'i0028'; ML = 'i0030'
CASOS = {
    # a bancada
    'rebite_dobrado': (FOR('arma espada Comum', 'rebite'), lambda E, t, A: ULT(E)['tipo'] == 'arma' and 'o Rebite Dobrado' in t),
    'nao_treme': (FOR('arma espada Comum', 'firme'), lambda E, t, A: ULT(E)['tipo'] == 'arma' and 'não treme' in t.lower()),
    'vigilia_brasa': (['oficio pede arma espada Incomum vigilia', noite, 'oficio forjar arma espada Incomum vigilia', ate_fechar], lambda E, t, A: m(E, 'velou') is not None),
    'dente_na_liga': ([abateu('lobo')] + FOR('arma espada Comum', 'dente=lobo'), lambda E, t, A: (ULT(E).get('unicas') or {}).get('dente_na_liga', {}).get('especie') == 'lobo'),
    'runa_brasa': ([feitico] + FOR('arma espada Incomum', 'runa=prender'), lambda E, t, A: ULT(E)['tipo'] == 'arma' and 'runa' in t.lower()),
    'tempera_azeda': (FOR('arma espada Incomum', 'azeda=veneno:0'), lambda E, t, A: ULT(E)['tipo'] == 'arma' and 'Azeda' in t),
    'fogo_sem_lenha': (FOR('arma espada Incomum', 'sem_lenha'), lambda E, t, A: ULT(E)['tipo'] == 'arma' and 'sem Lenha' in t),
    'obra_prometida': (FOR('arma espada Comum', 'promessa', 'para=bento'), lambda E, t, A: ULT(E)['dono'] == 'bento'),
    'sumo_de_casca': ([lambda E, eu: P(E)['marca'].update(colheu={'erva:0': [1, 10]})] + FOR('armadura couro Comum', 'casca', 'quarto=paciencia'), lambda E, t, A: ULT(E)['tipo'] == 'armadura' and 'Casca' in t),
    'forro_de_carne': (FOR('armadura couro Comum', 'empenha'), lambda E, t, A: 'forro_de_carne' in (ULT(E).get('unicas') or {})),
    'solda_pacto': (FOR('arma espada Incomum', 'solda=osso:1'), lambda E, t, A: ULT(E)['tipo'] == 'arma' and 'Solda' in t),
    'bigorna_real': ([nucleo] + FOR('arma espada Épico', 'real'), lambda E, t, A: 'real' in t.lower() and not E['itens']['obras']),
    'carcaca_unica': ([abateu('basilisco')] + FOR('arma espada Épico', 'carcaca=basilisco'), lambda E, t, A: 'a carcaça de basilisco no lugar do núcleo' in t and not E['itens']['obras']),
    'forja_fria': ([lambda E, eu: E['relogio'].update(dia=280)] + FOR('arma espada Incomum', 'fria'), lambda E, t, A: 'forja_fria' in (ULT(E).get('unicas') or {})),
    'uma_vez': (FOR('arma espada Incomum', 'uma_vez'), lambda E, t, A: not E['itens']['obras'] and 'Uma Vez' in t),
    'molde': (FOR('arma espada Comum', 'molde=gume'), lambda E, t, A: any('gume' in x for x in m(E, 'moldes') or []) or any(e['chave'] == 'gume' for e in ULT(E)['efeitos']) or 'molde' in t),
    'ferro_inimigo': ([inimigo] + FOR('arma espada Comum', 'para=bento'), lambda E, t, A: ULT(E)['dono'] == 'bento'),
    'primeiro_fole': (['oficio acende'] + FOR('arma espada Incomum', 'fole'), lambda E, t, A: isinstance(E['lugares']['vila'].get('fole'), dict) and 'no fogo primeiro' in t),
    'fogo_do_vizinho': ([lambda E, eu: (_pu()._rico(E, 'bento'), cmd(E, 'oficio forjar arma espada Comum quem=bento blocos=0'), E.update(_ob=list(E['itens']['obras'])[0])), 'oficio atica {ob}'],
                        lambda E, t, A: list(E['itens']['obras'].values())[0] != list(A['itens']['obras'].values())[0]),
    'pedra_do_rio': ([gasta_as_pecas, f'oficio pedra {SP}'], lambda E, t, A: IT(E, SP)['dur'][0] > IT(A, SP)['dur'][0]),
    'dois_ferros': ([gasta_as_pecas, f'oficio consertar {SP} junto=i0029'], lambda E, t, A: all(IT(E, i)['dur'][0] > IT(A, i)['dur'][0] for i in (SP, 'i0029'))),
    'pele_por_dentro': ([f'oficio forrar {ML}'], lambda E, t, A: UN(E, 'pele_por_dentro', ML)['escondido'] > 0),
    'pena_coruja': ([nasce('arma', 1, familia='arco'), 'oficio empena'], lambda E, t, A: m(E, 'coruja', 'n') > 0),
    'fio_assentado': (['oficio assenta i0016'], lambda E, t, A: UN(E, 'fio_assentado', 'i0016')['dano'] > 1),
    'ferro_enterrado': ([gasta_as_pecas, 'caca sair devagar', sem_enc, noite, f'oficio enterra {SP}'], lambda E, t, A: IT(E, SP) != IT(A, SP)),
    'couro_fervido': ([nasce('armadura', 0, material='couro'), 'oficio ferve {it} contra=fogo'], lambda E, t, A: UN(E, 'couro_fervido')['resiste'] > 0),
    'volta_ao_fogo': ([nasce('arma', 0, familia='espada'), 'oficio derrete {it}'], lambda E, t, A: E['_it'] not in E['itens']['itens'] and P(E)['carga']['metal:0'] > P(A)['carga']['metal:0']),
    'oficina_tres': ([gasta_as_pecas, noite, 'oficio hoste consertar'], lambda E, t, A: all(IT(E, i)['dur'][0] > IT(A, i)['dur'][0] for i in (SP, 'i0029', ML))),
    # a mesa de runas
    'runa_no_remendo': ([feitico, f'encanto gravar {SP} prender remendo'], lambda E, t, A: 'Remendo' in t),
    'tinta_de_raiz': ([feitico, f'encanto gravar {SP} prender tinta'], lambda E, t, A: 'Tinta' in t or 'tinta' in t),
    'jura_gravada': ([feitico, ['encanto', 'gravar', SP, 'prender', 'jura=não bebo até a colheita']], lambda E, t, A: 'não bebo até a colheita' in t),
    'runa_arrancada': ([nasce('arma', 0, familia='machado'), lambda E, eu: aplica(E, ['item', SP, 'encanto', 'grava', dict(feitico='prender', grau=1)]), feitico, 'encanto arranca de=' + SP + ' para={it}'],
                       lambda E, t, A: not IT(E, SP).get('encantos')),
    'verniz_de_runa': ([feitico, f'encanto verniz {SP} prender'], lambda E, t, A: IT(E, SP).get('encantos') and UN(E, 'verniz_de_runa', SP)),
    'runa_que_pega': ([feitico, nasce('arma', 0, familia='lança'), 'encanto brota {it} prender'], lambda E, t, A: UN(E, 'runa_que_pega')),
    'nome_penhorado': ([feitico, falha_na('encanto', 'gravar', SP, 'prender'), 'encanto penhora'], lambda E, t, A: retrato(E) != retrato(A) and 'penhora' in t.lower()),
    # a botica
    'gota_forte': (['alquimia gota cura Incomum'], lambda E, t, A: P(E)['carga'].get('cura:1', 0) == P(A)['carga'].get('cura:1', 0) + 1 and P(E)['carga']['cura:0'] <= P(A)['carga']['cura:0'] - 5),
    'oleo_do_altar': ([f'alquimia unge {SP}'], lambda E, t, A: UN(E, 'oleo_do_altar', SP)['golpes'] > 0),
    'sumo_do_dia': ([lambda E, eu: P(E)['marca'].update(colheu={'erva:0': [1, 9]}), 'alquimia fazer cura Comum sumo'], lambda E, t, A: 'Sumo' in t),
    'cabeca_cauda': (['alquimia fazer cura Comum meio'], lambda E, t, A: (m(E, 'doses_boas', 'cura:0', 'vale') or 0) > 1),
    'mae_do_vinagre': (['alquimia fazer cura Comum mae', descansa, 'alquimia fazer cura Comum mae'], lambda E, t, A: m(E, 'maes')),
    'veneno_com_dono': (['alquimia fazer veneno Comum dono=lino', f'alquimia lamina dono=lino'], lambda E, t, A: (IT(E, SP).get('veneno') or {}).get('dono') == 'lino'),
    'segunda_fervura': ([falha_na('alquimia', 'fazer', 'cura', 'Raro'), 'alquimia ferve'], lambda E, t, A: retrato(E) != retrato(A)),
    # o ermo
    'lua_costas': ([lambda E, eu: E['relogio'].update(bloco=4), 'caca sair alvo=lobo lua devagar', sem_enc, 'caca segue'], lambda E, t, A: 'lua' in t.lower()),
    'nao_ha_toca': (['caca sair alvo=lobo certo devagar', sem_enc, 'caca segue'], lambda E, t, A: 'caca' in P(E)['marca'] and 'certo' in t.lower() or 'toca' in t.lower()),
    'onde_o_bicho_come': (['caca sair come devagar', sem_enc, 'caca segue', sem_enc, 'caca segue'], lambda E, t, A: 'Onde o bicho comeu' in t),
    'golpe_veio': ([metal, 'caca coletar metal:0 veio blocos=3'], lambda E, t, A: 'veio' in t.lower() and m(E, 'veio') is not None or 'Veio' in t),
    'cristal_responde': ([metal, 'caca coletar metal:0 responde blocos=2'], lambda E, t, A: 'a pedra responde' in t),
    'dizimo_do_mato': (['caca coletar madeira:0 dizimo blocos=4', *([sem_enc, 'caca segue'] * 0)], lambda E, t, A: 'fica na pedra' in t),
    'palmo_a_mais': (['caca coletar madeira:0 devagar blocos=2', sem_enc, 'caca segue', sem_enc, 'caca palmo'], lambda E, t, A: retrato(E) != retrato(A)),
    'pele_pedida': (['caca sair devagar', sem_enc, 'caca pede_pele'], lambda E, t, A: P(E)['carga'].get('couro:0', 0) > P(A)['carga'].get('couro:0', 0) or retrato(E) != retrato(A)),
    'semente_guardada': (['caca sair devagar', sem_enc, 'caca planta erva:0', lambda E, eu: E['relogio'].update(dia=E['relogio']['dia'] + 10), 'caca colhe'], lambda E, t, A: P(E)['carga']['erva:0'] >= P(A)['carga']['erva:0'] + 3 and not m(E, 'canteiros')),
    'raiz_que_grita': (['caca sair devagar', sem_enc, 'caca arranca'], lambda E, t, A: retrato(E) != retrato(A)),
    'troca_no_toco': (['caca sair devagar', sem_enc, lambda E, eu: E['relogio'].update(bloco=4), 'caca toco couro:0 por=metal:0'], lambda E, t, A: P(E)['carga']['couro:0'] < P(A)['carga']['couro:0']),
    'ficou_no_chao': (['caca sair devagar', sem_enc, lambda E, eu: P(E)['marca'].update(campo=dict(quando=__import__('estado').agora(E), onde=__import__('estado').onde(E, eu), gente=True, mortos=[])), 'caca cata'], lambda E, t, A: retrato(E) != retrato(A)),
    'caca_agradecida': (['caca sair devagar', carcaca(), 'caca agradece'], lambda E, t, A: retrato(E) != retrato(A)),
    'coracao_cru': (['caca sair devagar', carcaca('urso'), 'caca coracao'], lambda E, t, A: curso(E, 'coracao_cru')['rastro'] > 0 and P(E).get('divida', 0) > P(A).get('divida', 0)),
    'vento_na_cara': (['caca sair devagar', enc(), 'caca vento larga'], lambda E, t, A: m(E, 'caca', 'fase') != 'encontro'),
    'laco_firme': ([lambda E, eu: P(E).update(laco=dict(ermo='mata', dia=1)), 'caca sair devagar', enc(viu='caçador'), 'caca olha'], lambda E, t, A: retrato(E) != retrato(A)),
    'isca_no_frasco': (['caca sair devagar', sem_enc, 'caca isca lobo'], lambda E, t, A: retrato(E) != retrato(A)),
    'cheiro_do_bando': ([lambda E, eu: P(E)['marca'].update(peles={'lobo': E['relogio']['dia']}), 'caca veste lobo'], lambda E, t, A: curso(E, 'cheiro_do_bando')),
    'sinal_na_pegada': (['caca sair devagar', sem_enc, lambda E, eu: m(E, 'caca').update(pegadas=['lobo']), 'caca sinal lobo'], lambda E, t, A: retrato(E) != retrato(A)),
    'chao_nao_mente': (['caca sair devagar', sem_enc, 'caca chao'], lambda E, t, A: retrato(E) != retrato(A)),
    'marca_ser': (['caca marca lobo', lambda E, eu: E['relogio'].update(dia=E['relogio']['dia'] + 7), ['caca', 'marca', 'pergunta=ele dorme?']], lambda E, t, A: m(E, 'marca_ser')),
    'presa_jurada': ([lambda E, eu: __import__('classe').presa(E, eu, 'lobo')], lambda E, t, A: m(E, 'presa')),
    # a estrada e a masmorra
    'trecho_na_frente': (['viagem ir b com=bento devagar', 'viagem bate'], lambda E, t, A: curso(E, 'trecho_na_frente')),
    'olhos_de_corvo': (['viagem ir b devagar', 'viagem corvo'], lambda E, t, A: m(E, 'viagem', 'visto') is not None),
    'vereda_da_corca': (['viagem ir b devagar', 'viagem vereda'], lambda E, t, A: retrato(E) != retrato(A)),
    'chao_calado': (['viagem ir b com=bento devagar', 'viagem calado'], lambda E, t, A: curso(E, 'chao_calado', 'bento')),
    'sarou_no_caminho': ([ferido, 'viagem ir b com=bento devagar', 'viagem cuida bento'], lambda E, t, A: E['gente']['bento']['feridas'] != A['gente']['bento']['feridas']),
    'manto_para_tres': ([ferido, lambda E, eu: E['relogio'].update(dia=_S[0]), 'viagem ir b com=bento,rute devagar', noite, 'viagem acampa 1 manto=bento'], lambda E, t, A: 'manto' in t.lower() and E['gente']['bento']['corpo']['sono'] <= A['gente']['bento']['corpo']['sono']),
    'golpe_serra': (['viagem ir b com=bento marcha', anda], lambda E, t, A: P(E)['lugar'] == 'b'),
    'promessa_de_estrada': (['viagem ir b promessa', anda], lambda E, t, A: E['gente']['pob']['moedas'] > 2),
    'come_do_chao': (['viagem ir b com=bento devagar', lambda E, eu: P(E)['corpo'].update(fome=6), 'viagem raizes'], lambda E, t, A: retrato(E) != retrato(A)),
    'golpe_ruina': (['masmorra descer luz=tocha', 'masmorra fio'], lambda E, t, A: retrato(E) != retrato(A)),
    'porta_minha': (['masmorra descer luz=tocha', lambda E, eu: cmd(E, 'masmorra ir ' + __import__('masmorra')._viz(E, m(E, 'masmorra')['sala'])[0]), 'masmorra marca'], lambda E, t, A: m(E, 'portas')),
    'correia_cintura': (['masmorra descer luz=tocha com=bento', 'masmorra amarra'], lambda E, t, A: curso(E, 'correia_cintura', 'bento')),
}
RUBRAS = {'ultima_martelada': 'arma espada Incomum', 'avesso': 'armadura couro Incomum', 'brasa_na_cinza': 'arma espada Incomum', 'ferro_com_sede': 'arma espada Incomum'}      # (a CU8 as prova: a peça rubra)


_S = [1]        # (o dia em que o caso começa, para o que o dia sorteia)
TENTA = 14      # (o dado é de verdade: a leva perde, o encontro corta o sono; a ordem tem de funcionar em algum destes dias, e em nenhum pode quebrar)


def roda(k, g):
    """o caso k no degrau g, em até TENTA dias de dado diferente, até um em que a ordem faça o que diz: (certo?, o que houve, o mundo, a última ordem)"""
    import luta; d = luta.D; r = None
    try:
        for s in range(1, TENTA + 1):
            _S[0] = s; luta.semente(s * 31 + g); r = _roda(k, g)
            if r[0] or r[1].startswith('o mundo não confere'): return r
        return r
    finally: luta.D = d


def _roda(k, g):
    passos, prova = CASOS[k]; E, eu = mundo(k, g); T = []; A = None; ult = None
    for x in passos:
        if callable(x): x(E, eu); continue
        c = [y.format(it=E.get('_it'), ob=E.get('_ob')) if '{' in y else y for y in x] if isinstance(x, list) else x.format(it=E.get('_it'), ob=E.get('_ob')); A = copy.deepcopy(E); t = cmd(E, c); T.append(t); ult = c
        if 'RECUSA: ' in t: return False, t[t.index('RECUSA'):][:160], E, c
    import estado
    t = '\n'.join(T); ok = bool(prova(E, t, A)); ruim = estado.valida(E)
    return ok and not ruim, '' if ok and not ruim else ('o mundo não confere: ' + str(ruim[:1]) if ruim else 'a ordem não fez o que diz: ' + T[-1][-160:].replace('\n', ' ')), E, ult


# ---------- as passivas: (o que se prepara, a conta) → o que a passiva soma; sem ela tem de dar 0 (ou o número de todos) ----------
def _val(cat): return lambda E, eu: __import__('oficio').valor(E, eu, cat)['fx']['prumo']
def _con(of): return lambda E, eu: __import__('unica_oficio').conserto(E, eu, of, 5)
def _hoje(E, eu): P(E)['marca'].update(unica_dia=E['relogio']['dia'])
def _mod(gancho, **x): return lambda E, eu: unica.mod(E, P(E), gancho, **x)
def _nada_(E, eu): pass
def _surp(E, eu): import unica_oficio as O; r = O.surpresa(E, eu, 'A', ermo='mata', especie='lobo', gente=True); return r is None or O.ALERTA.pop(eu, None) is not None      # (na Recebida do nariz, só ele não perde o turno)
def _ver(txt, linha='oficio ver'): return lambda E, eu: txt in cmd(E, linha)


PASSIVAS = {
    'fogo_certo': (_nada_, _val(1)), 'mao_correia': (_nada_, _con('couro')), 'mao_vila': (_nada_, _con('forja')), 'olho_oficina': (_nada_, _ver('lê as peças de quem está aqui')),
    'ps_alq_leva': (_nada_, _mod('materia_volta', oficio='alquimia')), 'peca_canta': (_nada_, _mod('prumo', oficio='forja', c=dict(cat=1, un=dict(runa=2)))),
    'olho_erva': (_nada_, _mod('coleta', bem='erva:0', s={})), 'sabor_coleta': (_hoje, _mod('coleta', bem='erva:0', s={})), 'sabor_caca': (_hoje, lambda E, eu: __import__('unica_oficio').rastro(E, P(E), alvo='lobo')),
    'sabor_forja': (_hoje, _val(0)), 'pele_sem_furo': (_nada_, _mod('carcaca', bem='couro:0')), 'olho_pele': (_nada_, _mod('le', especie='lobo')), 'bicho_lido': (_nada_, _mod('le', especie='lobo')),
    'ermo_conhecido': (lambda E, eu: P(E)['marca'].update(foi_ao_ermo={'mata': 40}), _surp), 'ps_verde_bicho': (lambda E, eu: P(E).update(laco=dict(ermo='mata', dia=1)), _surp), 'cheiro_de_gente': (_nada_, _surp),
    'ps_noite_longa': (_nada_, _mod('escuro_estrada')), 'meio_pedagio': (_nada_, _mod('pedagio')),
}


def _do_oficio():
    """as únicas que esta parte faz (o domínio é dela, ou o comando é da mesa de runas e da botica); os remates do trio (`X+...`) são da parte da gente"""
    import unica_oficio
    return {k for k, h in U.HABS.items() if '+' not in k and h['dominio'] in DO_OFICIO} | {v[0] for D in unica_oficio.ORDENS.values() for v in D.values()} | set(unica_oficio.PALAVRA_OBRA.values()) | {v for D in unica_oficio.PALAVRA_TESTE.values() for v in D.values()}


def cu7(n):
    import unica_oficio as O, estado
    PU = _pu(); erra = []; rodou = 0; lim = [0, 0, []]; sem_c = [0, []]; pas = []; classe_de('x'); tres = {}
    for q in _CL: tres.setdefault(unica._base(q), q) if '+' in q and unica._base(q) in CASOS else None      # a do trio ('ferro_enterrado+fio') é a do par com o remate: a mesma ordem, a mesma prova
    CASOS.update({q: CASOS[b] for b, q in tres.items()})
    with PU.rascunho():
        for k in list(CASOS):
            for g in (0, 1, 2) if '+' not in k else (0, 2):
                try: ok, d, E, ult = roda(k, g)
                except Exception as e: ok, d, E, ult = False, f'{type(e).__name__}: {e}', None, None
                rodou += 1
                if not ok: erra.append(f'{k} ({TC.DEGRAUS[g]}): {d}'); continue
                if ult:                                      # outra vez, na hora: ou cabe (a Plena de duas por dia), ou recusa antes do dado, e o mundo fica igual
                    a = retrato(E); t = cmd(E, ult)
                    if 'RECUSA: ' in t:
                        lim[0] += 1
                        if retrato(E) != a: lim[2].append(f'{k} ({TC.DEGRAUS[g]})')
                    else: lim[1] += 1
        faltam = sorted(_do_oficio() - set(CASOS) - set(RUBRAS) - set(PASSIVAS))
        E, eu = mundo(None); P(E)['jogador'] = True
        for s, D in O.ORDENS.items():                        # quem não tem a classe não usa ordem nenhuma, e nada muda
            for w, (k, arg) in D.items():
                a = retrato(E); t = cmd(E, [s, w] + ([SP] if 'ITEM' in arg else ['o0001'] if 'OBRA' in arg else ['lobo'] if arg else [])); sem_c[0] += 1
                if 'RECUSA' not in t or retrato(E) != a: sem_c[1].append(f'{s} {w}')
        for w, k in O.PALAVRA_OBRA.items():
            a = retrato(E); t = cmd(E, f"oficio forjar arma espada Comum {w}" + ('=lobo' if w in O.COM_VALOR else '')); sem_c[0] += 1
            if 'RECUSA' not in t or retrato(E) != a: sem_c[1].append(f'forjar {w}')
        for k, (prep, conta) in PASSIVAS.items():
            E, eu = mundo(None); prep(E, eu); v0 = conta(E, eu); vs = []
            for g in (0, 1, 2): E, eu = mundo(k, g); prep(E, eu); vs.append(conta(E, eu))
            if not all(v and v != v0 for v in vs): pas.append(f'{k}: sem {v0}, com {vs}')
    return [('CU7 AS ORDENS DO OFÍCIO: cada uma (a bancada, a runa, a botica, o ermo, a estrada, a masmorra) faz o que diz, nos três degraus, pelo comando do script dela, e o mundo confere depois',
             f"{rodou - len(erra)} de {rodou} casos ({len(CASOS) - len(tres)} habilidades, {len(tres)} delas também na mão de um trio; as {len(RUBRAS)} da peça rubra estão na CU8)" + (f"; ERRAM: {' · '.join(erra[:8])}" if erra else '') + (f"; SEM PROVA: {', '.join(faltam)}" if faltam else ''), not erra and not faltam),
            ('CU7 O LIMITE: a mesma ordem outra vez, na hora, ou ainda cabe ou recusa antes do dado, sem mudar nada no mundo', f"{lim[0]} recusas limpas, {lim[1]} que ainda cabiam" + (f"; MUDARAM O MUNDO: {', '.join(lim[2])}" if lim[2] else ''), lim[0] > 0 and not lim[2]),
            ('CU7 SEM A CLASSE: quem não a tem não usa ordem nem palavra nenhuma, e nada muda', f"{sem_c[0] - len(sem_c[1])} de {sem_c[0]} recusadas" + (f"; PASSARAM: {', '.join(sem_c[1])}" if sem_c[1] else ''), not sem_c[1]),
            ('CU7 AS PASSIVAS DO OFÍCIO entram na conta, nos três degraus (sem ela, o número de todos)', f"{len(PASSIVAS) - len(pas)} de {len(PASSIVAS)}" + (f"; NÃO ENTRAM: {' · '.join(pas)}" if pas else ''), not pas)]


# ---------- CU8 A OBRA E A ESCADA ----------
ESCADA = [('recém-nascido', 1, 'Treinado de build'), ('recém-nascido', 2, 'Treinado de build'), ('Ferord', 1, 'Treinado de build'), ('Mestre do mundo', 3, 'Mestre de build'),
          ('Mestre tardio', 4, 'Lendário de build'), ('Lendário de build', 5, 'melhor possível')]      # (quem forja, a obra, quem está um degrau acima na mesma obra: os PERFIS das metas Q1; a obra Comum fica de fora: quase ninguém a perde)
DITAS = {'rebite_dobrado': {}, 'nao_treme': {}, 'dente_na_liga': dict(especie='lobo'), 'tempera_azeda': dict(grau=1), 'fogo_sem_lenha': {}, 'obra_prometida': {}, 'forja_fria': {}, 'primeiro_fole': {}, 'ferro_inimigo': {},
         'bigorna_real': {}, 'carcaca_unica': {}, 'fogo_do_vizinho': dict(quem='bento'), 'golpe_veio': dict(bem='metal:0'), 'volta_ao_fogo': dict(bem='metal:0'), 'vigilia_brasa': {}}


def _acima(ch, a): return sum(v for k, v in ch.items() if k is not None and k >= a)


def cu8(n):
    import oficio, unica_oficio as O, tabelas_oficio as TO, provas_oficio as PO, luta, random
    PU = _pu(); out = []; pulam = []; teto = []; topo = {}; memo = {}; bons = {}
    def conta(q, cat): return memo.setdefault((q, cat), (lambda E: (E, oficio.valor(E, 'eu', cat)))(PO.ferreiro_de(q)))
    with PU.rascunho():
        for q, cat, sobe in ESCADA:                          # A CONTA EXATA, com e sem: ninguém passa a chance de quem está um degrau acima, e o teto não sobe
            E, c0 = conta(q, cat); a = min(cat, c0['teto']); b0 = _acima(c0['chances'], a); lim = _acima(conta(sobe, cat)[1]['chances'], a)
            for g in (0, 1, 2):
                for k, r in DITAS.items():
                    if k == 'carcaca_unica' and (cat < 3 or TO.VALOR_NUCLEO.get(cat, 0) > O._num(k, g)['nucleo_vale']) or k == 'bigorna_real' and cat < 3: continue
                    c = oficio.valor(E, 'eu', cat, un={k: dict(g=g, cat=cat, **r)}); v = _acima(c['chances'], a)
                    if v > lim + 0.005: pulam.append(f'{k} ({TC.DEGRAUS[g]}): {q}, obra {TO_CAT(cat)}, {v:.0%} (o degrau de cima: {lim:.0%})')
                    if c['teto'] != c0['teto']: teto.append(f'{k} em {q}')
                    if v - b0 > topo.get(k, (0,))[0]: topo[k] = (v - b0, f'{q}, obra {TO_CAT(cat)}: {b0:.0%} → {v:.0%}')
                for k in ('ultima_martelada', 'brasa_na_cinza', 'ferro_com_sede'):      # as dos dados, bem usadas (o melhor uso possível, dado por dado)
                    x = O._num(k, g); ps = [z for z in (O._partes_do(x, dict(quarto='acaso', id=None)) or TO.PARTES + ('acaso',))]
                    v = (max(O._politica(c0, 'forja', 'acaso', None, a, z, ('de_novo', x['soma_parte'], bool(x['fica_melhor']))) for z in ps) if k == 'ultima_martelada'
                         else max(O._politica(c0, 'forja', 'acaso', None, a, z, ('face', lambda f, s: x['entra_valendo_ate'] if s < x['entra_valendo_ate'] else None)) for z in ps) if k == 'brasa_na_cinza' else O._com_soma(c0, a, x['soma_parte'] * x['usos']))
                    if v > lim + 0.005: pulam.append(f'{k} ({TC.DEGRAUS[g]}): {q}, obra {TO_CAT(cat)}, {v:.0%} (o degrau de cima: {lim:.0%})')
                    if v - b0 > topo.get(k, (0,))[0]: topo[k] = (v - b0, f'{q}, obra {TO_CAT(cat)}: {b0:.0%} → {v:.0%}')
        for q, cat, sobe in ESCADA:                          # A PILHA: a segunda classe traz outra única que soma; o limite (SOMA_OBRA) segura as duas juntas
            E, c0 = conta(q, cat); a = min(cat, c0['teto']); lim = _acima(conta(sobe, cat)[1]['chances'], a); un = {k: dict(g=2, cat=cat, **DITAS[k]) for k in ('obra_prometida', 'dente_na_liga', 'rebite_dobrado')}; c = oficio.valor(E, 'eu', cat, un=un)
            if c['soma'] - c0['soma'] > O.SOMA_OBRA: pulam.append(f'a pilha soma {c["soma"] - c0["soma"]}')
            if _acima(c['chances'], a) > lim + 0.05: pulam.append(f"a pilha: {q}, obra {TO_CAT(cat)}, {_acima(c['chances'], a):.0%} (o degrau de cima: {lim:.0%})")
        maior = sorted(topo.items(), key=lambda t: -t[1][0])[:6]
        out.append(('CU8 A ESCADA (as metas Q1): com qualquer única da obra, em qualquer degrau, a chance de quem forja não passa da de quem está um degrau acima na mesma obra (a conta exata), e o teto não sobe',
                    f"{len(ESCADA)} ferreiros, {len(DITAS) + 3} únicas, três degraus; as que mais rendem: " + ' · '.join(f"{U.HABS[k]['nome']} ({d})" for k, (_, d) in maior) + (f"; PULAM: {' · '.join(pulam[:6])}" if pulam else '') + (f"; SOBE O TETO: {', '.join(teto)}" if teto else ''), not pulam and not teto))
        # A PEÇA RUBRA: pára para quem tem, com os dados gravados; retomar não rola; a ordem faz; fechar assim dá a mesma peça que a conta dos dados à vista; quem não tem fecha num passo
        velho = luta.D; ruim = []; feito = {}
        try:
            for k, peca in RUBRAS.items():
                for g in (0, 1, 2):
                    for s in range(1, 60):
                        luta.semente(s * 17 + g); E, eu = mundo(k, g); cmd(E, f'oficio forjar {peca}'); ate_fechar(E, eu); o = next((o for o in E['itens']['obras'].values() if o.get('dados')), None)
                        if o: break
                    if not o: ruim.append(f'{k} ({TC.DEGRAUS[g]}): não parou em 60 obras'); continue
                    d0 = json.dumps(o['dados'], sort_keys=True); a = retrato(E); t1 = cmd(E, 'oficio continua'); oid = o['id']
                    if json.dumps(E['itens']['obras'][oid]['dados'], sort_keys=True) != d0 or 'fecha' not in t1: ruim.append(f'{k} ({TC.DEGRAUS[g]}): retomar mudou os dados')
                    F = copy.deepcopy(E); t = cmd(F, f'oficio fecha {oid}')
                    if 'RECUSA' in t or oid in F['itens']['obras']: ruim.append(f'{k} ({TC.DEGRAUS[g]}): não fecha como está')
                    w = dict(ultima_martelada='martelada', avesso='avesso', brasa_na_cinza='cinza', ferro_com_sede='sede')[k]; ps = [x['parte'] for x in o['dados']['partes']]; t = ''
                    for p_ in ps:
                        G = copy.deepcopy(E); t = cmd(G, f'oficio {w} {oid} parte={p_}')
                        if 'RECUSA' not in t: break
                    if 'RECUSA' in t: ruim.append(f'{k} ({TC.DEGRAUS[g]}): a ordem não coube em parte nenhuma: {t[-120:]}'); continue
                    if G['itens']['obras'].get(oid, {}).get('dados') == E['itens']['obras'][oid]['dados'] and retrato(G) == retrato(E): ruim.append(f'{k} ({TC.DEGRAUS[g]}): a ordem não mudou nada')
                    feito[k] = feito.get(k, 0) + 1
            nao = 0
            for s in range(1, 13): luta.semente(s); E, eu = mundo('rebite_dobrado', 0); cmd(E, 'oficio forjar arma espada Comum'); ate_fechar(E, eu); nao += any(o.get('dados') for o in E['itens']['obras'].values())
        finally: luta.D = velho
        out.append(('CU8 A PEÇA RUBRA pára com os quatro dados na mesa só para quem tem o que fazer deles; retomar não rola; a ordem vale uma vez; fechar assim fecha', f"{sum(feito.values())} de {3 * len(RUBRAS)} (as quatro, nos três degraus); quem não tem parou {nao} vezes em 12 obras" + (f"; ERRAM: {' · '.join(ruim[:6])}" if ruim else ''), not ruim and not nao))
        # O DADO DE VERDADE: a conta do `pede` com a única dita é a que o remate faz
        m = max(150, n); E = PO.ferreiro_de('recém-nascido'); c = oficio.valor(E, 'eu', 1, un={'dente_na_liga': dict(g=1, especie='lobo')}); vistos = 0
        for i in range(m):
            Ei = PO.ferreiro_de('recém-nascido', semente=i + 1); oid, _ = PO.obra_pronta(Ei, 1); Ei['itens']['obras'][oid]['un'] = {'dente_na_liga': dict(g=1, especie='lobo')}; F = PU.quieto(oficio.remata, Ei, oid); vistos += (F.get('sai') or 0) >= 1 if F.get('sai') is not None else 0
        esp = _acima(c['chances'], 1); dv = (esp * (1 - esp) / m) ** .5
        out.append(('CU8 O DADO DE VERDADE: a peça sai na Incomum tantas vezes quanto a conta com a única diz (4 desvios)', f"medido {vistos / m:.1%} em {m} obras do recém-nascido com o Dente na Liga na Firmada; a conta: {esp:.1%} (sem ela, {_acima(oficio.valor(E, 'eu', 1)['chances'], 1):.1%})", abs(vistos / m - esp) <= 4 * dv + 1e-9))
    return out


def TO_CAT(c): import tabelas as T; return T.CATS[c]


# ---------- CU9 A ESTAÇÃO ----------
ESTACAO = 91
def _vale(E):
    """o que ele leva em matéria e poção, ao preço de base (a medida da K1: o que chega em casa)"""
    import tabelas_mercado as C, tabelas_mundo as M
    return sum((C.base(b) or 0) * q for b, q in P(E)['carga'].items() if M.le_materia(b)[1] is not None)
def _amanhece(E, dia):
    """a manhã seguinte à do Dia `dia` chega (a volta tarde do ermo já pode ter passado da meia-noite)"""
    import ato, estado, tabelas_mundo as M
    b, virou = E['relogio']['bloco'], E['relogio']['dia'] > dia; n = 2 - b if virou else M.BLOCOS_DIA - b + 2
    if n > 0: estado.aplica(E, 'tempo', [['relogio', n]], texto='a noite')
    if not virou: _pu().quieto(ato._mundo_vira, E)
    E['_novos'].clear(); descansa(E); P(E)['pv'] = estado.pv_max(P(E))
def _saida(E, linha, *meio):
    """uma saída ao ermo do começo ao fim, com as ordens do meio; o encontro ele larga (a conta favorece a única: ninguém o fere, ninguém o atrasa)"""
    cmd(E, linha); meio = list(meio)
    for _ in range(14):
        if not isinstance(m(E, 'caca'), dict): return
        sem_enc(E, None); descansa(E)
        cmd(E, meio.pop(0) if meio else 'caca segue')
    cmd(E, 'caca volta')
def _planta(E, com):
    _saida(E, 'caca sair devagar', *((['caca colhe'] + ['caca planta erva:1'] * 3) if com else []))
def _campo(E, com):
    import estado; cmd(E, 'caca sair devagar'); sem_enc(E, None); P(E)['marca']['campo'] = dict(quando=estado.agora(E), onde=estado.onde(E, estado.eu(E)), gente=True, mortos=[])
    if com and E['relogio']['dia'] % 3 == 0: cmd(E, 'caca cata')      # (um campo de luta a cada três dias já é vida dura)
    _saida(E, 'caca segue')
def _toco(E, com):
    cmd(E, 'caca sair devagar'); sem_enc(E, None); E['relogio']['bloco'] = max(4, E['relogio']['bloco'])
    if com: cmd(E, 'caca toco metal:0 por=metal:1')
    if isinstance(m(E, 'caca'), dict): cmd(E, 'caca volta')
def _leva(pal, erva=True):
    def f(E, com):
        if erva: P(E)['marca']['colheu'] = {'erva:0': [E['relogio']['dia'], 9], 'erva:1': [E['relogio']['dia'], 9]}
        t = cmd(E, 'alquimia fazer cura Comum' + (f' {pal}' if com else ''))
        if 'RECUSA' in t: cmd(E, 'alquimia fazer cura Comum')
        ate_fechar(E, None)
    return f
def _coleta(bem, pal, mais=0): return lambda E, com: _saida(E, f"caca coletar {bem} {pal if com else ''} blocos={2 + (mais if com else 0)}".replace('  ', ' '))
CAMPO = {'golpe_veio': _coleta('metal:0', 'veio'), 'cristal_responde': _coleta('metal:0', 'responde'), 'dizimo_do_mato': _coleta('madeira:0', 'dizimo'), 'palmo_a_mais': _coleta('madeira:0', 'palmo'), 'onde_o_bicho_come': lambda E, com: _saida(E, 'caca sair' + (' come' if com else '')),
         'olho_erva': lambda E, com: _saida(E, 'caca coletar erva:0 blocos=2'), 'sabor_coleta': lambda E, com: (P(E)['marca'].update(unica_dia=E['relogio']['dia']), _saida(E, 'caca coletar metal:0 blocos=2')),
         'raiz_que_grita': lambda E, com: _saida(E, 'caca sair devagar', *(['caca arranca'] if com else [])), 'semente_guardada': _planta, 'pele_pedida': lambda E, com: _saida(E, 'caca sair devagar', *(['caca pede_pele'] if com else [])),
         'ficou_no_chao': _campo, 'troca_no_toco': _toco, 'sumo_do_dia': _leva('sumo')}


def estacao(k, g, com, s, dias=ESTACAO):
    """uma estação de quem usa a única k todo dia em que ela deixa (com) ou não (sem): (o que ganhou por dia em matéria e poção, ao preço de base; a prata por dia, vendida na vila de sete em sete dias)"""
    import luta, mercado, tabelas_mercado as C, tabelas_mundo as M
    luta.semente(s * 101 + g); E, eu = mundo(k if com or k not in PASSIVAS else None, g); p = P(E); metal(E, eu); p['atributos']['Afinidade'] = 70
    E['lugares']['mata']['coleta']['metal:0'] = E['lugares']['mata']['coleta_teto']['metal:0'] = 2000      # (a mina que não acaba na estação: a de verdade acaba, e aí a única da pedra não põe nada)
    for of in ('coleta', 'alquimia'): p.setdefault('maestria', {})[of] = 4 if of == 'coleta' else 2
    p['carga'].update({'metal:0': 300, 'erva:0': 300, 'erva:1': 30}); fixo = dict(p['carga']); vale = prata = 0
    for d in range(dias):
        dia = E['relogio']['dia']; v0 = _vale(E); CAMPO[k](E, com); vale += _vale(E) - v0
        if isinstance(m(E, 'caca'), dict): cmd(E, 'caca volta')
        if d % 7 == 6 or d == dias - 1:                     # o dia da feira: vende o que juntou (e a loja paga menos a cada unidade)
            for b in list(P(E)['carga']):
                q = int(P(E)['carga'][b] - fixo.get(b, 0))
                while q > 0 and M.le_materia(b)[1] is not None and C.base(b):
                    a = P(E)['moedas']; r = _pu().quieto(mercado.vender, E, eu, b, q) if q <= (mercado.cabe(E, eu, b) or 0) and mercado.paga(E, eu, b, q) >= 1 else None
                    if r: prata += P(E)['moedas'] - a; break
                    q -= 1
            for b, q in fixo.items():                       # o que ele deu em troca, ou gastou, compra-se de volta (ao preço da loja; a reserva não é de graça)
                f = q - P(E)['carga'].get(b, 0)
                if f > 0 and C.base(b): prata -= C.base(b) * f; P(E)['carga'][b] = q
        _amanhece(E, dia)
    return vale / dias, prata / dias


@contextlib.contextmanager
def _troca(mod, **novos):
    velhos = {k: getattr(mod, k) for k in novos}
    for k, f in novos.items(): setattr(mod, k, f)
    try: yield velhos
    finally:
        for k, f in velhos.items(): setattr(mod, k, f)


@contextlib.contextmanager
def _semente(n):
    """o dado de verdade, mas o mesmo a cada vez que a prova roda (a média de poucas vidas não pode passar num dia e falhar no outro)"""
    import luta; d = luta.D; luta.semente(n)
    try: yield
    finally: luta.D = d


def _tenta(f, *a, **k):
    try: return f(*a, **k)
    except SystemExit: return None


def ferreiro_com(k, s, g=2, perfil=None):
    """o ferreiro de loja do provas_mercado, com a única k dita em toda obra em que ela cabe; na peça rubra, a ordem dela no melhor uso, e fecha. Devolve a vida dele. (k None: sem única; perfil: com a mão de um
    dos ferreiros das metas Q1, para comparar)"""
    import provas_mercado as PMe, vila_teste, oficio, unica_oficio as O
    PU = _pu(); cria, forja, segue = vila_teste.cria, oficio.forjar, oficio.continua
    def nasce_(*a, **q):
        import provas_oficio as PO, estado; from itens import item
        E = cria(*a, **q); p = E['gente']['eu']
        if k: PU._veste(E, 'eu', classe_de(k), g)
        if perfil:
            f = PO.PERFIS[perfil]; PO.doze(E, f['at']); p.setdefault('maestria', {})['forja'] = f['mao']; p['arvore'] = list(f['nos'])
            estado.aplica(E, 'gera', [['item', 'nasce', item('ferramenta', f['ferro'], forma=x, dono='eu')] for x in ('martelo', 'tenaz')], onde='vila', texto='as ferramentas de prova')
        p['mana'] = estado.mana_max(p); p['pv'] = estado.pv_max(p); E['_novos'].clear(); return E
    def abre(E, pid, peca, **q): return (_tenta(forja, E, pid, peca, un={k: True}, **q) if k in DITAS else None) or forja(E, pid, peca, **q)
    def anda_(E, pid, oid=None, blocos=None, **q):
        ja = set(E['itens']['itens']); R = segue(E, pid, oid, blocos, **q); o = next((x for x in E['itens']['obras'].values() if x.get('dados')), None)
        if not o or R.get('fim'): return R
        for _ in range(6):
            if not any(_tenta(unica.feita(k, 'fora'), E, pid, k, unica.tem(P_(E, pid), k, E)[2], alvo=o['id'], parte=x) for x in [y['parte'] for y in sorted(o['dados']['partes'], key=lambda y: sum(y['dado']))] if o['id'] in E['itens']['obras']): break
        if o['id'] not in E['itens']['obras']: return dict(R, fim=True, item=next((i for i, it in E['itens']['itens'].items() if i not in ja and it.get('dono') == pid), None))
        return oficio.remata(E, o['id'], fecha=True)
    with _semente(9000 + s), _troca(vila_teste, cria=nasce_), _troca(oficio, forjar=abre, continua=anda_): return PU.quieto(PMe.ferreiro_de_loja, s, (0, 1))
def P_(E, pid): return E['gente'][pid]


def alquimista_com(k, s, g=2, botica=1, comercio=0):
    """a alquimista de loja do provas_magia, com a única k dita em toda leva em que ela cabe (e a conta dela a sabe: a matéria da mãe, a erva colhida do dia)"""
    import provas_magia as PMg, alquimia, math
    PU = _pu(); vila, faz, escolhe, pede = PMg.vila, alquimia.fazer, PMg._escolhe_leva, alquimia.materia_leva
    def nasce_(*a, **q): E = vila(*a, **q); PU._veste(E, 'eu', classe_de(k), g); E['gente']['eu'].setdefault('maestria', {})['comércio'] = comercio; E['gente']['eu']['mana'] = __import__('estado').mana_max(E['gente']['eu']); E['_novos'].clear(); return E
    def leva(E, pid, po, c, **q): return _tenta(faz, E, pid, po, c, un={k: True}, **q) or faz(E, pid, po, c, **q)
    def olha(E, cats, teimosa=False):
        import unica_oficio as O; ms = ((E['gente']['eu'].get('marca') or {}).get('maes') or {}) if k == 'mae_do_vinagre' else {}; x = O._num(k, g)
        with _troca(alquimia, materia_leva=lambda po, c: {b: max(1, math.ceil(q * (1 - x['materia_menos']) - 1e-9)) for b, q in pede(po, c).items()} if po in ms else pede(po, c)): return escolhe(E, cats, teimosa)
    with _semente(9500 + s), _troca(PMg, vila=nasce_, _escolhe_leva=olha), _troca(alquimia, fazer=leva): return PU.quieto(PMg._alquimista, s, (0, 1), botica)


CAMPO_MAX = 8      # duas diárias: o que a mão Treinada tira num dia inteiro de coleta; nenhuma única do campo põe por cima disso mais do que outro dia
FORJAM = ('rebite_dobrado', 'fogo_sem_lenha', 'ultima_martelada', 'ferro_com_sede')      # as que levantam a chance de toda obra (as outras pedem o que não há todo dia: a presa, o nome do dono, o inverno)


def cu9(n):
    import oficio, mercado, provas_mercado as PMe, tabelas_mercado as C, tabelas_mundo as M, math
    PU = _pu(); out = []; md = lambda L: sum(L) / len(L); vz = lambda x, c=1: f'{x:.{c}f}'.replace('.', ','); sm = lambda x: ('+' if x >= 0 else '−') + vz(abs(x))
    S = max(2, n // 100); mal = []; R = {}
    with PU.rascunho():
        for k in CAMPO:                                      # A · o campo: uma estação, todo dia em que ela deixa, com e sem, vendido na feira de sete em sete dias
            for g in (0, 2):
                a, b = ([estacao(k, g, com, s) for s in range(S)] for com in (True, False)); R[k, g] = tuple(md([x[i] for x in a]) - md([x[i] for x in b]) for i in (0, 1))
                if R[k, g][0] > CAMPO_MAX or R[k, g][1] > PMe.MINA_DEPOIS: mal.append(f'{k} ({TC.DEGRAUS[g]}): {sm(R[k, g][0])} em matéria, {sm(R[k, g][1])} em prata')
        L = sorted(((U.HABS[k]['nome'], v) for (k, g), v in R.items() if g == 2), key=lambda t: -t[1][1])
        out.append((f'CU9 A ESTAÇÃO NO CAMPO: {ESTACAO} dias a usar a única todo dia em que ela deixa, descansado e sem encontro que o atrase; por cima do que ganharia sem ela, nenhuma põe mais de {CAMPO_MAX} por dia em matéria (ao preço de base) nem mais de {PMe.MINA_DEPOIS} em prata, vendida de verdade',
                    f"{len(CAMPO)} habilidades, na Recebida e na Plena, {S} estações de cada; na Plena, por dia (matéria | prata): " + ' · '.join(f'{nm} {sm(a)} | {sm(b)}' for nm, (a, b) in L) + (f"; MINA: {' · '.join(mal)}" if mal else ''), not mal))
        # B · a forja para a loja: ao nascer (a Recebida), as faixas do ferreiro de loja; na Plena, nunca o mês de quem está um degrau acima sem ela
        s = max(PMe.MINA_SEMENTES, n // 10); mes = lambda V: V['rende'][0] * PMe.MINA_DIAS[0] + V['rende'][1] * (PMe.MINA_DIAS[1] - PMe.MINA_DIAS[0]); F = {}; mal = []
        for k in (None,) + FORJAM:
            for g in (0, 2) if k else (0,):
                V = F[k, g] = [ferreiro_com(k, i, g) for i in range(1, s + 1)]
                if not all(v['vivo'] and v['prata'] and v['inteiro'] for v in V): mal.append(f'{k}: o mundo não fecha')
        cima = md([mes(ferreiro_com(None, i, 0, 'Treinado de build')) for i in range(1, 11)])
        for (k, g), V in F.items():
            a, p, b = md([v['rende'][0] for v in V]), max(v['rende'][0] for v in V), md([v['rende'][1] for v in V])
            if g == 0 and (a > PMe.MINA_COMECO[0] or p > PMe.MINA_COMECO[1] or b > PMe.MINA_DEPOIS): mal.append(f'{k} (Recebida): {vz(a)} e {vz(b)} por dia')
            if g == 2 and md([mes(v) for v in V]) > cima: mal.append(f'{k} (Plena): {vz(md([mes(v) for v in V]), 0)} no mês')
        diz = lambda k, g: f"{vz(md([v['rende'][0] for v in F[k, g]]))} e {vz(md([v['rende'][1] for v in F[k, g]]))}"
        out.append((f'CU9 FORJAR PARA A LOJA COM A ÚNICA: ao nascer, o ferreiro de começo fica nas faixas de quem não a tem (até {PMe.MINA_COMECO[0]} por dia nos {PMe.MINA_DIAS[0]} primeiros dias, até {PMe.MINA_DEPOIS} depois); na Plena, o mês dele não passa do mês do ferreiro um degrau acima sem ela',
                    f"{s} vidas de cada; por dia, nos primeiros {PMe.MINA_DIAS[0]} e depois: sem ela {diz(None, 0)}; " + ' · '.join(f"{U.HABS[k]['nome']} {diz(k, 0)} (na Plena {diz(k, 2)}, {vz(md([mes(v) for v in F[k, 2]]), 0)} no mês)" for k in FORJAM) + f"; o mês do Treinado de build sem ela: {vz(cima, 0)}" + (f"; PASSA: {' · '.join(mal)}" if mal else ''), not mal))
        # C · a botica, no melhor caso (a vila sem botica que produza, a melhor mão de comércio)
        mal = []; B = {}
        for k in ('mae_do_vinagre', 'sumo_do_dia', 'cabeca_cauda'):
            V = [alquimista_com(k, i, 2, 0, 8) for i in range(1, s + 1)]; a, p, b = md([v['rende'][0] for v in V]), max(v['rende'][0] for v in V), md([v['rende'][1] for v in V]); B[k] = (a, b)
            if a > PMe.MINA_COMECO[0] or p > PMe.MINA_COMECO[1] or b > PMe.MINA_DEPOIS or not all(v['vivo'] and v['prata'] and v['inteiro'] for v in V): mal.append(k)
        # D · a conta exata do que troca uma coisa por outra: seis poções por uma, a peça pela matéria dela
        E, eu = mundo('volta_ao_fogo', 2); gota = []; ferro = []
        for g in (0, 1, 2):
            q = U.HABS['gota_forte']['numeros'][U.GRAUS[g]]['doses_que_entram']
            for po in M.POCOES:
                for c in (0, 1):
                    if po in C.POCAO_BASE and q * C.base(M.materia(po, c)) < C.base(M.materia(po, c + 1)): gota.append(f'{po} {c}')
        r = U.HABS['volta_ao_fogo']['numeros']['plena']['materia_volta']
        for c in (0, 1, 2):
            for fam in __import__('tabelas_oficio').MATERIA_ARMA:
                it = oficio.item('arma', c, familia=fam, dono=eu); q = sum(math.floor(r * v) * (C.base(b) or 0) for b, v in oficio.materia_de(oficio.molde('arma', c, familia=fam)).items() if b.startswith('metal'))
                if q > C.PAGA_PECA * mercado.valor(it): ferro.append(f'{fam} {c}')
        out.append(('CU9 A BOTICA E A TROCA: a leva com a única, na Plena, na vila sem botica e com a melhor mão de comércio, fica nas faixas de sempre; a Gota Forte nunca faz mais prata do que gastou, e derreter a peça nunca vale mais que vendê-la inteira',
                    ' · '.join(f"{U.HABS[k]['nome']} {vz(a, 2)} e {vz(b, 2)} por dia" for k, (a, b) in B.items()) + f"; a gota: {'nenhuma receita ganha' if not gota else 'GANHAM ' + ', '.join(gota)}; a peça derretida: {'nenhuma vale mais que a venda' if not ferro else 'VALEM MAIS ' + ', '.join(ferro)}" + (f"; PASSA: {', '.join(mal)}" if mal else ''), not mal and not gota and not ferro))
    return out
