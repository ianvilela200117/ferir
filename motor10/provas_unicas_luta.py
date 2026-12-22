#!/usr/bin/env python3
"""O BANCO DAS ÚNICAS NA LUTA (a etapa 310, a parte 10): a cena que serve a cada única, e o que ela vale nela, em pontos de vitória contra a mesma pessoa sem ela.
    python3 provas_unicas_luta.py mede N [CHAVE,CHAVE|Comum|luta] [saida.json]      as faixas, uma linha por única (N lutas por casa)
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
    'duas_na_corda': TRES, 'linha_no_chao': TRES, 'limo_na_pedra': TRES, 'mao_casa': dict(TRES, eu='mago:fé'), 'ps_tiro_olho': TRES, 'corpo_frente': TRES, 'por_cima_de_mim': TRES, 'quem_tocar_nele': TRES, 'ponta_e_conto': TRES, 'cerca_viva': TRES,
    'recarga_muralha': TRES, 'refrao': dict(), 'palavra_na_boca': dict(guardada='seta'), 'palavra_engolida': dict(deles=['mago:arcano']), 'frasco_atirado': dict(TRES, carga=1), 'ponto_mole': dict(meus=['espada', 'arco'], deles=['bicho:grifo'], cat=3),
    'o_posto': dict(TRES, posto=1), 'ps_peso_ombro': dict(deles=['martelo']), 'runa_volta': dict(eu='espada', encantos=['lança-de-fogo']), 'acende_tudo': dict(TRES, eu='espada', encantos=['seta', 'espinho'], encantos_deles=['seta', 'espinho']),
    'no_mesmo_corte': dict(sangra=1), 'faro_sangue': dict(sangra=1), 'pe_mato': dict(ermo=['lobo']), 'capim_alto': dict(deles=['arco']), 'corta_corda': dict(deles=['arco']), 'escudo_alto': dict(TRES, deles=['arco', 'arco', 'mago:arcano']), 'mao_feitico': dict(deles=['mago:arcano']), 'raio_na_vara': dict(TRES, deles=['espada', 'mago:arcano', 'mago:arcano']),
    'letra_na_carne': dict(deles=['mago:arcano']), 'haste_fincada': dict(TRES, eu='lança:espada', deles=['espada', 'mago:arcano', 'mago:arcano']), 'olha_a_freguesia': dict(deles=['arco']), 'golpe_fenda': dict(deles=['bicho:múmia']), 'sino_no_ar': dict(TRES, deles=['bicho:múmia'] * 2),
    'cansar_o_urso': dict(deles=['bicho:pantera']), 'montar_bravo': dict(deles=['bicho:grifo']), 'golpe_fera': dict(deles=['bicho:pantera']), 'cabeca_parede': dict(deles=['bicho:pantera'], trofeus=['pantera']), 'chamar_fera': dict(TRES, ermo=['lobo', 'urso', 'javali']),
    'ja_vi_maior': dict(TRES, deles=['bicho:múmia'] * 3), 'parentela': dict(pecas_fera=2), 'gume_que_bebe': dict(carga=1), 'gole_de_prova': dict(TRES, carga=1), 'meia_dose': dict(TRES, carga=1), 'remedio_de_longe': dict(TRES, carga=1), 'odre_rebentado': dict(carga=1),
    'nome_no_caderno': dict(deles=['espada']), 'fumo_na_ponta': dict(carga=1), 'fel_no_vento': dict(TRES, carga=1), 'cara_ou_corte': dict(prata=99), 'mao_goela': dict(eu='solta', deles=['mago:arcano']), 'escama_solta': dict(deles=['bicho:pantera']), 'golpe_orcs': dict(TRES), 'golpe_cerco': QUATRO,
    'vale_cinco': QUATRO, 'venham_todos': dict(TRES), 'golpe_ponte': QUATRO, 'tombar_tronco': QUATRO, 'medo_para': dict(deles=['bicho:múmia']), 'nome_temido': dict(TRES), 'gotas': dict(TRES, eu='mago:pacto', gotas=1), 'modo_rubro': dict(eu='mago:pacto'),
    'golpe_rito': dict(eu='espada'), 'pele_brasa': dict(sanha=1), 'troco': dict(), 'eco': dict(), 'grilhao': dict(TRES), 'toma_ferro': TRES, 'faca_no_rim': TRES, 'pancada_na_nuca': TRES, 'junta_no_lugar': dict(TRES, deles=['martelo', 'martelo', 'arco'], seu_no_chao=1), 'guarda_do_caido': dict(meus=['espada', 'arco'], deles=['espada', 'espada'], seu_caido=1), 'talho_despedida': dict(TRES, eu='espada:arco'),
    'ferida_repartida': TRES, 'ferro_partido': dict(), 'peca_mao': dict(), 'golpe_mestre': dict(), 'seta_de_arreio': TRES, 'seta_sem_ponta': TRES, 'ramo_cravado': dict(TRES), 'nome_na_seta': TRES, 'tres_pontas': TRES, 'seta_rancorosa': TRES, 'onde_a_seta_cai': dict(TRES), 'nao_treme': TRES,
    'firmeza_mestre': dict(deles=['martelo']), 'morte_solta': dict(TRES), 'minha_conta': dict(TRES), 'quantos_faltam': dict(TRES, seu_caido=1), 'acerto_de_contas': dict(TRES), 'osso_por_osso': dict(), 'corte_penitencia': dict(), 'ninguem_recua': TRES, 'pendao': TRES, 'formar': TRES, 'de_pe': dict(TRES, deles=['martelo', 'martelo', 'arco'], seu_no_chao=2),
    'chama_reino': TRES, 'chama_voto': TRES, 'fogo_todos': TRES, 'chama_morta': TRES, 'cuspir_brasa': dict(TRES), 'apaga_luz': dict(), 'golpe_torneio': dict(), 'eu_jurei': dict(), 'ja_morri': dict(), 'chao_devolve': dict(deles=['martelo']), 'licao_virada': dict(unica_deles='corta_fivela'), 'rente_a_orelha': dict(TRES),
    'fio_ultima_hora': dict(), 'roupa_de_espinho': dict(), 'ponta_garganta': dict(), 'casaco_vazio': dict(),
    'resiste_cabeca': dict(deles=['martelo']), 'resiste_pernas': dict(deles=['martelo']), 'resiste_sangue': dict(), 'resiste_animo': dict(deles=['bicho:múmia']), 'resiste_exposto': dict(), 'resiste_mana': dict(deles=['mago:arcano']), 'resiste_veneno': dict(deles=['mago:verde']),
    'resiste_fogo': dict(deles=['mago:arcano'])}


def cena(k):
    c = dict(CENA.get(k) or ()); c.setdefault('eu', da_mao(k)); c.setdefault('deles', [c['eu']]); c.setdefault('meus', []); return c


def chave_da_cena(c): return json.dumps(c, sort_keys=True, ensure_ascii=False)


def monta(c, k=None, g=0, lado='A', controla=False, seguro=None):
    """a luta montada: os meus de um lado (o dono é o primeiro), os deles do outro; `k` no degrau `g`, ou ninguém com única nenhuma"""
    nossos = [pessoa('Dono', c['eu'], c.get('meu_nv', NV), c.get('meu_cat'), tras=c.get('tras'))] + [pessoa(f'Seu{i}', q) for i, q in enumerate(c['meus'], 2)]
    outros = [pessoa(f'Outro{i}', q, c.get('nv', NV), c.get('cat')) for i, q in enumerate(c['deles'], 1)]
    if k and k not in unica_luta.FEITIO: nossos[0]['classe'] = dict(chave='C:fio:9', nome='a prova', rar='Comum', degrau=g, voto=None, apagada=None, P=[], ps=[k])      # a passiva que a ficha da classe soma (classe.ficha)
    A, B = (nossos, outros) if lado == 'A' else (outros, nossos)
    
    if c.get('carga'): nossos[0]['carga'] = {'cura:2': 3, 'veneno:2': 1}
    if c.get('posto'): nossos[0]['no_posto'] = True
    S = luta.nova(A, B, inicio=c.get('inicio', 'perto'), quieto=seguro is None, ermo=c.get('ermo'))
    f = next(x for x in S['L'] if x['nome'] == 'Dono')
    if c.get('encantos'): _encanta(S, [x for x in S['L'] if x['lado'] == f['lado']], c['encantos'])
    if c.get('encantos_deles'): _encanta(S, [x for x in S['L'] if x['lado'] != f['lado']], c['encantos_deles'])
    if c.get('carga'):
        f['leva'] = dict(carga={'remédio': 4, 'erva': 6, 'água benta': 2, 'óleo': 2, 'metal': 2, 'couro': 4, 'pano': 4, 'veneno': 2}, prata=c.get('prata', 60))
    f.setdefault('leva', dict(carga={'metal': 3, 'erva': 3, 'couro': 3, 'pano': 3, 'óleo': 1, 'água benta': 1, 'carvão': 2, 'madeira': 3}, prata=c.get('prata', 60)))
    for i in range(c.get('seu_no_chao') or 0): x = next(x for x in S['L'] if x['nome'] == f'Seu{i + 2}'); x['chao'] = True; x['atordoado'] = 2
    if c.get('seu_caido'): x = next(x for x in S['L'] if x['nome'] == 'Seu3'); x['pv'] = 0; x['estado'] = 'caido'
    if c.get('sangra'): [x['filetes'].append([8, 6, 'corte', False]) for x in S['L'] if x['lado'] != f['lado']]
    if c.get('sanha'): f['sanha'] = 6; f['acesa'] = 'sanha'
    f.pop('unicas', None)
    if c.get('unica_deles'):
        for x in S['L']:
            if x['lado'] != f['lado']: _da(S, x, c['unica_deles'], 2)
    if k and k in unica_luta.FEITIO:
        o = U.HABS[k]; _da(S, f, k, g)
        for a in ('uni_gotas', 'trofeus', 'pecas_fera'):
            if c.get(a.replace('uni_', '')): f[a] = c[a.replace('uni_', '')]
        if c.get('guardada'): f['uni_guardada'] = [c['guardada'], T.FEITICOS[c['guardada']]['grau'], T.FEITICOS[c['guardada']]['mana']]; f['mana'] -= T.FEITICOS[c['guardada']]['mana']      # (a Mana foi paga na hora de guardar)
        ms = [(o.get(q) or {}).get(U.GRAUS[g], {}).get('mana_custa') or 0 for q in ('numeros', 'luta_numeros')]
        if max(ms) and not f.get('mana_max'): f['mana_max'] = f['mana'] = 10      # (a classe que gasta Mana é de quem a tem: a mão de arma com a tradição por segunda mãe)
        if controla: f['controla'] = True
        unica_luta.prepara(S, f)
    return S, f


def _da(S, f, k, g):
    """a única k no degrau g, posta em quem está na luta (sem passar pela classe)"""
    o = U.HABS[k]; gat = (list(o.get('gatilho_id') or []) if U.da_luta(o) else []); gat += [x for x in o.get('gatilho_luta') or [] if x not in gat]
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
    if a and a[0] == 'mede': return mede(int(a[1]), a[2] if len(a) > 2 else 'luta', a[3] if len(a) > 3 else None)
    print(__doc__)


if __name__ == '__main__': main()
