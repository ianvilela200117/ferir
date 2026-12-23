#!/usr/bin/env python3
"""O BANCO DAS ÚNICAS NA LUTA (a etapa 310, a parte 10): a cena que serve a cada única, e o que ela vale nela, em pontos de vitória contra a mesma pessoa sem ela.
    python3 provas_unicas_luta.py mede N [CHAVE,CHAVE|Comum|luta] [saida.json]      as faixas, uma linha por única (N lutas por casa)
    python3 provas_unicas_luta.py guarda N [CHAVE,CHAVE|Comum|luta]                 mede e grava em dados/medida_unicas.json (a LU2 e a conta rápida leem dela; rodar depois de mudar número ou cena)
    python3 provas_unicas_luta.py uma CHAVE GRAU [SEMENTE]                          uma luta na cena dela, narrada
As provas (LU1 a LU3) moram no provas_unicas.py, que chama este."""
import copy, json, os, random, re, sys
import luta, magia, unica, unica_luta, bichos
import tabelas as T, tabelas_unicas as U, tabelas_classes as TC, tabelas_bichos as TB
from pessoas import padrao, veste
from itens import item

NV, CAT = 50, 2             # a régua das classes (a CL1): nível 50, peças Raras
MAO = dict(fio='espada', haste='lança', peso='martelo', tiro='arco')
TRAD = dict(arcano='arcano', fe='fé', verde='verde', pacto='pacto')
FEITICOS = {'arcano': ['seta', 'lança-de-fogo', 'prender'], 'fé': ['bênção', 'castigo', 'cura'], 'verde': ['espinho', 'raízes', 'seiva'], 'pacto': ['sangria', 'mau-olhado', 'medo']}
_P = {}


def pessoa(nome, q, nv=NV, cat=None, tras=None):
    """um lutador do banco: q = a arma ('espada', 'lança', 'espada:adaga' com a segunda), 'mago:arcano', 'bicho:urso'"""
    ch = (nome, q, nv, cat, tras); cat_, cat = cat, CAT if cat is None else cat
    if ch in _P: return dict(_P[ch], equip=copy.deepcopy(_P[ch]['equip']))      # (a luta gasta a peça: cada uma abre com o ferro inteiro)
    q0, _, q1 = q.partition(':')
    if q0 == 'bicho': p = bichos.bicho(q1, nome, **({} if nv == NV else dict(nivel=nv)), **({} if cat_ is None else dict(cat=cat_)))
    elif q0 == 'mago': p = veste(padrao(nome, nv, molde='mago', maestria={q1: 6, 'cajado': 2}, feiticos=list(FEITICOS[q1]), tradicao=q1), armadura=('couro', cat), foco=('cajado', cat))
    elif q0 == 'solta': p = veste(padrao(nome, nv), arma=('espada', cat), armadura=('malha', cat))
    elif q0 == 'nu': p = veste(padrao(nome, nv, maestria={'punho': 5}), armadura=('malha', cat))
    else:
        p = veste(padrao(nome, nv, molde='arqueiro' if q0 in ('arco', 'besta') else 'guerreiro'), arma=(q0, cat), armadura=('malha', cat), escudo=cat if T.FAMILIAS[q0]['maos'] == 1 and not q1 else None, arma2=(q1, cat) if q1 else None)
    if tras if tras is not None else q0 in ('arco', 'besta', 'mago'): p['linha'] = 'trás'
    _P[ch] = p; return pessoa(nome, q, nv, cat_, tras)


def da_mao(k):
    """a arma de quem tem esta única: a que ela pede, ou a do primeiro caminho de luta da classe dela"""
    o = U.HABS[k]; pede = unica_luta.FEITIO.get(k, ('', '', '', ()))[3]; c = str(o.get('classe'))
    for w, a in (('haste', 'lança'), ('peso', 'martelo'), ('arco', 'arco'), ('tiro', 'arco'), ('lamina', 'espada'), ('mao_vazia', 'nu')):
        if w in pede: return a
    ks = re.findall(r'\w+', U.sem_acento(c.partition(':')[2] if ':' in c else ''))
    for q in ks:
        if q in MAO: return MAO[q]
    for q in ks:
        if q in TRAD: return 'mago:' + TRAD[q]
    return {'besteiro': 'besta', 'benzedor': 'mago:fé', 'runeiro': 'espada', 'boticario': 'espada', 'sangradeira': 'mago:pacto', 'chamador': 'mago:verde', 'lamina_centelha': 'espada'}.get(c, 'espada')


# ---------- AS CENAS ----------
# cena: n (quantos de cada lado: os meus, os deles) · meus/deles: as armas (o 1º dos meus é o dono) · nv: o nível dos deles · inicio · mais: o que se põe na luta montada
DUELO, TRES, QUATRO = dict(), dict(meus=['espada', 'arco'], deles=['espada', 'espada', 'arco']), dict(deles=['espada', 'espada', 'arco', 'arco'], nv=20, cat=1)
CENA = {
    'cancela': dict(inicio='longe', deles=['espada']), 'espera_javali': dict(inicio='longe', deles=['espada']), 'ponta_rubra': dict(inicio='longe', deles=['espada']), 'pedagio_sangue': dict(inicio='longe', deles=['espada']),
    'ps_haste_distancia': dict(inicio='longe', deles=['espada']), 'virote_guardado': dict(inicio='longe', deles=['espada']), 'tiro_de_aviso': dict(inicio='longe', deles=['espada']), 'correia_no_pulso': dict(inicio='longe', deles=['espada']),
    'lanca_sem_volta': dict(eu='lança:espada', inicio='longe', deles=['espada']), 'estacas_na_lama': dict(inicio='longe', deles=['espada']), 'passo_raio': dict(inicio='longe', deles=['arco']), 'divida_dois_passos': dict(inicio='longe', deles=['espada']),
    'linha_tripa': TRES, 'hoje_nao': TRES, 'vai_conta': TRES, 'duas_na_corda': TRES, 'linha_no_chao': TRES, 'limo_na_pedra': TRES, 'ps_tiro_olho': TRES, 'corpo_frente': TRES, 'por_cima_de_mim': TRES, 'quem_tocar_nele': TRES, 'ponta_e_conto': TRES, 'cerca_viva': TRES,
    'recarga_muralha': TRES, 'palavra_na_boca': dict(guardada='seta'), 'palavra_engolida': dict(deles=['mago:arcano']), 'frasco_atirado': dict(TRES, carga=1), 'ponto_mole': dict(meus=['espada', 'arco'], deles=['bicho:grifo'], cat=3),
    'o_posto': dict(TRES, posto=1), 'runa_volta': dict(eu='espada', encantos=['lança-de-fogo']), 'acende_tudo': dict(TRES, eu='espada', encantos=['raio', 'lança-de-fogo', 'seta'], encantos_deles=['raio', 'lança-de-fogo', 'seta']),
    'no_mesmo_corte': dict(sangra=1), 'faro_sangue': dict(sangra=1), 'capim_alto': dict(deles=['arco']), 'corta_corda': dict(deles=['arco']), 'escudo_alto': dict(TRES, deles=['arco', 'arco', 'arco', 'mago:arcano']), 'mao_feitico': dict(deles=['mago:arcano']), 'raio_na_vara': dict(TRES, deles=['espada', 'mago:arcano', 'mago:arcano']),
    'letra_na_carne': dict(deles=['mago:arcano']), 'haste_fincada': dict(TRES, eu='lança:espada', deles=['espada', 'mago:arcano', 'mago:arcano']), 'olha_a_freguesia': dict(deles=['arco']), 'golpe_fenda': dict(deles=['bicho:múmia']), 'sino_no_ar': dict(TRES, deles=['bicho:múmia'] * 3),
    'cansar_o_urso': dict(deles=['bicho:pantera']), 'montar_bravo': dict(deles=['bicho:grifo']), 'golpe_fera': dict(deles=['bicho:pantera']), 'cabeca_parede': dict(deles=['bicho:pantera'], trofeus=['pantera']), 'chamar_fera': dict(TRES, ermo=['lobo', 'urso', 'javali']),
    'ja_vi_maior': dict(TRES, deles=['bicho:múmia'] * 3), 'parentela': dict(pecas_fera=2), 'gume_que_bebe': dict(carga=1), 'gole_de_prova': dict(TRES, carga=1), 'meia_dose': dict(TRES, carga=1), 'remedio_de_longe': dict(TRES, carga=1), 'odre_rebentado': dict(carga=1),
    'nome_no_caderno': dict(TRES, eu='mago:pacto'), 'pele_emprestada': dict(TRES, eu='espada', ermo=['lobo', 'urso', 'javali']), 'fumo_na_ponta': dict(carga=1), 'fel_no_vento': dict(TRES, carga=1), 'cara_ou_corte': dict(prata=99), 'mao_goela': dict(eu='solta', deles=['mago:arcano']), 'escama_solta': dict(deles=['bicho:pantera']), 'golpe_orcs': dict(TRES, povo='orc'), 'golpe_cerco': QUATRO,
    'vale_cinco': QUATRO, 'venham_todos': dict(TRES), 'golpe_ponte': dict(meus=['arco', 'arco'], deles=['espada', 'espada', 'espada'], inicio='longe'), 'tombar_tronco': QUATRO, 'medo_para': dict(deles=['bicho:múmia']), 'nome_temido': dict(TRES), 'modo_rubro': dict(eu='mago:pacto'),
    'golpe_rito': dict(eu='espada'), 'pele_brasa': dict(sanha=1), 'troco': dict(), 'eco': dict(), 'grilhao': dict(TRES), 'toma_ferro': TRES, 'faca_no_rim': TRES, 'pancada_na_nuca': TRES, 'junta_no_lugar': dict(TRES, deles=['martelo', 'martelo', 'arco'], seu_no_chao=1), 'guarda_do_caido': dict(meus=['espada', 'arco'], deles=['espada', 'espada'], seu_caido=1), 'talho_despedida': dict(TRES, eu='espada:arco'),
    'ferida_repartida': TRES, 'ferro_partido': dict(), 'peca_mao': dict(), 'golpe_mestre': dict(), 'seta_de_arreio': TRES, 'seta_sem_ponta': TRES, 'ramo_cravado': dict(TRES), 'nome_na_seta': TRES, 'tres_pontas': TRES, 'seta_rancorosa': TRES, 'onde_a_seta_cai': dict(deles=['espada']), 'nao_treme': TRES,
    'morte_solta': dict(TRES), 'minha_conta': dict(eu='lança', meus=['espada', 'espada'], deles=['espada', 'espada', 'arco']), 'quantos_faltam': dict(meus=['espada', 'arco'], deles=['espada', 'espada'], seu_caido=1, viu_cair=1), 'acerto_de_contas': dict(TRES), 'osso_por_osso': dict(), 'corte_penitencia': dict(), 'ninguem_recua': TRES, 'pendao': TRES, 'formar': TRES, 'de_pe': dict(TRES, deles=['martelo', 'martelo', 'arco'], seu_no_chao=2),
    'chama_reino': TRES, 'chama_voto': TRES, 'fogo_todos': TRES, 'chama_morta': TRES, 'cuspir_brasa': dict(TRES), 'apaga_luz': dict(), 'golpe_torneio': dict(), 'eu_jurei': dict(), 'ja_morri': dict(), 'chao_devolve': dict(deles=['lança'], hab_deles=dict(rasteira=4)), 'licao_virada': dict(unica_deles='corta_fivela'), 'rente_a_orelha': dict(TRES),
    'fio_ultima_hora': dict(), 'roupa_de_espinho': dict(), 'ponta_garganta': dict(), 'casaco_vazio': dict(), 'gota_forte': dict(carga=1),      # (o Vapor nos Olhos quebra um frasco dos que ele traz: a cena dele tem frasco)
    'resiste_cabeca': dict(deles=['martelo'], deles_fx=dict(aturdir=2)), 'ps_peso_ombro': dict(deles=['martelo'], deles_fx=dict(aturdir=2)), 'vigilia_brasa': dict(tempo=['escuro'], deles=['martelo'], deles_fx=dict(aturdir=2)), 'firmeza_mestre': dict(deles=['martelo'], deles_fx=dict(aturdir=2)),
    'resiste_pernas': dict(deles=['martelo'], unica_deles='baque_de_volta'), 'resiste_sangue': dict(unica_deles='ferro_partido'), 'resiste_animo': dict(deles=['bicho:múmia']), 'resiste_exposto': dict(deles_fx=dict(expoe=True)), 'resiste_mana': dict(deles=['mago:verde']), 'resiste_veneno': dict(deles=['bicho:surucucu'] * 4),
    'resiste_fogo': dict(deles=['martelo'], deles_fx=dict(brasa=True)), 'couro_fervido': dict(deles=['martelo'], deles_fx=dict(brasa=True)), 'bolso_falso': dict(carga=1), 'cheiro_do_bando': dict(deles=['bicho:pantera']), 'encomenda_rei': dict(soldado=1), 'lua_costas': dict(tempo=['escuro']), 'mao_casa': dict(TRES, eu='mago:fé'),
    'correia_cintura': dict(meus=['espada', 'espada'], deles=['espada', 'espada', 'espada'], eu='arco'), 'runa_no_remendo': dict(eu='espada', deles=['mago:arcano']), 'virar_moita': dict(TRES, eu='arco', ermo=['lobo']), 'trecho_na_frente': dict(TRES), 'brasa_na_cinza': dict(deles=['martelo'], deles_fx=dict(brasa=True)), 'lamparina_acesa': dict(TRES, eu='mago:fé', tempo=['escuro']), 'dizimo_do_mato': dict(TRES, eu='mago:fé', deles=['bicho:múmia'] * 3),
    'ps_trad_mana': dict(eu='mago:arcano'), 'marca_ser': dict(marcado='Outro1'), 'molde': dict(obra=1), 'mortos_falam': dict(deles=['bicho:múmia']), 'pedra_conta': dict(meus=['espada'], deles=['espada', 'espada', 'espada'], lugar=dict(largura=2)), 'porta_minha': dict(TRES, lugar=dict(largura=2)), 'pe_mato': dict(eu='arco', deles=['espada'], ermo=['lobo'], inicio='colado'), 'gotas': dict(TRES, eu='mago:pacto', gotas='guarda', eu_sangro=1),
    'isca_no_frasco': dict(deles=['bicho:pantera'], carga=1), 'refrao': dict(eu='mago:arcano'), 'corpo_frente': dict(TRES, guarda=1), 'copo_batizado': dict(carga=1), 'oleo_do_altar': dict(TRES, deles=['bicho:múmia'] * 2, carga=1), 'tempera_azeda': dict(carga=1), 'verniz_de_runa': dict(carga=1)}


def cena(k):
    k = unica_luta._b(k); c = dict(CENA.get(k) or ()); quem, _, _, pede = unica_luta.FEITIO.get(k) or ('', '', '', ())      # (a do trio: a cena da do par)
    if k not in CENA:                                           # quem não tem cena própria: a que o alvo e o que ela pede dizem
        if 'aliado' in pede or 'aliado_colado' in pede or 'travado' in pede or quem in ('soali', 'ali', 'caido', 'ini2'): c.update(TRES)
        if 'travado' in pede: c['seu_no_chao'] = 1
        if quem == 'caido': c['seu_caido'] = 1
        if 'bicho' in pede: c['deles'] = ['bicho:pantera']
        if 'lanca' in pede: c['deles'] = ['mago:arcano']
        if 'ermo' in pede: c['ermo'] = ['lobo', 'urso', 'javali']
    c.setdefault('eu', da_mao(k)); c.update({a: b for a, b in TRES.items() if a not in c} if c['eu'].startswith('mago') and k in U.HABS and not U.da_luta(U.HABS[k]) else {})      # (o uso pequeno de quem lança: com os dele na frente, e o inimigo vindo)
    c.setdefault('deles', [c['eu']]); c.setdefault('meus', []); return c


def chave_da_cena(c): return json.dumps(c, sort_keys=True, ensure_ascii=False)


def monta(c, k=None, g=0, lado='A', controla=False, seguro=None):
    """a luta montada: os meus de um lado (o dono é o primeiro), os deles do outro; `k` no degrau `g`, ou ninguém com única nenhuma"""
    nossos = [pessoa('Dono', c['eu'], c.get('meu_nv', NV), c.get('meu_cat'), tras=c.get('tras'))] + [pessoa(f'Seu{i}', q) for i, q in enumerate(c['meus'], 2)]
    outros = [pessoa(f'Outro{i}', q, c.get('nv', NV), c.get('cat')) for i, q in enumerate(c['deles'], 1)]
    if c.get('hab_deles'): [p.update(habilidades=dict(c['hab_deles'])) for p in outros]
    if k and (unica_luta._b(k) not in unica_luta.FEITIO or k in TC.PASSIVA_LUTA): nossos[0]['classe'] = dict(chave='C:fio:9', nome='a prova', rar='Comum', degrau=g, voto=None, apagada=None, P=[], ps=[k])      # a passiva que a ficha da classe soma (classe.ficha)
    A, B = (nossos, outros) if lado == 'A' else (outros, nossos)
    
    if c.get('carga'): nossos[0]['carga'] = {'cura:2': 3, 'veneno:2': 1}
    if c.get('posto'): nossos[0]['no_posto'] = True
    S = luta.nova(A, B, inicio=c.get('inicio', 'perto'), quieto=seguro is None, ermo=c.get('ermo'), **{q: c[q] for q in ('tempo', 'lugar') if c.get(q)})
    f = next(x for x in S['L'] if x['nome'] == 'Dono')
    if c.get('encantos'): _encanta(S, [x for x in S['L'] if x['lado'] == f['lado']], c['encantos'])
    if c.get('encantos_deles'): _encanta(S, [x for x in S['L'] if x['lado'] != f['lado']], c['encantos_deles'])
    if c.get('carga'):
        f['leva'] = dict(carga={'remédio': 4, 'erva': 6, 'água benta': 2, 'óleo': 2, 'metal': 2, 'couro': 4, 'pano': 4, 'veneno': 2}, prata=c.get('prata', 60))
    f.setdefault('leva', dict(carga={'metal': 3, 'erva': 3, 'couro': 3, 'pano': 3, 'óleo': 1, 'água benta': 1, 'carvão': 2, 'madeira': 3, 'remédio': 2, 'comida': 2, 'matérias': 2}, prata=c.get('prata', 60)))
    for i in range(c.get('seu_no_chao') or 0): x = next(x for x in S['L'] if x['nome'] == f'Seu{i + 2}'); x['chao'] = True; x['atordoado'] = 2
    if c.get('seu_caido'): x = next(x for x in S['L'] if x['nome'] == 'Seu3'); x['pv'] = 0; x['estado'] = 'caido'
    if c.get('sangra'): [x['filetes'].append([8, 6, 'corte', False]) for x in S['L'] if x['lado'] != f['lado']]
    if c.get('eu_sangro'): f['filetes'].append([8, 6, 'corte', False]); f['mana'] = (f.get('mana_max') or 0) // 2
    if c.get('marcado'): f['ser_marcado'] = c['marcado']
    if c.get('povo'): [x.update(povo=c['povo']) for x in S['L'] if x['lado'] != f['lado']]
    if c.get('soldado'): [x.update(soldado=True) for x in S['L'] if x['lado'] != f['lado']]
    if c.get('guarda'): f['guarda'] = 'Seu2'
    if c.get('deles_fx'): [x['arma'].__setitem__('efeitos', {**(x['arma'].get('efeitos') or {}), **c['deles_fx']}) for x in S['L'] if x['lado'] != f['lado']]      # (a arma deles tem o efeito que a passiva encontra)
    if c.get('obra'):
        f['id'] = f.get('id') or 'dono'
        for x in S['L']:
            for pc in list(x['partes'].values()) if x['lado'] != f['lado'] else []: (S['itens'].get(pc['item']) or {}).update(feito_por=f['id'])
    if c.get('sanha'): f['sanha'] = 6; f['acesa'] = 'sanha'
    f.pop('unicas', None)
    if c.get('unica_deles'):
        for x in S['L']:
            if x['lado'] != f['lado']: _da(S, x, c['unica_deles'], 2)
    if k and unica_luta._b(k) in unica_luta.FEITIO:
        o = U.hab(k); _da(S, f, k, g)
        for a in ('uni_gotas', 'trofeus', 'pecas_fera'):
            if c.get(a.replace('uni_', '')): f[a] = c[a.replace('uni_', '')] if c[a.replace('uni_', '')] != 'guarda' else o['numeros'][U.GRAUS[g]]['guarda']      # (o frasco cheio: a gota se junta na luta de antes)
        if c.get('guardada'): f['uni_guardada'] = [c['guardada'], T.FEITICOS[c['guardada']]['grau'], T.FEITICOS[c['guardada']]['mana']]; f['mana'] -= T.FEITICOS[c['guardada']]['mana']      # (a Mana foi paga na hora de guardar)
        ms = [(o.get(q) or {}).get(U.GRAUS[g], {}).get('mana_custa') or 0 for q in ('numeros', 'luta_numeros')]
        if max(ms) and not f.get('mana_max'): f['mana_max'] = f['mana'] = 10      # (a classe que gasta Mana é de quem a tem: a mão de arma com a tradição por segunda mãe)
        if controla: f['controla'] = True
        unica_luta.prepara(S, f)
        if c.get('viu_cair'): unica_luta.ouve(S, 'aliado_caiu', f, quem=next(x for x in S['L'] if x['nome'] == 'Seu3'))      # (o que já caiu, ele viu cair)
    return S, f


def _da(S, f, k, g):
    """a única k no degrau g, posta em quem está na luta (sem passar pela classe)"""
    o = U.hab(k); gat = (list(o.get('gatilho_id') or []) if U.da_luta(o) else []); gat += [x for x in o.get('gatilho_luta') or [] if x not in gat]
    f['unicas'] = {k: dict(g=g, gat=gat, pal=list(U.palavras(o)), q=o['quando'])}; f.setdefault('leva', dict(carga={'metal': 3, 'erva': 3, 'óleo': 1}, prata=60)); S['unicas'] = True; unica_luta.prepara(S, f)


def _encanta(S, fs, fks):
    for f, fk in zip(fs, fks): f.setdefault('encantos', []).append(dict(item=f['arma']['item'], idx=0, feitico=fk, grau=T.FEITICOS[fk]['grau'], cat=CAT, carregado=True, dorme=False, nome='a peça de ' + f['nome'])); S['magia'] = True


def vitoria(c, k=None, g=0, n=200, seed=1):
    """a vitória do lado do dono, em pontos (0 a 100), espelhada (metade no lado A, metade no B); o empate e o impasse valem meio. E quantas vezes a única foi usada, por luta"""
    v = 0.0; usos = 0; feito = 0
    for lado in 'AB':
        luta.semente(seed + (7919 if lado == 'B' else 0)); m = n // 2
        for _ in range(m):
            S, f = monta(c, k, g, lado); luta.corre(S); v += 1 if S['fim'] == lado else 0 if S['fim'] in ('A', 'B') else 0.5; feito += 1
            if k: usos += (f.get('unica_usos') or {}).get(k, [0])[0]
    return 100 * v / feito, usos / feito


# ---------- A MEDIDA ----------
def mediveis(q='luta'):
    ks = [k for k, o in U.HABS.items() if (U.da_luta(o) or k in U.NA_LUTA) and o['raridade'] in TC.ESCADA and not k.startswith('dano_')]      # (o dano fixo da Lendária se mede com a classe inteira: a CL1)
    return ks if q == 'luta' else [k for k in ks if U.HABS[k]['raridade'] == q] if q in TC.ESCADA else q.split(',')


def _uma_medida(a):
    c, k, g, n, seed = a; return vitoria(c, k, g, n, seed)


def mede(n, q='luta', saida=None, fila=2):
    """[(k, a raridade, entrada, plena, usos)]: os pontos na cena dela, a pessoa com ela menos a mesma pessoa sem ela, contra os mesmos"""
    import concurrent.futures as cf
    ks = mediveis(q); cs = {k: cena(k) for k in ks}; base = {chave_da_cena(c): c for c in cs.values()}
    L = [(c, None, 0, 2 * n, 11) for c in base.values()] + [(cs[k], k, g, n, 11) for k in ks for g in (0, 2)]
    with cf.ProcessPoolExecutor(max_workers=fila) as ex:
        it = ex.map(_uma_medida, L, chunksize=1); b = {q_: next(it)[0] for q_ in base}; out = _linhas(n, ks, cs, b, it)
    if saida: json.dump(out, open(saida, 'w'), ensure_ascii=False, indent=0)
    return out


# ---------- AS PROVAS (LU1 a LU3; o provas_unicas.py as chama) ----------
MEDIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dados', 'medida_unicas.json')      # a medida guardada: {k: {n: lutas por casa, sig: a assinatura dos números, p: [entrada, plena]}}


def assina(k):
    """a assinatura dos números de luta de uma única e da cena dela: mudou um dos dois, a medida guardada não vale mais"""
    import hashlib
    o = U.HABS[k]; return hashlib.sha1(json.dumps([o.get('numeros') if U.da_luta(o) or k in U.NA_LUTA else None, o.get('luta_numeros'), cena(k)], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]


def guarda(n, q='luta'):
    """mede e guarda em MEDIDA (só as pedidas; as outras ficam como estão): a prova LU2 e a conta rápida (conta._unica) leem dela"""
    try: G = json.load(open(MEDIDA, encoding='utf-8'))
    except OSError: G = {}
    vivas = set(mediveis()); G = {k: v for k, v in G.items() if k in vivas}
    for m in mede(n, q): G[m['k']] = dict(n=n, sig=assina(m['k']), p=[m['entrada'], m['plena']])
    open(MEDIDA, 'w', encoding='utf-8').write('{\n' + ',\n'.join(f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(G[k])}' for k in sorted(G)) + '\n}\n')


SO_TETO = {'golpe_mestre': 'o Legatário, só com as habilidades e as passivas, já entra em +17, e a régua da classe inteira (CL1, CL4) para antes: o golpe leva o que sobra', 'peca_mao': 'o que ela vale é a sintonia (o poder de lenda sem pedir lugar dobrado); na luta, um golpe por dia', 'firmeza_mestre': 'o +4 é de sempre: é passiva de fato, e o que ela segura só vem de quem sacode ou assusta', 'linha_tripa': 'não ganha a luta, poupa os seus: a medida dela é a dos mortos (CU13 e a regra da gente)', 'hoje_nao': 'segura quem ia morrer: a medida dela é a dos mortos, não a da vitória'}      # as que valem fora da cena medida, ou que a classe inteira segura: a entrada não se cobra, só o teto


def a_ordem(S, f, k, teima=False):
    """o texto da ordem que o juízo do robô daria agora a esta única, ou None: `Dono: fazer PALAVRA [como] [em ALVO [e ALVO] | casa N]`"""
    n = unica.luta_n(f, k); es = luta.inimigos(S, f)
    if not es or f['estado'] != 'pe': return None
    unica_luta._luta(); unica_luta._troca_certa(S, f, k); j = unica_luta._julga(S, f, k, n, es)
    if (not j or unica_luta._nao(S, f, k, n, *j)) and teima:      # (o robô não a quer; o jogador pode mandar assim mesmo: o primeiro alvo que ela aceita)
        quem = unica_luta.FEITIO[k][0]; ali = [g for g in S['L'] if g['lado'] == f['lado'] and g['estado'] in ('pe', 'caido')]; per = sorted(es, key=lambda e: luta.dist(f, e)); comos = [None] + list(n.get('opcoes') or ()) + list(U.formas(U.HABS[k])[0])
        als_ = [[e] for e in (per if quem == 'ini' else ali if quem in ('ali', 'soali', 'caido') else per + ali)] if quem in ('ini', 'ali', 'soali', 'caido', 'quem') else [[a, b] for a in per for b in per if a is not b] if quem == 'ini2' else [[]]
        j = next(((a, x, q) for q in comos for a in als_ for x in ([f['x'] + d * luta.frente(f) for d in (1, 2, 3, -1, -2, 0)] if quem == 'casa' else [None]) if unica_luta._nao(S, f, k, n, a, x, q) is None), None)
    if not j or unica_luta._nao(S, f, k, n, *j): return None
    als, casa, como = j; w = U.palavras(U.HABS[k])[0]
    return f"Dono: fazer {w}{' ' + como if como else ''}" + (f" em {' e '.join(e['nome'] for e in als)}" if als else f' casa {casa}' if casa is not None else '')


def _marca(S): return [(x['nome'], round(x['pv'], 1), x['x'], x['chao'], x['atordoado'], x['estado'], bool(x['abalado']), len(x['filetes']), bool(x['sangra']), len(x.get('uni') or ())) for x in S['L']] + [len(S.get('uni_auras') or ()), len(S.get('uni_chao') or ()), sorted(S['tempo'])]


def _acontece(k, g, tentativas=60):
    """a única k acontece numa luta da cena dela? A de ordem: o jogador a manda (o texto que o juízo do robô daria), o registro a narra com o nome, e o campo fica diferente do da mesma luta, com o mesmo dado, sem ela.
    A que se arma sozinha e a passiva: a luta em que ela entra sai diferente da mesma luta sem ela. Devolve (jeito, a semente) ou (None, o porquê)"""
    o = U.HABS[k]; c = cena(k); manda = k in unica_luta.FEITIO and unica_luta.FEITIO[k][2] not in ('reage', 'passiva') and bool(U.palavras(o)); nm = unica_luta._nm(k).lower() if k in unica_luta.FEITIO else None; por = 'nunca coube'
    for s in range(1, tentativas + 1):
        luta.semente(s); S, f = monta(c, k, g, controla=manda, seguro=1); dada = None
        if not manda: luta.corre(S)
        else:
            alvo = next(x['nome'] for x in S['L'] if x['lado'] != f['lado'])
            while not S['fim'] and S['r'] < 12:
                if f['estado'] == 'pe' and not dada:
                    txt = a_ordem(S, f, k, S['r'] >= 2)
                    if txt: luta.ordem(S, txt); dada = (txt, len(S['log']))
                    elif S['r'] == 0 and k == 'refrao': luta.ordem(S, 'Dono: lancar seta')
                    elif S['r'] == 0: es = [x['nome'] for x in luta.de_pe(S, luta.outro(f['lado']))]; luta.ordem(S, f'Dono: atacar {es[0]}')
                luta.rodada(S)
                if dada: break
        novo = S['log'][dada[1]:] if dada else S['log']; usou = (f.get('unica_usos') or {}).get(k, [0])[0] or nm and any(nm in l.lower() for l in novo)
        if manda and not dada: continue
        if manda and not usou: por = f'a ordem `{dada[0]}` não saiu: ' + ' / '.join(l.strip() for l in novo if 'Dono' in l)[:140]; continue
        if not usou and k in unica_luta.FEITIO and unica_luta.FEITIO[k][2] == 'reage' and k != 'firmeza_mestre': continue      # (a Firmeza do Mestre também é +4 sempre)
        luta.semente(s); R, h = monta(c, None, 0, seguro=1); r = S['r']
        if manda:
            for l in ([] if S['r'] == 1 else [1]): pass
        if not manda:
            luta.corre(R)
            if R['log'] != S['log'] or [x.get('mana') for x in R['L']] != [x.get('mana') for x in S['L']]: return ('arma-se' if usou else 'passiva'), s
            por = 'a luta com ela é igual à luta sem ela'; continue
        i = next((i for i, l in enumerate(novo) if nm in l.lower()), None)
        if i is None: por = f'a ordem `{dada[0]}` saiu sem o nome no registro'; continue
        if len(novo) > i + 1 or _marca(S) != _marca(R): return 'ordem', s
        por = 'nada mudou no campo'
    return None, por


def _juntos(cheio=True):
    """o que vai junto da única de outro: os sabores do feito torto (o que é da luta), os 17 remates do trio e, cheio, a do trio de cada par de luta (gasta e remata). → (quantos, os que nunca saíram)"""
    sab = [k for k, o in U.HABS.items() if k.startswith('sabor_') and U.da_luta(o)]; ruins = []
    pares = [k for k in unica_luta.FEITIO if str(U.HABS[k].get('classe')).startswith('X:') and U.da_luta(U.HABS[k])] if cheio else []
    for b in pares:
        z = next(z for z in ('haste', 'peso', 'fio') if z not in U.HABS[b]['classe'][2:].split('+')); k = f'{b}+{z}'; ok = False
        for s in range(1, 61):
            luta.semente(s); S, f = monta(cena(b), k, 2, seguro=1); luta.corre(S)
            if (f.get('unica_usos') or {}).get(k, [0])[0] and any('    o remate (' in l for l in S['log']): ok = True; break
        if not ok: ruins.append(f'{k}: nunca rematou')
    for k, b in [(s, 'duas_na_corda') for s in sab] + [(z, 'corte_penitencia' if z not in ('fio', 'fé') else 'raio_na_vara' if z == 'fio' else 'tombar_tronco') for z in U.REMATES]:
        nm = unica_luta._nm(k) if k in sab else f"o remate ({U.REMATES[k]['palavras'][0]})"; saiu = False
        for s in range(1, 61):
            luta.semente(s); S, f = monta(dict(cena(b), **TRES), b if k in sab else f'{b}+{U.sem_acento(k)}', 2, seguro=1)
            if k in sab: f['unicas'][b]['torto'] = True; f['unicas'][k] = dict(g=2, gat=[], pal=[], q='passiva')
            luta.corre(S)
            if any(nm in l for l in S['log']): saiu = True; break
        if not saiu: ruins.append(k)
    return len(sab) + len(U.REMATES) + len(pares), ruins


def _acao_no_texto():
    """o texto do preço diz a ação que o número gasta: [as que dizem uma coisa e fazem outra]"""
    ruins = []
    for k, (_, _, jeito, _) in unica_luta.FEITIO.items():
        o = U.HABS[k]; ac = max(U.numeros_luta(o, g).get('acao') or 0 for g in (0, 1, 2)); t = f"{o['preco'] or ''} {o.get('ordem') or ''}" if U.da_luta(o) else o.get('luta_extra') or o['preco'] or ''
        t = re.sub(r'1 ação a menos|nenhuma ação|custa 1 ação|perde a ação|perde uma ação|gastar 1 ação', '', t); livre = 'sem gastar ação' in t or 'não gasta ação' in t; gasta = not livre and bool(re.search(r'\b1 ação|2 ações|a ação d|turno inteiro', t))
        if jeito not in ('passiva', 'reage', 'arma') and bool(ac) != gasta: ruins.append(f"{k}: o número gasta {ac}, e o texto diz {'que gasta' if gasta else 'que não'}")
    return ruins


def lu1(n):
    ks = sorted(unica_luta.FEITIO) + [k for k in mediveis() if k not in unica_luta.FEITIO]; ruins = []; jeitos = {}
    for k in ks:
        for g in ((0, 2) if n >= 100 else (2,)):
            j, s = _acontece(k, g); jeitos[j] = jeitos.get(j, 0) + 1
            if not j: ruins.append(f'{k} ({U.GRAUS[g]}): {s}')
    q, mortos = _juntos(n >= 100); ruins += mortos + _acao_no_texto()
    return [('LU1 TODA ÚNICA ACONTECE NA LUTA (a tarefa a chamou CU4): uma luta para cada uma, na cena dela, no degrau de entrada e na Plena; a de ordem sai pela ordem do jogador, com o nome no registro e o efeito no campo; a que se arma sozinha e a passiva mudam a luta, com o mesmo dado; e os sabores do feito torto, os remates e as do trio saem; e o texto diz a ação que o número gasta',
             f"{len(ks)} únicas; {', '.join(f'{b} de {a}' for a, b in jeitos.items() if a)}; {q} sabores, remates e trios; {len(ruins)} mortas{': ' + '; '.join(ruins[:8]) if ruins else ''}", not ruins)]


def fora_da_faixa(m, folga=TC.FOLGA):
    """[o que está fora da escada da raridade]: a entrada na faixa de entrada (a passiva e a de reação que só espera: só o teto), a Plena no teto; o erro da medida conta a favor"""
    k = m['k']; o = U.HABS[k]; (lo, hi), top = TC.ESCADA[o['raridade']]['valor']; x, y = m['p']; er = 1.5 * 100 * (0.375 / m['n']) ** 0.5; out = []
    if o['quando'] != 'passiva' and k not in SO_TETO and x < lo - folga - er: out.append(f'{k} fraca na entrada ({x:+.1f}; {lo} a {hi})')
    if x > hi + folga + er: out.append(f'{k} forte na entrada ({x:+.1f}; {lo} a {hi})')
    if y > top + folga + er: out.append(f'{k} acima do teto na Plena ({y:+.1f}; {top})')
    return out


CRESCE_FORA = {'morte_solta': 'na Plena vale uma vez por luta, e não por dia: a cena mede uma luta só', 'palavra_engolida': 'na Plena alcança o feitiço de grau 3 e o solta de volta: a cena tem os de grau 1 e 2'}      # as que crescem no que a cena não mede


def nao_cresce(m):
    """(a equipe, catálogo) o que não se sente da Recebida à Plena: nas que se usam (a passiva não), a Plena rende pelo menos 3 pontos a mais, ou dá um uso a mais. O motivo, ou None"""
    k = m['k']; o = U.HABS[k]
    if o['quando'] == 'passiva' or k in CRESCE_FORA: return None
    a, z = (U.numeros_luta(o, g) for g in (0, 2)); x, y = m['p']; vezes = lambda n: (n.get('usos') or 1) * (n.get('golpes') or 1)      # (a que pega um segundo homem vale um uso a mais; a que não conta usos, como o Troco, conta os golpes)
    return None if vezes(z) > vezes(a) or y - x >= CRESCE - 1e-9 else f'{k} não cresce ({x:+.1f} na Recebida, {y:+.1f} na Plena)'


CRESCE = 3                  # quantos pontos a Plena rende acima da Recebida, no mínimo, sem uso a mais


def lu2(n):
    try: G = json.load(open(MEDIDA, encoding='utf-8'))
    except OSError: G = {}
    ks = mediveis(); sem = [k for k in ks if k not in G]; velha = [k for k in ks if k in G and G[k]['sig'] != assina(k)]; fora = [t for k in ks if k in G for t in fora_da_faixa(dict(G[k], k=k))]
    fora += [t for k in ks if k in G for t in [nao_cresce(dict(G[k], k=k))] if t]      # (a equipe, catálogo) a Plena se sente: 3 pontos a mais, ou um uso a mais
    r = random.Random('lu2'); am = r.sample([k for k in ks if k in G], min(12 if n >= 100 else 4, len(G))); longe = []; er = 100 * (0.25 / n + 0.125 / n) ** 0.5
    for k in am:                                                # a amostra: a medida guardada é a de hoje
        c = cena(k); s = vitoria(c, None, 0, 2 * n, 77)[0]; x = vitoria(c, k, 2, n, 77)[0] - s
        if abs(x - G[k]['p'][1]) > 3.2 * er: longe.append(f"{k}: {x:+.1f}, a guardada {G[k]['p'][1]:+.1f}")
    return [('LU2 AS FAIXAS (a tarefa a chamou CU5): cada única de luta, na cena que lhe serve, contra a mesma pessoa sem ela: a entrada na faixa da ESCADA da raridade, a Plena até o teto, e a que se usa cresce da Recebida à Plena (3 pontos, ou um uso a mais) (a medida guardada em dados/medida_unicas.json, com a assinatura dos números; e uma amostra medida agora)',
             f"{len(ks)} medidas ({min((G[k]['n'] for k in ks if k in G), default=0)} lutas por casa, no mínimo); fora da faixa: {len(fora)}{': ' + '; '.join(fora[:10]) if fora else ''}; sem medida: {len(sem)}; medida velha: {len(velha)}{' (' + ', '.join(velha[:6]) + ')' if velha else ''}; a amostra de hoje: {len(am) - len(longe)} de {len(am)} a até 3 erros{': ' + '; '.join(longe) if longe else ''}",
             not (sem or velha or fora or longe))]


def lu3(n):
    import provas_unicas as P
    m = 2000 if n >= 300 else max(60, n * 5); erros = []; usos = {}; longas = 0; velho = unica.luta_gasta
    def conta(S, f, k, *a, **x): b = unica_luta._b(k); usos[b] = usos.get(b, 0) + 1; return velho(S, f, k, *a, **x)
    unica.luta_gasta = conta
    try:
        for i in range(m):
            try: S = P._uma_luta(i); longas += not S['fim']
            except Exception as e: erros.append(f'{i}: {type(e).__name__} {e}'[:110])
    finally: unica.luta_gasta = velho
    return [('LU3 O ROBÔ AS USA E NÃO TRAVA (a tarefa a chamou CU6): lutas ao acaso, três contra três, com classes sorteadas; sem erro nem laço',
             f"{m} lutas; {len(erros)} erros{': ' + '; '.join(erros[:4]) if erros else ''}; {longas} sem fim no limite de rodadas; {len(usos)} únicas usadas, {sum(usos.values())} vezes ({sum(usos.values()) / m:.1f} por luta)", not erros and longas <= m * 0.02 and len(usos) >= (100 if m >= 500 else 40))]


CARGA_LU4 = ('erva:0', 'madeira:0', 'couro:0', 'osso:0', 'metal:0', 'peçonha:0', 'cura:0', 'veneno:0', 'antídoto:0', 'comida', 'remédio', 'água benta')
def lu4(n):
    """a pessoa do mundo faz a única que gasta alguma coisa, e a luta volta ao estado pelo ato.luta_fecha: a carga, a prata, os usos do dia, o cansaço, a dívida"""
    import gera, ato, estado, mercado, provas_unicas as P
    E0, _ = P.quieto(gera.mundo, 1); r = random.Random('LU4'); dona = {}
    for z, fx in TC.catalogo(1, E0['mundo'].get('cronica')).items(): [dona.setdefault(q, (z, fx)) for q in fx['P']]
    ks = [k for k in unica_luta.FEITIO if k in dona for x in [U.numeros_luta(U.hab(k), 2)] if set(x) & {'materia_custa', 'prata', 'cansaco', 'divida', 'fome'} or x.get('por') == 'dia']
    gs = sorted(p for p, g in E0['gente'].items() if g['estado'] == 'vivo' and not g.get('jogador') and g.get('pv') and isinstance(g.get('classe'), dict)); ruins = []; conta = dict(carga=0, prata=0, uso=0, cansaco=0); usou = 0
    for i, k in enumerate(ks * (1 if n < 100 else 3)):
        E = copy.deepcopy(E0); pid = r.choice(gs); p = E['gente'][pid]; o = U.hab(k); g = i // len(ks) if n >= 100 else 2; z, fx = dona[k]; p['classe'] = dict(p['classe'], chave=z, nome=fx['nome'], rar=fx['rar'], degrau=g, P=list(fx['P']), ps=list(fx['ps']), voto=None, apagada=None)
        c = p.setdefault('carga', {}); [c.__setitem__(m, c.get(m, 0) + 4) for m in CARGA_LU4]; c0 = dict(c); prata0 = p['moedas']; total = mercado.prata_do_mundo(E); luta.semente(4000 + i)
        try:
            S, f = monta(cena(k), k, g, seguro=1); [c.__setitem__(m, 6) for m in ('cura:1', 'cura:2', 'veneno:1', 'veneno:2', 'mana:1', 'mana:2')]; c0 = dict(c); f['id'] = pid; f['leva'] = dict(carga=dict(c), prata=p['moedas']); S['mundo'] = True; luta.corre(S); f['pv'] = min(f['pv'], p['pv']); P.quieto(ato.luta_fecha, E, S); v = estado.valida(E)
        except (Exception, SystemExit) as e: ruins.append(f'{k}: {type(e).__name__} {e}'[:120]); continue
        n_ = (f.get('unica_usos') or {}).get(k, [0])[0]; usou += bool(n_); q = f.get('uni_gasto') or {}; p = E['gente'][pid]; d = f.get('uni_prata', 0)
        conta['carga'] += bool(q); conta['prata'] += bool(d); conta['uso'] += k in ((p.get('marca') or {}).get('unicas') or {})
        if v: ruins.append(f'{k}: o estado: {v[0]}'[:120])
        if any(p['carga'].get(b, 0) > c0[b] - x for b, x in q.items()): ruins.append(f'{k}: a carga não desceu ({q})')
        if d > 0 and p['moedas'] > prata0 - min(d, prata0): ruins.append(f'{k}: a prata não saiu ({d})')
        if mercado.prata_do_mundo(E) != total: ruins.append(f'{k}: a prata do mundo mudou: {mercado.prata_do_mundo(E) - total:+}')
        if n_ and f['estado'] != 'morto' and U.numeros_luta(o, g).get('por') == 'dia' and o['dominio'] == 'luta' and k not in ((p.get('marca') or {}).get('unicas') or {}): ruins.append(f'{k}: o uso do dia não voltou')
    return [('LU4 O FECHO: a única que gasta matéria, prata, corpo ou o uso do dia, feita por gente do mundo, volta ao estado pelo ato.luta_fecha: a carga e a prata descem, a prata não some nem nasce, o uso do dia fica marcado, o estado inteiro',
             f"{len(ks)} únicas; usadas em {usou} lutas; mexeram na carga {conta['carga']}, na prata {conta['prata']}, no uso do dia {conta['uso']}; {len(ruins)} erradas{': ' + '; '.join(ruins[:5]) if ruins else ''}", not ruins and usou > len(ks) // 2)]


def _linhas(n, ks, cs, b, it):
    out = []
    for k in ks:
        o = U.HABS[k]; s = b[chave_da_cena(cs[k])]; e, t = next(it), next(it); (lo, hi), top = TC.ESCADA[o['raridade']]['valor']; x, y = e[0] - s, t[0] - s; erro = 100 * (0.25 / n + 0.25 / (2 * n)) ** 0.5
        out.append(dict(k=k, rar=o['raridade'], entrada=round(x, 1), plena=round(y, 1), usos=[round(e[1], 2), round(t[1], 2)], sem=round(s, 1), erro=round(erro, 1), faixa=[lo, hi, top]))
        ps = o['quando'] == 'passiva'; nota = ('passiva ' if ps else 'FRACA ' if x < lo - TC.FOLGA else 'FORTE ' if x > hi + TC.FOLGA else '') + ('TETO ' if y > top + TC.FOLGA else '') + ('PLENA<ENTRADA' if y < x - 2 * erro else '')
        print(f"{k:20} {o['raridade'][:4]} {x:+6.1f} {y:+6.1f}  ({lo}-{hi}, {top}) usos {e[1]:.2f} {t[1]:.2f} sem {s:.0f}  {nota}", flush=True)
    return out


def main():
    a = sys.argv[1:]
    if a and a[0] == 'uma':
        c = cena(a[1]); luta.semente(int(a[3]) if len(a) > 3 else 1); S, f = monta(c, a[1], int(a[2]), seguro=1); luta.corre(S); print('\n'.join(S['log'])); print('fim:', S['fim'], '| usos:', f.get('unica_usos')); return
    if a and a[0] == 'guarda': return guarda(int(a[1]), a[2] if len(a) > 2 else 'luta')
    if a and a[0] == 'mede': return mede(int(a[1]), a[2] if len(a) > 2 else 'luta', a[3] if len(a) > 3 else None)
    print(__doc__)


if __name__ == '__main__': main()
