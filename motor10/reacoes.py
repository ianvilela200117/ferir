#!/usr/bin/env python3
"""reacoes.py: MOTOR 10, A ETAPA DA VARIEDADE: O MÓDULO PRINCIPAL DA ÁREA 2 (os efeitos novos das peças, as combinações; e a porta única dos estados, das reações e das marcas).
O desenho: projeto/etapa_variedade/areas/02_efeitos.md. Os dicts: tabelas_efeitos_var.py. O segredo: tabelas_segredo.EFEITOS.

O COMBINADO entre as partes. `reacoes` importa `estados_var`, `efeitos_var`, `combina_var` e `marcas_var` e reexporta o que as outras áreas chamam. Cada um se pendura sozinho no quadro com `@G.em(ponto, ordem=N)`:
  estados_var  ordem 40 (o estado e a reação falam antes)   dono de: poe esta tira toca racha nevoa pode_saltar calada; a ordem `soltar`; S['rx_*'] e f['rx*']
  efeitos_var  ordem 50   dono de: f['fxv'], S['fxv'], e['doses_var']; as ordens `chamar` e `apagar`
  combina_var  ordem 55   dono de: f['comb*']; a ordem `juntar` e `chamar espelho`
  marcas_var   ordem 60   dono de: a lembrança, o nome, o decreto, a presença; o sorteio puxado; a entrada
  o CLI é um só: primeiro os verbos daqui, depois `marcas_var.cli(E, a)`. Os ganchos de mundo (virada, mesa, so_mestre, registra, efeitos_entrada) são daqui, e chamam os de lá.

O QUE FICA NO SAVE (mundo.oculto['peca/IID'], chaves desta parte): caiu (0 a 3) · comeu {hab, de, grau, dia, mao} · u_fome (dia) · terra {lugar, dia} · segredo {de, dia, t} · u_boca · fiado {quem, credor, valor, ate, penhor} · u_palavra ·
  doses {pid: [dia, valor]} · enxerto {de, dia} · u_enxerto · u_errada · um (PID)
E em mundo.oculto: barulho/ERMO (estado.agora de quando soou; caca.acaso dobra) · emprestada/OBRA {de, iid, ef} · mao_deve/PID {a, ate} · lanterna/PID {onde, ate} · nome/LID/PID (dia até quando) · poupado/PID {por, dia} · teima/LID/PID
Na pessoa: marca.sem_sombra (dia) · marca.comb_viu {K: 1} · marca.comb_olhou {K: vezes} · marca.raspas [matéria...] · marca.obras_metal

Comandos (python3 reacoes.py ...): ver IID · enxerta DE PARA · mao OBRA PID EFEITO · terra IID · segredo IID PID ["o que ele disse"] · trinca IID · fiado IID PID VALOR [segredo] · paga IID · dose PID · raspas PID ·
  junta IID|pedra · acorda IID · pergunta PID; e os das marcas (python3 marcas_var.py explica)"""
import sys

import estado
import ganchos as G
import tabelas as T
import tabelas_mundo as M
import tabelas_efeitos_var as V
import estados_var as EV
import efeitos_var as FX
import combina_var as CB
import marcas_var as MV
from estados_var import poe, esta, tira, toca, racha, nevoa, pode_saltar, calada, pronta, ao_render, nao_anda, anda_curto, firme, sai_livre, molhado, REACOES, ESTADOS
from efeitos_var import doses_de, limpa_doses, sombra_de, apaga_sombra, tem_fogo
from combina_var import combina
from marcas_var import _aplica, _dia, _it, _inteira, _lid, _m, _nm, _noticia, _nota, _oc, _p, _r, _usa, _vivo, dorme, decreto, na_sala, presenca, quebra_jura, velado, nao_ergue

O = 50


def n_combinacoes(): return len(V.COMB)
def entrou(S, f): FX.entrou(S, f); CB.entrou(S)      # quem chega no meio da luta
def vive(S, e): return MV.vive(S, e) or CB.vive(S, e)


def ordens_da_etapa(S, f, dito=''):
    """(o luta.ordem chama, ao recusar a palavra que ninguém conhece) as ordens daqui que f pode escrever, só as que ele tem de que mandar; se o que se escreveu é o nome de um efeito dele, essa vem primeiro"""
    meus = [k for k in dict.fromkeys(FX._novos_de(f)) if S.get('fxv') is not None and V.NOVOS[k]['cena'] != 'fora' and 'vale sozinho' not in (FX.porque(S, f, k) or '')]; mv = f.get('mv') or {}; quer = FX.qual(dito.partition(' em ')[0], meus) if dito else None
    em = dito.partition(' em ')[2]; out = [f"soltar NOME{' com fogo' if tem_fogo(S, f) else ''}"] + [f"{EV.TX.PREPARA[k]['ordem']} em NOME" for k in f.get('rx_leva') or ()] + (['chamar ' + '|'.join(FX.nome(k) for k in meus)] if meus else [])
    if mv.get('dec'): out.append('chamar decreto')
    if 'a_queda' in (mv.get('lembra') or {}): out.append('chamar chão')
    if (f.get('comb') or {}).get('esp'): out.append('chamar espelho em NOME')
    ap = [a[0] for a in FX._apagaveis(S, f) if a[0] == 'tocha' or FX.resposta_sabida(S, FX.DE_APAGAR[a[0]])] if S.get('fxv') is not None else []; ap and out.append('apagar ' + '|'.join(dict.fromkeys(ap)))
    ks = [k for k in f.get('comb_pode') or () if CB._sabe(f, k)] if not f.get('comb') else []; ks and out.append('juntar ' + '|'.join(V.COMB[k]['nome'] for k in ks))
    return '; ' + ', '.join(out) + (f". Será `{f['nome']}: chamar {FX.nome(quer)}{' em ' + em if em else ''}`?" if quer else '')


def fim(S):
    """(luta._fecha_luta) devolve o que o estado guardou e desfaz o que não sai da luta"""
    EV.fim(S); FX.fim(S); CB.fim(S)


# ==================== AS TABELAS DO MOTOR ====================
def registra(E):
    """os efeitos novos entram no fim do catálogo no mundo com o marco, e saem dele no mundo sem"""
    import itens, tabelas_efeitos as TE, tabelas_oficio as TO
    if G.vale(E):
        for k, n in V.NOVOS.items():
            TE.EFEITOS.setdefault(k, dict(tipo='regra', forca=n['forca'], pecas=tuple(n['pecas']), nome=n['nome'], faz=n['faz'], medida='', usos=n['usos'] if n['usos'] == 'dia' else None, ruim=n['defeito'], var=True, **({'material': n['material']} if n.get('material') else {})))
            itens.EFEITOS[k] = (n['faz'], tuple(n['pecas'])); itens.NOME_EFEITO[k] = n['nome']
        for k, v in V.COLETA_NOVOS.items(): TO.COLETA_EFEITOS.setdefault(k, v)
        for k, v in list(V.FERRAMENTA_NOVOS.items()) + list(V.COLETA_NOVOS.items()): TO.FERRAMENTA_EFEITOS.setdefault(k, v); itens.EFEITOS[k] = (v[3], ('ferramenta',)); itens.NOME_EFEITO[k] = V.FERRAMENTA_LADO[k]['nome']
        return
    for k in V.NOVOS: TE.EFEITOS.pop(k, None)
    for k in V.COLETA_NOVOS: TO.COLETA_EFEITOS.pop(k, None)
    for k in list(V.FERRAMENTA_NOVOS) + list(V.COLETA_NOVOS): TO.FERRAMENTA_EFEITOS.pop(k, None)
    for k in list(V.NOVOS) + list(V.FERRAMENTA_NOVOS) + list(V.COLETA_NOVOS): itens.EFEITOS.pop(k, None); itens.NOME_EFEITO.pop(k, None)


# ==================== QUEM TEM O QUÊ, NO MUNDO ====================
def _tem_ef(it, k): return any(isinstance(x, dict) and x.get('chave') == k for x in (it or {}).get('efeitos') or [])


def _peca(E, pid, k):
    """a peça em uso, inteira e acordada, com o efeito k"""
    return next((it for it in _usa(E, pid) if _tem_ef(it, k) and _inteira(it) and not dorme(E, it['id'])), None)


def _nome_ef(k): return V.NOVOS[k]['nome'] if k in V.NOVOS else V.FERRAMENTA_LADO[k]['nome']
def _jogador(E, pid): return bool((E['gente'].get(pid) or {}).get('jogador'))
def _loja_ok(E): return estado.eu(E) or sys.exit('não há personagem vivo')
def _pagina_ef(k): x = V.NOVOS.get(k) or V.FERRAMENTA_LADO[k]; return f"{x['nome']}: {V.PAGINA[k]}."


def _aprende(E, pid, chave, texto):
    import caderno; return caderno.aprende(E, pid, chave, texto)


def _livro(E, pid): return {k: v for k, v in ((E['gente'][pid].get('marca') or {}).get('caderno') or {}).items() if v}      # a página arrancada fica None


def _sabe(E, pid, chave):
    import caderno; return caderno.sabe(E['gente'][pid], chave)


def _viu_sinal(E, pid, *ks): return ['pessoa', pid, 'marca.comb_viu', 'poe', {**((E['gente'][pid].get('marca') or {}).get('comb_viu') or {}), **{k: 1 for k in ks}}]


def _comb_pagina(E, pid, k):
    tem = sum(1 for x in V.COMB if _sabe(E, pid, 'comb/' + x)) + 1; rx = sum(1 for x in REACOES if _sabe(E, pid, 'comb/' + x))
    return _aprende(E, pid, 'comb/' + k, f"{V.COMB[k]['nome']}: {V.VISTO_COMB[k]}. ({tem + rx} de {len(V.COMB) + len(REACOES)})")


def _conversa(E, pid, k):
    """fora da luta: o que a conversa das peças faz agora: 'sinal' (a primeira vez), 'sozinha' (a segunda: acende e ensina), 'pergunta' (ele já tem a página: só se quiser)"""
    if _sabe(E, pid, 'comb/' + k): return 'pergunta'
    return 'sozinha' if ((E['gente'][pid].get('marca') or {}).get('comb_viu') or {}).get(k) or not _jogador(E, pid) else 'sinal'


# ==================== PARA A LUTA ====================
@G.em('ficha.gente', O)
def _ficha(E, p, F):
    pid = F.get('id'); x = {}; mc = p.get('marca') or {}; eq = F.get('equip') or {}; hoje = _dia(E)
    lv = _livro(E, pid) if pid in E['gente'] else {}
    if (r := [k for k in lv if k.startswith('comb/')]): F['rx_sabe'] = r
    if (r := [k.rpartition('/')[2] for k in lv if k.rpartition('/')[2] in T.FEITICOS]): F['fxv_paginas'] = r
    if (r := [k[len('hab/efeito-'):-len('@resposta')] for k in lv if k.startswith('hab/efeito-') and k.endswith('@resposta')]): F['fxv_resp'] = r      # o que cala cada efeito, já no caderno: a mesa pode dizer
    if mc.get('comb_viu'): F['comb_viu'] = list(mc['comb_viu'])
    if mc.get('sem_sombra') == hoje: F['sem_sombra'] = True
    for it in [eq.get(k) for k in ('arma', 'arma2', 'escudo', 'foco', 'amuleto')] + list(eq.get('armaduras') or []):
        if not it or not it.get('id'): continue
        r = _r(E, it['id']); ks = {e.get('chave') for e in it.get('efeitos') or () if isinstance(e, dict)}; sai = set()
        if r.get('um') and r['um'] != pid and it.get('efeitos'): it['efeitos'] = list(it['efeitos'])[:-1]      # a peça feita para outro: o último efeito dorme
        if 'sombra_de_pe' in ks and any(e.get('chave') == 'sombra_de_pe' and (e.get('gasto') or {}).get('dia') == hoje for e in it['efeitos']): sai.add('sombra_de_pe')
        if 'cai_por_voce' in ks and r.get('caiu'): x['caiu'] = r['caiu']; sai |= {'cai_por_voce'} if r['caiu'] >= V.NOVOS['cai_por_voce']['n']['vida'] else set()
        if 'come_o_nome' in ks and (c := r.get('comeu')) and c.get('mao') == pid and c['hab'] not in (F.get('habilidades') or {}): F.setdefault('habilidades', {}); F['habilidades'] = dict(F['habilidades'], **{c['hab']: dict(grau=c.get('grau', 1))}); x['comeu'] = dict(hab=c['hab'], de=c['de'])
        if sai: it['efeitos'] = [e for e in it['efeitos'] if e.get('chave') not in sai]
    if x: F['fxv'] = x


@G.em('luta.cenario', O)
def _cenario(E, S, C):
    FX.marca(S); CB._marca(S)                                # a parada de abertura já é parada: o que as peças trazem tem de se ver e de se poder mandar nela, e não só depois de a primeira rodada abrir
    q = next((q for f in S['L'] if f.get('id') and f['lado'] == S.get('surpresa') and (q := _lanterna(E, f['id'], E['gente'][f['id']].get('lugar')))), None) if S.get('surpresa') else None
    if q: S['surpresa'] = None; S['log'].append('  a luz que segue a caça mostra quem vem: não há surpresa')


@G.em('luta.cenario', O + 1)
def _arma_gente(E, S, C):
    """o que cada um do mundo leva para armar: pela lida dele (o papel), ou pelo nome de quem não tem ficha no mundo (o salteador da estrada)"""
    EV.leva_preparo(S, lambda f: str((E['gente'].get(f.get('id')) or {}).get('papel') or next((k for k in EV.TX.DA_ESTRADA if k in f['nome'].lower()), '')), f"{E['relogio']['dia']}.{E['relogio'].get('bloco')}")


RESPOSTA_VISTA = V.RESPOSTA_VISTA


def _item_de(S, f, k):
    """o id da peça de f que traz o efeito k (como estava ao entrar)"""
    return next((it['id'] for d, i, ef in CB._pecas(f) if k in ef and (it := S['itens'].get(i) or {}).get('id')), None)


@G.em('luta.volta', O)
def _volta(E, S, f, pid, ja):
    X = S.get('fxv')
    if X is None: return []
    ef = []; x = f.get('fxv') or {}; hoje = _dia(E); L = X.setdefault('diz', []); p = E['gente'][pid]; meu = f.get('controla') or p.get('jogador')
    if (iid := _item_de(S, f, 'cai_por_voce')) and x.get('caiu', 0) > (_r(E, iid).get('caiu') or 0):
        ef.append(_p(E, iid, 'caiu', x['caiu'])); L.append(f"{_it(E, iid)['nome']} já morreu {x['caiu']} de {V.NOVOS['cai_por_voce']['n']['vida']} vezes no lugar de alguém." + (' Só matéria nova a acorda.' if x['caiu'] >= V.NOVOS['cai_por_voce']['n']['vida'] else ''))
    if x.get('sem_sombra'): ef.append(['pessoa', pid, 'marca.sem_sombra', 'poe', hoje])
    if (c := x.get('comeu_novo')) and f['estado'] != 'morto' and (iid := _item_de(S, f, 'come_o_nome')):
        ef += [_p(E, iid, 'comeu', dict(hab=c['hab'], de=c['de'], grau=c['grau'], dia=hoje, mao=pid)), _p(E, iid, 'u_fome', hoje), ['item', iid, 'historia', 'junta', f"Dia {hoje}: comeu o que {c['de']} sabia"]]
        import habilidade; L.append(f"{_it(E, iid)['nome']} comeu o que {c['de']} sabia: {habilidade.nome(c['hab'])}, {V.NOVOS['come_o_nome']['n']['usos']} vezes por luta, até comer outro nome.")
    if f['estado'] in ('fugiu', 'saiu') and (iid := _item_de(S, f, 'punhado_de_casa')) and _r(E, iid).get('terra'): ef.append(_p(E, iid, 'terra', None)); L.append(f"Na fuga, a terra de {_it(E, iid)['nome']} se derramou.")
    if f['estado'] not in ('morto', 'rendido') and (iid := _item_de(S, f, 'dose_que_espera')) and not FX.usos(f, 'dose_que_espera'):
        d = {o['id']: [hoje, int(sum(o['doses_var'][f['nome']]))] for o in S['L'] if o.get('id') and o['estado'] != 'morto' and (o.get('doses_var') or {}).get(f['nome'])}
        if d: ef.append(_p(E, iid, 'doses', {**(_r(E, iid).get('doses') or {}), **d})); L.append(f"Doses dormem em {', '.join(_nm(E, q) for q in d)} por {V.NOVOS['dose_que_espera']['n']['noites']} noites." if meu else '(segredo do Mestre) alguém saiu da luta com veneno dormindo no corpo.')
    if (c := f.get('comb')):
        if c['k'] == 'carne_de_bigorna' and f['estado'] != 'morto': ef.append(['pessoa', pid, 'fome', 'soma', 1])
        if c['k'] == 'lanterna_de_caca' and any((o := next((o for o in S['L'] if o['nome'] == n), None)) and o['estado'] in ('fugiu', 'saiu') and 'água' not in S['tempo'] for n in c.get('presas') or ()): ef.append(_m(f'lanterna/{pid}', dict(onde=p.get('lugar'), ate=hoje + V.LANTERNA_DIAS))); L.append(f"A luz segue a caça que fugiu: por {V.LANTERNA_DIAS} dias o rastro dela é fácil, e quem a segue também se vê de longe.")
        if c['k'] == 'nome_que_corre' and c.get('contou'): ef.append(_m(f"nome/{p.get('lugar')}/{pid}", hoje + V.NOME_DIAS)); X['correu'] = [f['nome'], p.get('lugar'), pid]
    if f.get('comb_poupado') and f['estado'] != 'morto' and (q := next((o.get('id') for o in S['L'] if o['nome'] == f['comb_poupado']), None)): ef.append(_m(f'poupado/{pid}', dict(por=q, dia=hoje)))
    return ef + (_paginas(E, S, f, pid) if meu and f['estado'] != 'morto' else [])


def _paginas(E, S, f, pid):
    """o que a luta escreve no caderno de quem o jogador comanda: um efeito que viu, uma resposta que viu, e a conversa das peças"""
    X = S['fxv']; ef = []; mc = E['gente'][pid].get('marca') or {}; v = [k for k in X.get('vistos') or () if k in V.NOVOS]
    k = next((k for k in v if not _sabe(E, pid, 'hab/efeito-' + k)), None)
    if k: ef += _aprende(E, pid, 'hab/efeito-' + k, _pagina_ef(k))
    k = next((k for c, k in RESPOSTA_VISTA.items() if (S.get('conta') or {}).get(c) and k in v and not _sabe(E, pid, f'hab/efeito-{k}@resposta')), None)
    if k: ef += _aprende(E, pid, f'hab/efeito-{k}@resposta', f"{V.NOVOS[k]['nome']}, o que o cala: {V.NOVOS[k]['resposta']}.")
    if f.get('comb_sinal'): ef.append(_viu_sinal(E, pid, *f['comb_sinal']))
    foi = next((k for k in f.get('comb_foi') or () if not _sabe(E, pid, 'comb/' + k)), None)
    if foi: return ef + _comb_pagina(E, pid, foi)
    novas = [k for k in X.get('comb_vistas') or () if not _sabe(E, pid, 'comb/' + k)]
    if not novas: return ef
    olhou = dict(mc.get('comb_olhou') or {})                 # viu o outro fazer: na segunda vez, aprende
    for k in novas: olhou[k] = olhou.get(k, 0) + 1
    ef.append(['pessoa', pid, 'marca.comb_olhou', 'poe', olhou]); k = next((k for k in novas if olhou[k] >= 2), None); return ef + (_comb_pagina(E, pid, k) if k else [])


@G.em('luta.depois', O)
def _depois(E, S):
    X = S.get('fxv')
    if X is None: return []
    L = [x for x in X.pop('diz', None) or [] if not x.startswith('(segredo')]
    if (q := X.pop('correu', None)) and q[1] in E['lugares']:
        ef = _noticia(E, q[1], f"fugiram de {q[0]} antes do fim, e contam como foi", 2)
        if ef: _aplica(E, 'variedade', ef, q[1], [q[2]], f"o nome de {q[0]} corre com quem fugiu"); L.append(f"O nome de {q[0]} corre com quem fugiu: por {V.NOME_DIAS} dias, na praça dali, o jeito duro pesa mais e o manso pesa menos.")
    if X.pop('barulho', 0):
        lid = S.get('masmorra') if isinstance(S.get('masmorra'), str) else None
        if lid in E['lugares']:
            import masmorra; ef = masmorra._alarme_ef(E, lid, 1)
            if ef: _aplica(E, 'variedade', ef, lid, [], 'o compasso no escudo correu pelos corredores'); L.append('O compasso no escudo correu pelos corredores: alguém lá dentro ouviu.')
        else:
            onde = next((E['gente'][f['id']].get('lugar') for f in S['L'] if f.get('id') in E['gente'] and E['gente'][f['id']].get('lugar') in E['lugares']), None)
            s = next((s for f in S['L'] if f.get('id') in E['gente'] and isinstance(s := (E['gente'][f['id']].get('marca') or {}).get('caca'), dict) and s.get('ermo')), None)
            onde = s['ermo'] if s else onde
            if onde and not E['lugares'][onde].get('pop'): _aplica(E, 'variedade', [_m(f'barulho/{onde}', estado.agora(E))], onde, [], 'o compasso no escudo se ouviu longe'); L.append('O compasso se ouviu longe: no próximo bloco ali, bicho aparece o dobro.')
    return L


# ==================== O QUE A PEÇA FAZ NO MUNDO ====================
def _terra_vale(E, pid):
    it = _peca(E, pid, 'punhado_de_casa'); t = it and _r(E, it['id']).get('terra'); return (it, t) if t and _dia(E) - t['dia'] < V.NOVOS['punhado_de_casa']['n']['dias'] else None


@G.em('bloco', O)
def _bloco(E, pid, esforco, dorme_):
    if dorme_ != 'chao' or not _terra_vale(E, pid): return []
    return [['pessoa', pid, 'sono', 'soma', M.SONO_CAMA - M.SONO_CHAO]] + ([['pessoa', pid, 'cansaco', 'soma', M.CANSACO_CAMA - M.SONO_CHAO]] if M.CANSACO_CAMA < M.SONO_CHAO else [])


def _lanterna(E, pid, onde): q = _oc(E).get(f'lanterna/{pid}'); return q if isinstance(q, dict) and q['ate'] >= _dia(E) and q['onde'] == onde else None


@G.em('passiva', O)
def _passiva(E, p, gancho, ctx):
    if gancho != 'rastro' or not E: return 0
    pid = p.get('id') or next((k for k, x in E['gente'].items() if x is p), None); s = (p.get('marca') or {}).get('caca')
    return V.LANTERNA_RASTRO if pid and _lanterna(E, pid, s.get('ermo') if isinstance(s, dict) else p.get('lugar')) else 0


@G.em('fala.conta', O)
def _fala_conta(E, pid, ouvinte, degrau, jeito):
    ate = _oc(E).get(f"nome/{E['gente'][pid].get('lugar')}/{pid}")
    return [(V.NOME_JEITO[jeito], 'o nome dele correu na frente')] if ate is not None and ate >= _dia(E) and jeito in V.NOME_JEITO else []


@G.em('fala.depois', O)
def _fala_depois(E, pid, ouvinte, ok, jeito):
    """o confessor do mundo: o que o jogador diz a quem traz a Boca Costurada fica guardado por outro"""
    if not ouvinte or not _jogador(E, pid) or not (it := _peca(E, ouvinte, 'boca_costurada')) or not MV._pode(E, it['id'], 'boca', V.NOVOS['boca_costurada']['n']['dias']): return []
    _aplica(E, 'variedade', [_p(E, it['id'], 'u_boca', _dia(E)), _p(E, it['id'], 'segredo', dict(de=pid, dia=_dia(E), t='o que ele pediu, e como pediu'))], _lid(E, pid), [], '(segredo do Mestre) alguém ouviu e guardou')
    return ['Ele ouve como quem costura: o que foi dito ali fica com ele.' + ('' if _sabe(E, pid, 'hab/efeito-boca_costurada') else ' ?')]


def _materiais():
    """a tabela de matéria de nome (área 1), ou nada enquanto ela não existe"""
    try: import tabelas_materiais as TM
    except ModuleNotFoundError as e:
        if e.name != 'tabelas_materiais': raise
        return {}
    return TM.MATERIAL


def _da_regiao(E, lid):
    """as matérias de nome desta região, Incomuns e Raras, que a Mão Errada pode trazer"""
    X = _materiais(); l = E['lugares'].get(lid) or {}; v = [k for k in l.get('veios') or {} if k in X and 1 <= X[k]['cat'] <= 2]
    return sorted(v) or sorted(k for k, m in X.items() if 1 <= m['cat'] <= 2 and not m.get('de') and set(m.get('onde') or ()) & {lid, l.get('terreno'), l.get('bioma'), l.get('tipo')})


@G.em('coleta.rendeu', O)
def _rendeu(E, p, lid, bem, n, para):
    import coleta_fx
    it = coleta_fx.usa(E, p, bem)
    if n <= 0 or not _tem_ef(it, 'mao_errada') or _tem_ef(it, 'golpe_certo') or (E['lugares'][lid].get('veios') or {}).get(bem.partition(':')[0]) or not MV._pode(E, it['id'], 'errada', V.FORA_DIAS): return []
    ks = _da_regiao(E, lid)
    if not ks: return []
    s = estado.sorte(E, f'reacoes|errada|{lid}|{para}')
    if s.random() >= V.MAO_CHANCE: return []
    k = s.choice(ks); m = _materiais()[k]; ch = f"{k}:{m['cat']}"; cc = (E['gente'].get(para, {}).get('marca') or {}).get('caca'); dono = isinstance(cc, dict) and cc.get('ermo') == lid
    return [['pessoa', para, 'carga.' + ch, 'soma', 1], _p(E, it['id'], 'u_errada', _dia(E)), _p(E, it['id'], 'errada', [k, estado.agora(E)])] + ([['pessoa', para, 'carga.' + bem, 'soma', -n]] if dono else [])


@G.em('coleta.depois', O)
def _coleta_depois(E, pid, lid):
    L = []; p = E['gente'][pid]; mc = p.get('marca') or {}; s = mc.get('caca') if isinstance(mc.get('caca'), dict) else {}; bem = s.get('alvo') if s.get('quer') == 'coleta' else None
    if not bem: return L
    import coleta_fx, caderno
    it = coleta_fx.usa(E, p, bem)
    if it and (q := _r(E, it['id']).get('errada')) and estado.agora(E) - q[1] <= 1:
        m = _materiais().get(q[0]) or {}; L.append(f"A mão voltou com outra coisa: {m.get('nome') if caderno.sabe(p, 'mat/' + q[0]) else (m.get('sinal') or 'uma coisa que ele não conhece') + ': ?'}")
        ef = [_p(E, it['id'], 'errada', None)] + (_aprende(E, pid, 'hab/efeito-mao_errada', _pagina_ef('mao_errada')) if _jogador(E, pid) else []); _aplica(E, 'variedade', ef, lid, [pid], 'a mão foi buscar uma coisa e trouxe outra')
    c = mc.get('coleta_fx') or {}
    if it and _tem_ef(it, 'insistencia') and _tem_ef(it, 'olho_do_veio') and c.get('dia') == _dia(E) and int(c.get('insiste') or 0) >= V.TEIMA_FALHAS and _oc(E).get(f'teima/{lid}/{pid}') is None:
        q = _conversa(E, pid, 'teima_da_pedra')
        if q == 'sinal': _aplica(E, 'variedade', [_viu_sinal(E, pid, 'teima_da_pedra')], lid, [pid], 'um sinal na ferramenta'); L.append(V.COMB['teima_da_pedra']['sinal'][0].upper() + V.COMB['teima_da_pedra']['sinal'][1:] + ': ?')
        elif q == 'pergunta': L.append(f"PERGUNTA: bater até a pedra falar? `reacoes.py junta pedra` ({V.COMB['teima_da_pedra']['troco']})")
        else: L += _teima(E, pid, lid, it)
    return L


def _teima(E, pid, lid, it):
    X = _materiais(); v = sorted(k for k in E['lugares'][lid].get('veios') or {} if k in X); s = estado.sorte_fixa(E, f'reacoes|teima|{lid}'); k = s.choice(v) if v else None
    t = f"A pedra diz o que esconde: {X[k]['nome']}." if k else 'A pedra soa oca: aqui não há matéria de nome nenhuma.'
    ef = [_m(f'teima/{lid}/{pid}', _dia(E)), _m(f'barulho/{lid}', estado.agora(E)), ['item', it['id'], 'dur', 'soma', -min(5, it['dur'][0])]] + _comb_pagina(E, pid, 'teima_da_pedra')
    if k: ef += _aprende(E, pid, f'lugar/{lid}@{k}', f"{E['lugares'][lid]['nome']}: há {X[k]['nome']} aqui")
    _aplica(E, 'variedade', ef, lid, [pid], f"{_nm(E, pid)} bate até a pedra falar"); return [t, 'A ferramenta perde 5 de durabilidade, e o barulho chama bicho no próximo bloco.']


# ==================== NA BANCADA ====================
@G.em('oficio.emprestado', O)
def _emprestado(E, pid, oficio):
    for o in (E['itens'].get('obras') or {}).values():
        q = _oc(E).get(f"emprestada/{o['id']}") if o.get('quem') == pid and (o.get('oficio') or 'forja') == oficio else None
        if isinstance(q, dict) and (it := _it(E, q['iid'])) and _inteira(it) and it.get('dono') == q['de'] and _tem_ef(it, q['ef']): return q['iid'], dict(it, efeitos=[e for e in it['efeitos'] if e.get('chave') == q['ef']])
    q = _oc(E).get(f'mao_deve/{pid}')                        # quem emprestou a mão: numa obra dele, até o prazo, vale o efeito mais forte da ferramenta de quem lhe deve
    if not isinstance(q, dict) or q['ate'] < _dia(E) or q['a'] not in E['gente'] or not any(o.get('quem') == pid and (o.get('oficio') or 'forja') == oficio for o in (E['itens'].get('obras') or {}).values()): return None
    import tabelas_oficio as TO
    c = _da_mao(E, q['a'], oficio)
    if not c: return None
    i, k = max(c, key=lambda x: (V.ORDEM_FORCA.index(TO.FERRAMENTA_EFEITOS[x[1]][0]), x[1], x[0])); it = _it(E, i); return i, dict(it, efeitos=[e for e in it['efeitos'] if e.get('chave') == k])


def _metal(o): return next((b for b in o.get('materia') or {} if b.partition(':')[0] == 'metal' or (_materiais().get(b.partition(':')[0]) or {}).get('base') == 'metal'), None)


@G.em('obra.fechou', O)
def _fechou(E, pid, iid, o):
    L = []; q = _oc(E).get(f"emprestada/{o.get('id')}"); lid = E['gente'][pid]['lugar']
    if isinstance(q, dict):
        ef = [_m(f"emprestada/{o['id']}", None)]; b = next(iter(o.get('materia') or {}), None)
        if iid and o.get('tipo') == 'forjar': ef.append(['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: leva dois sinetes, o de {_nm(E, pid)} e o de {_nm(E, q['de'])}"]); L.append(f"A peça sai com dois sinetes: o de {_nm(E, q['de'])} também.")
        if b and _materiais().get(b.partition(':')[0]): ef += _aprende(E, q['de'], 'mat/' + b.partition(':')[0], 'o que ele viu entrar no fogo do outro')
        if _jogador(E, pid): ef += _aprende(E, pid, 'hab/efeito-mao_emprestada', _pagina_ef('mao_emprestada'))
        _aplica(E, 'variedade', ef, lid, [pid, q['de']], 'a mão emprestada volta para casa'); L.append(f"{_nm(E, q['de'])} viu tudo o que entrou no fogo.")
    if iid and o.get('reforca') and o.get('fim') != 'perdeu' and (d := [x for x in dict.fromkeys((iid, o['reforca'])) if _r(E, x).get('caiu')]):      # a matéria nova acorda o escudo que já morreu
        _aplica(E, 'variedade', [_p(E, x, 'caiu', None) for x in d], lid, [pid], 'a matéria nova acorda a peça'); L.append('Com a matéria nova, o que tinha morrido na peça acorda.')
    if _oc(E).get(f'mao_deve/{pid}') and o.get('oficio') in (None, 'forja', 'couro'): _aplica(E, 'variedade', [_m(f'mao_deve/{pid}', None)], lid, [pid], '(segredo do Mestre) a mão que lhe deviam foi paga')
    b = _metal(o); import oficio
    fx = oficio.efeitos_em_uso(E, pid, o.get('oficio') or 'forja') if o.get('oficio') in (None, 'forja', 'couro') else {}
    if o.get('tipo') == 'forjar' and b and fx.get('poupa_ferro') and fx.get('recobro'): L += _limalha(E, pid, lid, b)
    if o.get('tipo') == 'ajustar' and iid and o.get('fim') == 'acertou' and fx.get('sinete') and fx.get('mao_de_medida') and _it(E, iid).get('sinete') == pid and not _r(E, iid).get('um') and o.get('para') in E['gente']:
        c = _conversa(E, pid, 'feita_para_um')
        if c == 'sinal': _aplica(E, 'variedade', [_viu_sinal(E, pid, 'feita_para_um')], lid, [pid], 'um sinal na peça'); L.append(V.COMB['feita_para_um']['sinal'][0].upper() + V.COMB['feita_para_um']['sinal'][1:] + ': ?')
        elif c == 'pergunta': L.append(f"PERGUNTA: a peça pode conhecer {_nm(E, o['para'])} e mais ninguém: `reacoes.py junta {iid}` (na mão de outro o último efeito dorme, e vale metade na loja)")
        else: L += _so_dele(E, pid, iid, o['para'])
    return L


def _so_dele(E, pid, iid, dono):
    it = _it(E, iid); _aplica(E, 'variedade', [_p(E, iid, 'um', dono), ['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: feita para {_nm(E, dono)}, e para mais ninguém"]] + (_comb_pagina(E, pid, 'feita_para_um') if _jogador(E, pid) else []), _lid(E, pid), [pid], f"{it['nome']} conhece {_nm(E, dono)}")
    return [f"{it['nome']} conhece {_nm(E, dono)}: na mão de outro, o último efeito dela dorme; numa loja, vale metade; e quem a examina lê de quem é e quem a fez."]


def _limalha(E, pid, lid, b):
    mc = E['gente'][pid].get('marca') or {}; n = int(mc.get('obras_metal') or 0) + 1; ef = [['pessoa', pid, 'marca.obras_metal', 'poe', n]]; L = []; cat = M.le_materia(b)[1] or 0
    if n >= V.OBRAS_CONVERSA:
        c = _conversa(E, pid, 'nada_se_perde')
        if c == 'sinal': ef.append(_viu_sinal(E, pid, 'nada_se_perde')); L.append(V.COMB['nada_se_perde']['sinal'][0].upper() + V.COMB['nada_se_perde']['sinal'][1:] + ': ?')
        elif cat <= V.RASPA_ATE:
            r = list(mc.get('raspas') or []) + [b]; ef += [['pessoa', pid, 'marca.raspas', 'poe', r]] + (_comb_pagina(E, pid, 'nada_se_perde') if c == 'sozinha' and _jogador(E, pid) else [])
            k = sum(1 for x in r if (M.le_materia(x)[1] or 0) == cat); L.append(f"A limalha fica na caixa: {k} raspas {T.CATS[cat]}" + (f" (`reacoes.py raspas {pid}`: 1 bloco, e viram 1 de matéria)" if k >= V.RASPAS else f' de {V.RASPAS}') + '. A caixa guarda o nome do que ele forjou.')
    _aplica(E, 'variedade', ef, lid, [pid], 'a limalha na mesa'); return L


@G.em('peca.preco', O)
def _preco(preco, E, lid, it): return preco * 0.5 if it.get('id') and _r(E, it['id']).get('um') else preco


@G.em('peca.mostra', O)
def _mostra(E, it, pid):
    iid = it.get('id'); r = _r(E, iid) if iid else {}; L = []; meu = it.get('dono') == pid; ks = [e['chave'] for e in it.get('efeitos') or [] if isinstance(e, dict) and (e.get('chave') in V.NOVOS or e.get('chave') in V.FERRAMENTA_LADO)]
    for k in ks:
        x = V.NOVOS.get(k) or V.FERRAMENTA_LADO[k]
        if meu or _sabe(E, pid, 'hab/efeito-' + k):
            L.append(f"{x['nome']}: {x['faz'] if k in V.NOVOS else (V.FERRAMENTA_NOVOS.get(k) or V.COLETA_NOVOS.get(k))[3]}. Cobra: {x['defeito']}. O que a cala: {x['resposta'] if _sabe(E, pid, f'hab/efeito-{k}@resposta') else '? (alguma coisa a cala)'}")
        elif k in V.SINAL: L.append(V.SINAL[k].replace(' dele', '').replace('dele ', '') + ': ?')
    if r.get('um'): L.append(f"Feita para {_nm(E, r['um'])}" + ('' if r['um'] == it.get('dono') else f": na mão de {_nm(E, it['dono']) if it.get('dono') else 'outro'}, o último efeito dorme") + (f" (`reacoes.py acorda {iid}`, 1 bloco)" if meu and r['um'] != pid and not _vivo(E, r['um']) else ''))
    if not meu: return L
    if r.get('caiu'): L.append(f"Já morreu {r['caiu']} de {V.NOVOS['cai_por_voce']['n']['vida']} vezes no lugar de alguém" + (': o efeito dorme até a peça levar matéria nova' if r['caiu'] >= 3 else ''))
    if r.get('comeu'): import habilidade; L.append(f"Comeu o que {r['comeu']['de']} sabia: {habilidade.nome(r['comeu']['hab'])}" + ('' if r['comeu'].get('mao') == pid else ' (não obedece a esta mão)'))
    if _tem_ef(it, 'come_o_nome') and r.get('u_fome') is not None: L.append(f"Tem fome: no Dia {r['u_fome'] + V.NOVOS['come_o_nome']['n']['dias']}, sem nome novo, come uma página do caderno")
    if _tem_ef(it, 'punhado_de_casa'): t = r.get('terra'); L.append(f"Terra de {E['lugares'][t['lugar']]['nome'] if t['lugar'] in E['lugares'] else 'longe'}, até o Dia {t['dia'] + V.NOVOS['punhado_de_casa']['n']['dias']}" if t else f'Vazio: `reacoes.py terra {iid}` no lugar escolhido')
    if r.get('segredo'): L.append(f"Guarda o que {_nm(E, r['segredo']['de'])} contou (Dia {r['segredo']['dia']})")
    if (q := r.get('fiado')): L.append(f"Em penhor: {q['valor']} de prata a {_nm(E, q['credor'])} até o Dia {q['ate']} (`reacoes.py paga {iid}`)" + (': no lugar da peça, um segredo' if q.get('penhor') else ''))
    if (d := {q: v for q, v in (r.get('doses') or {}).items() if _dia(E) - v[0] < V.NOVOS['dose_que_espera']['n']['noites']}): L.append('Dorme em ' + ', '.join(f'{_nm(E, q)} (`reacoes.py dose {q}`)' for q in d) + ': acordada fora da luta, é à vista de todos, e onde há lei é forca')
    if r.get('enxerto'): L.append(f"Leva o enxerto de {r['enxerto']['de']}")
    return L


@G.em('heranca', O)
def _heranca(E, morto, herdeiro): return []


# ==================== OS COMANDOS ====================
def _meu(E, iid, k=None):
    pid = _loja_ok(E); it = MV._na_mao(E, iid)
    if k and not _tem_ef(it, k): sys.exit(f"{it['nome']} não tem {_nome_ef(k)}")
    if k and it.get('tipo') != 'ferramenta' and _peca(E, pid, k) is not it: sys.exit(f"{it['nome']} não está em uso (ou está quebrada, ou dorme)")
    return pid, it


def _aqui(E, pid, q):
    x = E['gente'].get(q) or sys.exit(f'não há a pessoa "{q}"')
    if x['estado'] != 'vivo' or _lid(E, q) != _lid(E, pid) or q == pid: sys.exit(f"{x['nome']} não está aqui")
    return x


def _gasta(E, pid, blocos, texto, ef):
    import ato
    estado.sem_luta(E); f, pq = ato.passa(E, pid, blocos, 'variedade', esforco='leve', texto=texto, mais=lambda i: ef() if i == blocos - 1 else [], para=False)
    return f >= blocos


def c_ver(E, a):
    if len(a) != 1: sys.exit('uso: ver IID')
    pid = _loja_ok(E); it = _it(E, a[0]) or sys.exit(f'não há a peça "{a[0]}"'); L = G.junta('peca.mostra', E, it, pid); return '\n'.join([f"{it['nome']} ({a[0]}, {T.CATS[it['cat']]})"] + ['  ' + x for x in L or ['nada além do que se vê']])


def c_terra(E, a):
    if len(a) != 1: sys.exit('uso: terra IID')
    pid, it = _meu(E, a[0], 'punhado_de_casa'); lid = _lid(E, pid); _aplica(E, 'variedade', [_p(E, a[0], 'terra', dict(lugar=lid, dia=_dia(E)))], lid, [pid], f"{_nm(E, pid)} guarda terra daqui em {it['nome']}")
    return f"{it['nome']} leva terra de {E['lugares'][lid]['nome']}: por {V.NOVOS['punhado_de_casa']['n']['dias']} dias, dormir no chão descansa como cama. Fugir de uma luta a derrama."


def _segredo_de(E, q):
    try: import alma
    except ModuleNotFoundError as e:
        if e.name != 'alma': raise
        return None
    return (alma.de(E, q) or {}).get('segredo') or None


def c_segredo(E, a):
    if len(a) not in (2, 3): sys.exit('uso: segredo IID PID ["o que ele contou"] (o texto é do Mestre, se a pessoa não tem segredo escrito)')
    import gente
    pid, it = _meu(E, a[0], 'boca_costurada'); x = _aqui(E, pid, a[1]); n = V.NOVOS['boca_costurada']['n']['dias']; r = _r(E, a[0])
    if not MV._pode(E, a[0], 'boca', n): sys.exit(f"a boca já ouviu uma verdade: de novo em {MV._falta(E, a[0], 'boca', n)} dias")
    if (gente.opiniao(E, a[1], pid)[0] if not x.get('jogador') else 0) <= -3: return f"{x['nome']} olha para o amuleto e não abre a boca: não quer bem a {_nm(E, pid)}."
    s = _segredo_de(E, a[1]); t = a[2] if len(a) == 3 else (s or {}).get('t')
    if not t: return f"{x['nome']} não cala nada que valha contar."
    ef = [_p(E, a[0], 'u_boca', _dia(E)), _p(E, a[0], 'segredo', dict(de=a[1], dia=_dia(E), t=t))] + gente.lembra(E, a[1], pid, 'guardou o que eu contei', 2) + (_aprende(E, pid, 'hab/efeito-boca_costurada', _pagina_ef('boca_costurada')) if _jogador(E, pid) else [])
    _aplica(E, 'variedade', ef, _lid(E, pid), [pid, a[1]], f"{x['nome']} conta a {_nm(E, pid)} o que calava"); return f"{x['nome']} conta, com a mão no amuleto: {t}\nDali não pode sair. Se for repetido, a peça trinca e {x['nome']} sabe na hora." + (f" (o que {_nm(E, r['segredo']['de'])} contou antes deixa de ser guardado)" if r.get('segredo') else '')


def _trinca_ef(E, iid, pid, porque):
    import gente
    it = _it(E, iid); s = _r(E, iid)['segredo']; return [_p(E, iid, 'segredo', None), ['item', iid, 'dur', 'soma', -it['dur'][0]]] + gente.lembra(E, s['de'], pid, porque, -5)


def c_trinca(E, a):
    if len(a) != 1: sys.exit('uso: trinca IID (o Mestre: o segredo foi repetido)')
    it = _it(E, a[0]) or sys.exit(f'não há a peça "{a[0]}"'); s = _r(E, a[0]).get('segredo') or sys.exit(f"{it['nome']} não guarda segredo nenhum"); pid = it.get('dono')
    _aplica(E, 'variedade', _trinca_ef(E, a[0], pid, 'contou o que eu pedi que calasse'), _lid(E, pid) if pid in E['gente'] else None, [q for q in (pid, s['de']) if q], f"{it['nome']} trinca: alguém repetiu o que não era seu"); return f"{it['nome']} trinca de ponta a ponta. {_nm(E, s['de'])} sabe, agora, quem falou. Sem efeito até consertar."


def c_fiado(E, a):
    if len(a) not in (3, 4) or not a[2].isdigit() or len(a) == 4 and a[3] != 'segredo': sys.exit('uso: fiado IID PID VALOR [segredo]')
    pid, it = _meu(E, a[0], 'palavra_de_peso'); x = _aqui(E, pid, a[1]); v = int(a[2]); r = _r(E, a[0]); c = None
    if r.get('segredo') and _tem_ef(it, 'boca_costurada'):
        c = _conversa(E, pid, 'penhor_de_segredo')
        if c == 'pergunta': c = 'sozinha' if len(a) == 4 else 'nao'
    elif len(a) == 4: sys.exit('não há segredo guardado nesta peça para pôr em penhor')
    ef, t = _fiado_ef(E, pid, it, a[1], v, c == 'sozinha')
    if ef is None: sys.exit(t)
    if c == 'sinal': ef.append(_viu_sinal(E, pid, 'penhor_de_segredo')); t += '\n' + V.COMB['penhor_de_segredo']['sinal'][0].upper() + V.COMB['penhor_de_segredo']['sinal'][1:] + ': ?'
    if c == 'sozinha': ef += _comb_pagina(E, pid, 'penhor_de_segredo'); t += f"\nO que fica em penhor não é a peça: é o que {_nm(E, r['segredo']['de'])} contou."
    _aplica(E, 'variedade', ef + (_aprende(E, pid, 'hab/efeito-palavra_de_peso', _pagina_ef('palavra_de_peso')) if _jogador(E, pid) else []), _lid(E, pid), [pid, a[1]], f"{_nm(E, pid)} dá a palavra a {x['nome']}, com a mão no amuleto: {v} de prata"); return t


def _faltou(E, pid):
    """quantos dias ainda a praça se lembra de que ele não cumpriu a palavra dada; 0 se esqueceu"""
    d = _oc(E).get(f'faltou/{pid}'); return max(0, V.NOVOS['palavra_de_peso']['n']['dias'] - (_dia(E) - d)) if isinstance(d, int) else 0


@G.em('venda.recusa', O)
def _nao_vende(E, pid, iid, a_quem):
    """a peça sobre a qual a palavra foi dada não passa adiante: nem a loja, nem o leilão, nem a encomenda, nem de presente"""
    q = _r(E, iid).get('fiado')
    if q: return f"{_it(E, iid)['nome']} está em penhor: a palavra dada a {_nm(E, q['credor'])} vale até o Dia {q['ate']}. Paga primeiro ({q['valor']} de prata: `reacoes.py paga {iid}`)"


def _fiado_ef(E, pid, it, credor, v, penhor=False):
    """(os efeitos, o texto) do fiado; (None, porque não). A prata sai da bolsa do credor: nenhuma nasce"""
    import mercado
    iid = it['id']; x = E['gente'][credor]; n = V.NOVOS['palavra_de_peso']['n']; r = _r(E, iid); teto = int(mercado.valor(it) * n['teto'])
    if __import__('ramos_oficio').neve_fechada(E, iid): return None, 'obra de neve não se vende nem fica em penhor: só se dá'      # (variedade)
    if r.get('fiado'): return None, f"a palavra já está dada a {_nm(E, r['fiado']['credor'])}"
    if not MV._pode(E, iid, 'palavra', n['dias']): return None, f"a palavra pesa uma vez a cada {n['dias']} dias: de novo em {MV._falta(E, iid, 'palavra', n['dias'])}"
    if not 0 < v <= teto: return None, f'a palavra vale até o preço da peça: {teto} de prata'
    if (fal := _faltou(E, pid)): return None, f"{x['nome']} já ouviu falar de quem não cumpriu: não aceita (a praça esquece em {fal} dia{'s' if fal > 1 else ''})"
    if (x.get('moedas') or 0) < v: return None, f"{x['nome']} não tem {v} de prata para adiantar"
    s = r.get('segredo')
    if penhor and (_segredo_de(E, s['de']) or {}).get('sabe') and credor in _segredo_de(E, s['de'])['sabe']: return None, f"{x['nome']} já sabe esse segredo: não o aceita"
    ate = _dia(E) + n['dias']; return [['pessoa', credor, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v], _p(E, iid, 'u_palavra', _dia(E)), _p(E, iid, 'fiado', dict(quem=pid, credor=credor, valor=v, ate=ate, **({'penhor': s} if penhor else {})))], f"{x['nome']} adianta {v} de prata. Até o Dia {ate} ele paga (`reacoes.py paga {iid}`)" + ('.' if penhor else f", ou {it['nome']} muda de dono, esteja onde estiver, e o nome dele fica sujo.")


def c_paga(E, a):
    if len(a) != 1: sys.exit('uso: paga IID')
    pid = _loja_ok(E); it = _it(E, a[0]); q = _r(E, a[0]).get('fiado') or sys.exit(f"{it['nome']} não deve nada" if it else f'não há a peça "{a[0]}"')
    if E['gente'][pid]['moedas'] < q['valor']: sys.exit(f"são {q['valor']} de prata, e ele tem {E['gente'][pid]['moedas']}")
    if not _vivo(E, q['credor']): _aplica(E, 'variedade', [_p(E, a[0], 'fiado', None)], _lid(E, pid), [pid], 'a dívida morreu com o credor'); return 'O credor morreu: a palavra está solta.'
    _aplica(E, 'variedade', [['pessoa', pid, 'moedas', 'soma', -q['valor']], ['pessoa', q['credor'], 'moedas', 'soma', q['valor']], _p(E, a[0], 'fiado', None)], _lid(E, pid), [pid, q['credor']], f"{_nm(E, pid)} paga a palavra dada a {_nm(E, q['credor'])}"); return f"A palavra está paga: {q['valor']} de prata a {_nm(E, q['credor'])}."


def c_dose(E, a):
    if len(a) != 1: sys.exit('uso: dose PID')
    pid = _loja_ok(E); x = _aqui(E, pid, a[0]); estado.sem_luta(E); n = V.NOVOS['dose_que_espera']['n']['noites']
    it = next((it for it in _usa(E, pid) if (d := (_r(E, it['id']).get('doses') or {}).get(a[0])) and _dia(E) - d[0] < n and _inteira(it)), None) or sys.exit(f"não dorme nada em {x['nome']}")
    d = _r(E, it['id'])['doses']; q = min(d[a[0]][1], int(estado.pv_max(x) * V.SOLTA_TETO)); pv = x['pv'] - q; morre = pv <= 0; lid = _lid(E, pid); import gente
    ef = [_p(E, it['id'], 'doses', {k: v for k, v in d.items() if k != a[0]} or None)] + ([['pessoa', a[0], 'estado', 'poe', 'morto']] if morre else [['pessoa', a[0], 'pv', 'soma', -q]] + gente.lembra(E, a[0], pid, 'acordou o veneno que pôs em mim', -4))
    _aplica(E, 'variedade', ef + _noticia(E, lid, f"{x['nome']} {'caiu morto' if morre else 'caiu'} de um veneno que dormia, a uma palavra de {_nm(E, pid)}", 3, ja=ef), lid, [pid, a[0]], f"{_nm(E, pid)} diz a palavra, e o veneno acorda em {x['nome']}")
    return f"{_nm(E, pid)} diz a palavra. {x['nome']} {'morre' if morre else f'perde {q} de PV'}, diante de quem estiver. Onde há lei, isto é forca."


def c_raspas(E, a):
    if len(a) != 1: sys.exit('uso: raspas PID')
    pid = a[0]; p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"'); r = list((p.get('marca') or {}).get('raspas') or []); por = {}
    for b in r: por.setdefault(M.le_materia(b)[1] or 0, []).append(b)
    c = next((c for c in sorted(por, reverse=True) if len(por[c]) >= V.RASPAS), None)
    if c is None: return f"A caixa de {p['nome']}: " + (', '.join(f'{len(v)} {T.CATS[k]}' for k, v in sorted(por.items())) or 'vazia') + f' ({V.RASPAS} da mesma categoria viram 1 de matéria)'
    b = max(sorted(set(por[c])), key=por[c].count); usa = sorted(por[c], key=lambda x: x != b)[:V.RASPAS]
    for x in usa: r.remove(x)
    ok = _gasta(E, pid, 1, f"{p['nome']} funde a limalha da caixa", lambda: [['pessoa', pid, 'marca.raspas', 'poe', r or None], ['pessoa', pid, 'carga.' + b, 'soma', 1]]); return f"Da limalha sai 1 de {estado.nome_bem(b)}." if ok else 'O bloco parou no meio: a limalha fica na caixa.'


def _enxerto_erro(E, pid, de, para):
    import oficio, itens, tabelas_efeitos as TE, tabelas_oficio as TO
    if de is para: return 'são a mesma peça'
    if (x := next((x for x in (de, para) if __import__('forja_alta').ocupada_nao(E, x['id'])), None)): return __import__('forja_alta').ocupada_nao(E, x['id'])      # a peça numa obra ou na bancada de outro não se gasta nem se muda
    if de['tipo'] != para['tipo'] or de['tipo'] not in TE.PECAS_LUTA: return 'o enxerto passa de uma peça de luta para outra do mesmo tipo'
    if de['cat'] >= 4 or de.get('nucleo_de'): return f"{de['nome']} não serve de doadora (peça com núcleo, Única ou acima)"
    if (x := next((x for x in (de, para) if _r(E, x['id']).get('fiado')), None)): return f"{x['nome']} está em penhor de {_nm(E, _r(E, x['id'])['fiado']['credor'])}: a palavra dada pesa nela, e a força não passa (paga-se antes)"
    if _r(E, para['id']).get('enxerto'): return f"{para['nome']} já levou um enxerto na vida"
    if len(para.get('efeitos') or []) + (para.get('efeitos_livres') or 0) >= (para.get('teto_efeitos') or TO.efeitos_max(para['cat'])): return f"{para['nome']} não tem lugar para mais um efeito"
    return None if _passaveis(de, para) else f"nada do que {de['nome']} tem cabe em {para['nome']}"


def _passaveis(de, para):
    import itens
    out = []
    for e in de.get('efeitos') or []:
        if not isinstance(e, dict) or any(e.get(x) for x in ('emprestado', 'vidro', 'cheio')) or e.get('chave') in [y.get('chave') for y in para.get('efeitos') or [] if isinstance(y, dict)] or itens.de_preco(e.get('chave')): continue
        n = {k: v for k, v in e.items() if k in ('chave', 'contra')}
        if itens.efeito_erro(para, n, novo=True) is None: out.append(n)
    return out


def _enxerta_ef(E, pid, de, para):
    """(os efeitos, o texto) do enxerto que pega ou não pega"""
    import essencias as ES
    e = estado.sorte(E, f"reacoes|enxerto|{de['id']}|{para['id']}").choice(_passaveis(de, para)); hoje = _dia(E); a = [x[0] for x in ES.da_peca(de) + ES.da_peca(para)]; ess = MV.essencia_do_efeito(e['chave'])
    if ess and ES.oposta(ess) in a: return [['item', de['id'], 'some'], ['item', para['id'], 'some']], f"As duas naturezas se odeiam: o aço grita, e {de['nome']} e {para['nome']} se perdem."
    r = _r(E, de['id']); ef = [['item', de['id'], 'some'], ['item', para['id'], 'efeito', 'junta', e], _p(E, para['id'], 'enxerto', dict(de=de['nome'], dia=hoje)), ['item', para['id'], 'historia', 'junta', f"Dia {hoje}: leva em si o que {de['nome']} era"]]; mais = ''
    if de.get('maldita') and not para.get('maldita'): ef.append(['item', para['id'], 'maldita', 'poe', de['maldita']])
    if r.get('lembra') and para['cat'] in (2, 4) and not _r(E, para['id']).get('lembra'): ef.append(_p(E, para['id'], 'lembra', r['lembra'])); mais = ' E lembra o que a outra lembrava.'
    import itens; return ef, f"{para['nome']} recebe {itens.NOME_EFEITO.get(e['chave']) or e['chave']}. {de['nome']} não existe mais.{mais} O que a outra era vem junto: quem a conheceu pode reconhecê-la."


def c_enxerta(E, a):
    if len(a) != 2: sys.exit('uso: enxerta DE PARA')
    pid = _loja_ok(E); de, para = MV._na_mao(E, a[0]), MV._na_mao(E, a[1]); import oficio
    t = next((_it(E, i) for of in ('forja', 'couro') for i in oficio.efeitos_em_uso(E, pid, of)['de'].get('enxerto', [])), None) or sys.exit('o enxerto pede uma ferramenta com ele, em uso')
    if oficio.banca_dele(E, pid, E['gente'][pid]['lugar']) is None: sys.exit('aqui não há bancada')
    if not MV._pode(E, t['id'], 'enxerto', V.ENXERTO_DIAS): sys.exit(f"de novo em {MV._falta(E, t['id'], 'enxerto', V.ENXERTO_DIAS)} dias")
    x = _enxerto_erro(E, pid, de, para)
    if x: sys.exit(x)
    R = []
    def faz(): ef, tx = _enxerta_ef(E, pid, _it(E, a[0]), _it(E, a[1])); R.append(tx); return ef + [_p(E, t['id'], 'u_enxerto', _dia(E))] + (_aprende(E, pid, 'hab/efeito-enxerto', _pagina_ef('enxerto')) if _jogador(E, pid) else [])
    return R[0] if _gasta(E, pid, V.ENXERTO_BLOCOS, f"{_nm(E, pid)} passa a força de {de['nome']} para {para['nome']}", faz) else 'O trabalho parou no meio: nada passou.'


def _mao_pode(E, pid, o, q):
    """as (peça, efeito) que q pode emprestar nesta obra"""
    return _da_mao(E, q, o.get('oficio') or 'forja')


def _da_mao(E, q, of):
    """as (peça, efeito) das ferramentas que são dele e estão em uso (nunca o que lhe emprestaram)"""
    import oficio, tabelas_oficio as TO
    return sorted({(x[0], e['chave']) for x in oficio.ferramentas(E, q, of).values() if x for e in x[1].get('efeitos') or () if isinstance(e, dict) and e.get('chave') in TO.FERRAMENTA_EFEITOS and e['chave'] not in ('molde', 'degrau', 'mao_emprestada', 'enxerto')})


def c_mao(E, a):
    if len(a) != 3: sys.exit('uso: mao OBRA PID EFEITO')
    import oficio, gente, tabelas_oficio as TO
    pid = _loja_ok(E); o = (E['itens'].get('obras') or {}).get(a[0]) or sys.exit(f'não há a obra "{a[0]}"'); x = _aqui(E, pid, a[1]); k = TO.chave_efeito(a[2])
    if o.get('quem') != pid or o.get('oficio') not in ('forja', 'couro'): sys.exit('só na obra dele, de forja ou de couro')
    if not oficio.efeitos_em_uso(E, pid, o['oficio']).get('mao_emprestada'): sys.exit('pede uma ferramenta com a Mão Emprestada, em uso')
    if o.get('blocos'): sys.exit('a mão se junta ao abrir a obra, antes do primeiro bloco')
    if _oc(E).get(f'emprestada/{a[0]}') is not None: sys.exit('já há uma mão emprestada nesta obra')
    if gente.opiniao(E, a[1], pid)[0] < 0: return f"{x['nome']} não empresta a mão a quem não quer bem."
    c = _mao_pode(E, pid, o, a[1]); i = next((i for i, y in c if y == k), None)
    if i is None: sys.exit(f"{x['nome']} pode emprestar: " + (', '.join(sorted({V.FERRAMENTA_LADO.get(y, {}).get('nome', y.replace('_', ' ')) for _, y in c})) or 'nada'))
    _aplica(E, 'variedade', [_m(f'emprestada/{a[0]}', dict(de=a[1], iid=i, ef=k)), _m(f'mao_deve/{a[1]}', dict(a=pid, ate=_dia(E) + V.ENXERTO_DIAS))], _lid(E, pid), [pid, a[1]], f"{x['nome']} empresta a mão a {_nm(E, pid)}")
    return f"{x['nome']} fica na oficina até o fim da obra, com a ferramenta dele. A peça sai com dois sinetes, e ele aprende o que vir entrar no fogo. Até o Dia {_dia(E) + V.ENXERTO_DIAS}, a próxima obra dele leva o efeito mais forte da sua ferramenta."


def c_junta(E, a):
    if len(a) != 1: sys.exit('uso: junta IID (depois do ajuste) | junta pedra (na coleta)')
    pid = _loja_ok(E)
    if a[0] == 'pedra':
        p = E['gente'][pid]; s = (p.get('marca') or {}).get('caca'); c = (p.get('marca') or {}).get('coleta_fx') or {}; import coleta_fx
        lid = s.get('ermo') if isinstance(s, dict) and s.get('quer') == 'coleta' else sys.exit('só no ermo, na coleta'); it = coleta_fx.usa(E, p, s['alvo'])
        if not _sabe(E, pid, 'comb/teima_da_pedra') or not (_tem_ef(it, 'insistencia') and _tem_ef(it, 'olho_do_veio')): sys.exit('ele não sabe fazer a pedra falar')
        if c.get('dia') != _dia(E) or int(c.get('insiste') or 0) < V.TEIMA_FALHAS: sys.exit(f'a pedra só fala depois de {V.TEIMA_FALHAS} blocos seguidos sem nada, no mesmo dia')
        if _oc(E).get(f'teima/{lid}/{pid}') is not None: sys.exit('esta pedra já falou')
        return '\n'.join(_teima(E, pid, lid, it))
    it = _it(E, a[0]) or sys.exit(f'não há a peça "{a[0]}"'); s = it.get('sob_medida') or {}
    if not _sabe(E, pid, 'comb/feita_para_um'): sys.exit('ele não sabe fazer isso')
    if it.get('sinete') != pid or s.get('id') not in E['gente'] or _r(E, a[0]).get('um'): sys.exit(f"{it['nome']} pede o sinete dele e a medida de quem vai usar")
    return '\n'.join(_so_dele(E, pid, a[0], s['id']))


def c_acorda(E, a):
    if len(a) != 1: sys.exit('uso: acorda IID')
    pid = _loja_ok(E); it = MV._na_mao(E, a[0]); u = _r(E, a[0]).get('um')
    if not u or u == pid: sys.exit(f"{it['nome']} não estranha esta mão")
    if _vivo(E, u): sys.exit(f"{_nm(E, u)} vive: a peça é dele")
    import oficio
    if oficio.banca_dele(E, pid, E['gente'][pid]['lugar']) is None: sys.exit('aqui não há bancada')
    return f"{it['nome']} passa a conhecer {_nm(E, pid)}." if _gasta(E, pid, 1, f"{_nm(E, pid)} ensina {it['nome']} a conhecer a mão nova", lambda: [_p(E, a[0], 'um', pid)]) else 'O bloco parou no meio.'


def sabe_comb(E, pid):
    """a página de combinação que esta pessoa sabe (ferreiro, capitão, caçador de nível 20 para cima), ou None: sai da semente"""
    p = E['gente'].get(pid) or {}
    return estado.sorte_fixa(E, 'reacoes|sabe|' + pid).choice(sorted(V.COMB)) if p.get('nivel', 0) >= V.SABE_NIVEL and p.get('papel') in ('ferreiro', 'capitao', 'capitão', 'cacador', 'caçador', 'guarda', 'mercenario') else None


def c_pergunta(E, a):
    if len(a) != 1: sys.exit('uso: pergunta PID (o ferreiro, o capitão, o caçador: o que as peças dele conversam)')
    import gente
    pid = _loja_ok(E); x = _aqui(E, pid, a[0]); k = sabe_comb(E, a[0]); op = gente.opiniao(E, a[0], pid)[0]
    if op < 2: return f"{x['nome']} muda de assunto. Isso não se vende: conta-se a quem fez alguma coisa por ele."
    if not k or _sabe(E, pid, 'comb/' + k): return f"{x['nome']} não sabe nada que ele já não saiba."
    ok = _gasta(E, pid, 1, f"{x['nome']} conta a {_nm(E, pid)} o que viu duas peças fazerem", lambda: _comb_pagina(E, pid, k)); return f"{x['nome']} conta: {V.COMB[k]['nome']} ({V.COMB[k]['onde']}). Quando {V.COMB[k]['quando']}. Está no caderno." if ok else 'A conversa parou no meio.'


VERBOS = dict(ver=c_ver, terra=c_terra, segredo=c_segredo, trinca=c_trinca, fiado=c_fiado, paga=c_paga, dose=c_dose, raspas=c_raspas, enxerta=c_enxerta, mao=c_mao, junta=c_junta, acorda=c_acorda, pergunta=c_pergunta)


# ==================== O MUNDO QUE ANDA ====================
MUNDO_USA = ('come_o_nome', 'palavra_de_peso', 'punhado_de_casa', 'enxerto', 'mao_emprestada')


def virada(E):
    if not G.vale(E): return
    hoje = _dia(E)
    for i, r in [(k[5:], v) for k, v in _oc(E).items() if k.startswith('peca/') and isinstance(v, dict) and (v.get('fiado') or v.get('doses'))]:
        if r.get('fiado') and hoje > r['fiado']['ate']: _vence(E, i, r['fiado'])
        if r.get('doses') and all(hoje - v[0] >= V.NOVOS['dose_que_espera']['n']['noites'] for v in r['doses'].values()): _aplica(E, 'variedade', [_p(E, i, 'doses', None)], None, [], '(segredo do Mestre) uma dose que dormia perdeu a força')
    var = [(i, e['chave']) for i, it in E['itens']['itens'].items() for e in it.get('efeitos') or () if isinstance(e, dict) and e.get('chave') in MUNDO_USA]
    for i, k in var:
        it = _it(E, i)                                       # (relido: o que veio antes pode ter gasto a peça)
        if not it: continue
        d = it.get('dono')
        if k == 'come_o_nome' and _vivo(E, d): _fome(E, i, it, d, hoje)
        elif k != 'come_o_nome' and _vivo(E, d) and not _jogador(E, d): _usa_o_mundo(E, i, it, k, d, hoje)
    for k in [k for k, v in _oc(E).items() if k.startswith(('lanterna/', 'mao_deve/')) and isinstance(v, dict) and v['ate'] < hoje or k.startswith('nome/') and isinstance(v, int) and v < hoje or k.startswith('faltou/') and not _faltou(E, k[7:])]: _aplica(E, 'variedade', [_m(k, None)], None, [], '(segredo do Mestre) um prazo passou')
    MV.virada(E); _chegam(E, hoje)


# ---------- as peças novas chegam à mão de quem o desenho nomeia, e à bigorna do mundo: uma por vez, pela fila ----------
def _livre_do_jogador(E): return MV._dele(E)


def _vaga(it, k):
    """cabe em `it`, hoje, o efeito k?"""
    import itens, tabelas_oficio as TO
    return len(it.get('efeitos') or []) + (it.get('efeitos_livres') or 0) < (it.get('teto_efeitos') or TO.efeitos_max(it['cat'])) and itens.efeito_erro(it, dict(chave=k), novo=True) is None


def _planta_ef(E, k, hoje):
    """(os efeitos, o lugar, o texto da mesa, a notícia) de pôr k na mão de quem o quer, ou None se não há quem. A peça que ele já tem, se nela cabe; senão uma que chega de fora, paga por ele ao lugar"""
    import itens, mercado
    P = V.PLANTA[k]; dele = _livre_do_jogador(E); eu = E['gente'].get(estado.eu(E)) or {}; casa = set(eu.get('lacos') or {}) | {x for x, y in E['gente'].items() if eu.get('casa') and y.get('casa') == eu['casa']}; r = estado.sorte_fixa(E, f'reacoes|planta|{k}'); its = E['itens']['itens']
    al = [q for q in sorted(E['gente']) if (p := E['gente'][q])['estado'] == 'vivo' and not p.get('jogador') and p.get('papel') in P['papeis'] and p.get('lugar') in E['lugares'] and p['nivel'] >= P['nivel'] and q not in casa]
    if not al: return None
    if P.get('ordem') == 'nivel': al.sort(key=lambda q: (-E['gente'][q]['nivel'], q))
    elif P.get('ordem') == 'pobre': al.sort(key=lambda q: (E['gente'][q].get('moedas') or 0, q))
    else: r.shuffle(al)
    cand = {}
    for i in sorted(its):                                    # (uma volta só pelas peças: o mundo cheio tem mais de mil)
        if its[i].get('tipo') == P['tipo'] and i not in dele: cand.setdefault(its[i].get('dono'), []).append(i)
    for q in al:                                             # a que ele já tem
        i = next((i for i in cand.get(q, ()) if its[i].get('uso') and its[i]['cat'] <= 3 and not its[i].get('benta') and not MV._lenda(its[i]) and _vaga(its[i], k)), None)
        if i: return [['item', i, 'efeito', 'junta', dict(chave=k)], ['item', i, 'historia', 'junta', f"Dia {hoje}: voltou de uma viagem fazendo o que não fazia"]], E['gente'][q]['lugar'], f"(segredo do Mestre) {its[i]['nome']} tem uma coisa nova", P['diz'].format(n=E['gente'][q]['nome'])
    if P['tipo'] == 'arma': return None                      # a arma Rara não aparece do nada: espera quem a tenha
    q = al[0]; p = E['gente'][q]; lid = p['lugar']; it = itens.item(P['tipo'], P['cat'], P['nome'].format(n=p['nome']), dono=q, efeitos=[dict(chave=k)], historia=[f"Dia {hoje}: veio de fora, com {p['nome']}"], **P.get('kw', {}))
    s = f"i{E['itens']['seq'] + 1:04d}"; v = min(int(mercado.valor(it)), (p.get('moedas') or 0) // 2); uso = P.get('uso')
    ef = [['item', 'nasce', it]] + ([['pessoa', q, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]] if v > 0 else [])
    if uso: ef += [['item', i, 'uso', 'poe', None] for i in sorted(its) if its[i].get('dono') == q and its[i].get('uso') == uso] + [['item', s, 'uso', 'poe', uso]]
    return ef, lid, f"(segredo do Mestre) {it['nome']} chega de fora", P['diz'].format(n=p['nome'])


def _forja_ef(E, n, hoje):
    """a obra Incomum ou melhor de um ferreiro do mundo, pela Lei do Valor, para a loja do lugar dele: (o lugar, a frase da notícia), ou None se nenhum pode. A n-ésima: as ímpares procuram o efeito entre os novos"""
    import itens, mercado, oficio, pecas, tabelas_efeitos as TE
    rs = estado.sorte(E, f'reacoes|forja|{n}'); F = [q for q, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and not p.get('jogador') and p.get('papel') == 'ferreiro' and (p.get('maestria') or {}).get('forja', 0) >= V.FORJA_MAO and p['nivel'] >= V.FORJA_NIVEL and p.get('lugar') in E['lugares']]
    F = [(q, c) for q in F for c in (2, 1) if (c == 1 or (E['gente'][q]['maestria'].get('forja', 0) >= V.FORJA_MESTRE)) and E['lugares'][E['gente'][q]['lugar']]['estoque'].get(f'metal:{c}', 0) >= V.FORJA_METAL]
    if not F: return None
    melhor = {q: max(c for x, c in F if x == q) for q, _ in F}; com_mao = [q for q in melhor if _tem_ferramenta(E, q, 'mao_emprestada') and _pode_mao(E, q)]; q = com_mao[0] if com_mao else rs.choice(sorted(melhor)); c = melhor[q]; p = E['gente'][q]; lid = p['lugar']; ef0 = []; quem = q; outro = None
    if com_mao:                                              # a mão emprestada: o mestre de fora entra na oficina, e a obra sai com a melhor das duas mãos
        o = max((x for x, g in E['gente'].items() if x != q and g['estado'] == 'vivo' and not g.get('jogador') and g.get('papel') == 'ferreiro'), key=lambda x: ((E['gente'][x].get('maestria') or {}).get('forja', 0), E['gente'][x]['nivel'], x), default=None)
        if o: outro = o; quem = max((q, o), key=lambda x: ((E['gente'][x].get('maestria') or {}).get('forja', 0), E['gente'][x]['nivel'])); ef0 = [_m(f'mao_deve/{o}', dict(a=q, ate=hoje + V.ENXERTO_DIAS))]
    tipo = rs.choice(('arma', 'arma', 'escudo', 'armadura')); it = itens.item(tipo, c, onde=lid, **(dict(familia=rs.choice(('espada', 'lança', 'machado', 'martelo', 'adaga'))) if tipo == 'arma' else dict(material='malha') if tipo == 'armadura' else {}))
    lei = pecas.obra(E, quem, c, lid, rs, teto=c, peca=it) if pecas.vale(E) else dict(cat=c, livres=1, cheios=0, teto=None, tosca=False); metal = [['estoque', lid, f'metal:{c}', 'soma', -V.FORJA_METAL]]
    if lei['cat'] is None or lei['cat'] < 1: _aplica(E, 'querer', metal + ef0, lid, [q], f"{p['nome']} perde o metal numa obra que não saiu"); return lid, None
    if lei['cat'] != c: it = itens.item(tipo, lei['cat'], onde=lid, **{k: it[k] for k in ('familia', 'material') if it.get(k)})
    it['feito_por'] = q; it['historia'] = [f"Dia {hoje}: feita por {p['nome']}" + (f", com a mão de {_nm(E, outro)}" if outro else '')]
    if lei['teto'] is not None: it['teto_efeitos'] = lei['teto']
    if lei['livres']: it['efeitos_livres'] = lei['livres']
    if lei['cheios']: it['cheios_livres'] = lei['cheios']
    if lei['tosca']: it['dur'][0] = max(1, int(it['dur'][1] * __import__('tabelas_oficio').TOSCA))
    v = min(int(mercado.valor(it) * mercado.C.PAGA_PECA), int(E['lugares'][lid]['estoque'].get('prata', 0))); s = f"i{E['itens']['seq'] + 1:04d}"
    _aplica(E, 'querer', metal + [['item', 'nasce', it]] + ([['estoque', lid, 'prata', 'soma', -v], ['pessoa', q, 'moedas', 'soma', v]] if v > 0 else []) + ef0, lid, [q], f"{p['nome']} faz {it['nome']} para a loja {estado.de(E, lid)}")
    novos = [k for k in oficio.efeitos_que_cabem(_it(E, s)) if k in V.NOVOS] if _it(E, s).get('efeitos_livres') and n % 2 else []
    if novos: oficio._escolhe(E, s, rs.choice(sorted(novos)), quem=q, como='no sorteio', sorteado=True)
    if _it(E, s).get('efeitos_livres'): oficio.sorteia(E, s, q)
    if outro: return lid, f"{p['nome']} trouxe {_nm(E, outro)} para uma obra só, e a praça viu quem entrou na oficina"
    return lid, f"{p['nome']} pôs na loja {it['nome']}, melhor do que se costuma ver ali" if _it(E, s).get('efeitos') else None


def _tem_ferramenta(E, q, k): return any(it.get('dono') == q and it.get('tipo') == 'ferramenta' and it['dur'][0] > 0 and any(isinstance(e, dict) and e.get('chave') == k for e in it.get('efeitos') or ()) for it in E['itens']['itens'].values())
def _pode_mao(E, q): return not any(k.startswith('mao_deve/') and isinstance(v, dict) and v.get('a') == q for k, v in _oc(E).items())


def _chegam(E, hoje):
    """(a virada) depois das duas primeiras notícias, uma peça nova por vez: ora na mão de quem a procura, ora saída da bigorna de um ferreiro do mundo; nunca mais de uma por V.CHEGA_DIAS, e sempre na fila"""
    import fila
    m = _oc(E).get('entrada/reacoes'); c = _oc(E).get('chegou/pecas') or dict(n=0, foi=[], dia=None)
    falta = [k for k in V.PLANTA if k not in c['foi']]
    if m is None or len(_oc(E).get('chegou/marcas') or []) < 2 or hoje - (c['dia'] if c['dia'] is not None else m) < V.CHEGA_DIAS * (1 if falta else 2): return      # postas todas, só a bigorna, e mais devagar
    if not fila.vez(E, 'reacoes', miuda=True):
        q = fila.espera_ef(E, 'reacoes', True)
        if q: _aplica(E, 'variedade', q, None, [], '(segredo do Mestre) a vez na fila')
        return
    n = c['n'] + 1; marca = lambda k, fala=True: [_m('chegou/pecas', dict(n=n, foi=c['foi'] + ([k] if k in V.PLANTA else []), dia=hoje))] + (fila.marca_ef(E, 'reacoes', k, True) if fala else [])
    if n % 2 and falta:
        for k in falta:
            x = _planta_ef(E, k, hoje)
            if x: ef, lid, t, nov = x; ef = ef + marca(k); _aplica(E, 'variedade', ef + _noticia(E, lid, nov, 1, ja=ef), lid, [], t); return
    x = _forja_ef(E, n, hoje); fala = bool(x and x[1]); ef = marca('forja', fala); _aplica(E, 'variedade', ef + (_noticia(E, x[0], x[1], 1, ja=ef) if fala else []), x[0] if x else None, [], '(segredo do Mestre) a bigorna do mundo')      # sem o que contar, a vez da fila fica para outra área


def _vence(E, iid, q):
    import gente
    it = _it(E, iid); c, d = q['credor'], q['quem']; ef = [_p(E, iid, 'fiado', None)]
    if not _vivo(E, c): _aplica(E, 'variedade', ef, None, [], '(segredo do Mestre) uma dívida sem credor'); return
    lid = _lid(E, d) if d in E['gente'] else None; nome = it['nome'] if it else 'a peça que ele deu em penhor'
    if q.get('penhor'):
        s = q['penhor']; ef += gente.lembra(E, s['de'], d, 'vendeu o que eu lhe contei', -5) + [_m(f"vendido/{s['de']}", dict(por=d, a=c, dia=_dia(E)))] + ([['item', iid, 'dur', 'soma', -it['dur'][0]]] if it and _r(E, iid).get('segredo') else []) + ([_p(E, iid, 'segredo', None)] if _r(E, iid).get('segredo') else [])
        _aplica(E, 'variedade', ef, lid, [d, c], f"a dívida de {_nm(E, d)} morre, e {_nm(E, c)} passa a saber o que não devia"); _nota(E, d, f"O dia da palavra passou sem prata: a dívida com {_nm(E, c)} morreu, o segredo de {_nm(E, s['de'])} é dele agora, e {_nm(E, s['de'])} já sabe quem o vendeu." + (f" {nome} trincou." if it else '')); return
    if it and it.get('dono') != c: ef += ([['item', iid, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', iid, 'dono', 'poe', c]]      # onde quer que esteja: na mão de outro, na prateleira de uma loja, no chão
    ef += ([['item', iid, 'historia', 'junta', f"Dia {_dia(E)}: ficou com {_nm(E, c)}, pela palavra que {_nm(E, d)} não cumpriu"]] if it else []) + [_m(f'faltou/{d}', _dia(E))] + gente.lembra(E, c, d, 'não cumpriu a palavra dada' if it else 'não cumpriu a palavra dada, e deu fim ao penhor', -3)      # a peça que já não existe não apaga a dívida
    _aplica(E, 'variedade', ef + (_noticia(E, lid, f"{_nm(E, d)} deu a palavra e não pagou", 2, ja=ef) if lid else []), lid, [d, c], f"{nome} passa a {_nm(E, c)}: a palavra não foi cumprida" if it else f"{_nm(E, d)} não cumpriu a palavra, e o penhor já não existe"); _nota(E, d, f"O dia da palavra passou: {nome} agora é de {_nm(E, c)}, e a praça sabe que {_nm(E, d)} não pagou." if it else f"O dia da palavra passou, e não há mais peça a entregar: {_nm(E, c)} não esquece, e a praça sabe que {_nm(E, d)} não pagou.")


def _fome(E, i, it, d, hoje):
    r = _r(E, i); n = V.NOVOS['come_o_nome']['n']['dias']; u = r.get('u_fome')
    if u is None: _aplica(E, 'variedade', [_p(E, i, 'u_fome', hoje)], None, [], '(segredo do Mestre) uma peça começa a ter fome'); return
    if hoje - u < n or it.get('uso') is None: return
    import caderno
    lv = _livro(E, d); ef = [_p(E, i, 'u_fome', hoje)]; pg = min(lv, key=lambda k: (lv[k].get('d', 0), k)) if lv else None
    if pg: ef += caderno.esquece(E, d, pg); _nota(E, d, f"{it['nome']} passou {n} dias sem nome novo, e comeu uma página do caderno: {str(lv[pg].get('t') or pg).split(':')[0]}. Aquilo volta a ser ?.")
    elif r.get('comeu'): ef.append(_p(E, i, 'comeu', None)); _nota(E, d, f"{it['nome']} passou {n} dias com fome, e esqueceu o que tinha comido.")
    _aplica(E, 'variedade', ef, None, [d], f"{it['nome']} tem fome, e come o que acha")


def _usa_o_mundo(E, i, it, k, d, hoje):
    """a gente do mundo usa a peça que tem, uma vez a cada 28 dias (o dia de cada uma sai da semente)"""
    if k == 'punhado_de_casa':
        if it.get('uso') and not _r(E, i).get('terra') and E['gente'][d].get('casa'): _aplica(E, 'variedade', [_p(E, i, 'terra', dict(lugar=E['gente'][d]['lugar'], dia=hoje))], None, [], '(segredo do Mestre) alguém guarda terra de casa')
        return
    if (hoje + estado.sorte_fixa(E, f'reacoes|dia|{i}').randrange(28)) % 28 or not _inteira(it): return
    p = E['gente'][d]; lid = p.get('lugar'); aqui = [q for q, x in E['gente'].items() if q != d and x.get('lugar') == lid and x['estado'] == 'vivo' and not x.get('jogador')]
    if k == 'palavra_de_peso':
        c = max((q for q in aqui if E['gente'][q].get('papel') in ('mercador', 'nobre', 'senhor') and (E['gente'][q].get('moedas') or 0) >= 60), key=lambda q: (E['gente'][q]['moedas'], q), default=None); f = _r(E, i).get('fiado')
        if f and p.get('moedas', 0) >= f['valor'] + 20: _aplica(E, 'variedade', [['pessoa', d, 'moedas', 'soma', -f['valor']], ['pessoa', f['credor'], 'moedas', 'soma', f['valor']], _p(E, i, 'fiado', None)], lid, [], f"{p['nome']} paga o que devia pela palavra"); return
        if c and p.get('moedas', 0) < V.PALAVRA_POUCO and it.get('uso'):
            import mercado
            ef, _ = _fiado_ef(E, d, it, c, min(int(mercado.valor(it)), E['gente'][c]['moedas'] // 3), False)
            if ef: _aplica(E, 'variedade', ef + _noticia(E, lid, f"{p['nome']} comprou sem prata, só com a palavra e a mão no amuleto", 1, ja=ef), lid, [], f"{p['nome']} leva fiado de {_nm(E, c)}")
    elif k == 'enxerto' and p.get('papel') == 'ferreiro' and MV._pode(E, i, 'enxerto', V.ENXERTO_DIAS):
        meus = [x for x in E['itens']['itens'].values() if x.get('dono') == d and not x.get('uso') and x.get('tipo') in ('arma', 'armadura', 'escudo') and not x.get('benta')]
        dele = _livre_do_jogador(E); morta = [x for x in E['itens']['itens'].values() if x.get('tipo') in ('arma', 'armadura', 'escudo') and x['id'] not in dele and not x.get('benta') and not MV._lenda(x) and (g := E['gente'].get(x.get('dono'))) and g['estado'] == 'morto' and g.get('lugar') == lid]      # a cova que amanhece aberta
        loja = [x for x in E['itens']['itens'].values() if x.get('onde') == lid and not x.get('dono') and x.get('tipo') in ('arma', 'armadura', 'escudo') and not x.get('benta')]
        par = next(((a, b) for a in sorted([x for x in meus if x['dur'][0] <= x['dur'][1] // 2] + morta, key=lambda x: (x['dur'][0], x['id'])) for b in sorted(meus + loja, key=lambda x: (-x['cat'], x['id'])) if a is not b and _enxerto_erro(E, d, a, b) is None), None)
        if par: ef, tx = _enxerta_ef(E, d, *par); _aplica(E, 'variedade', ef + [_p(E, i, 'u_enxerto', hoje)] + _noticia(E, lid, f"{p['nome']} comprou arma de defunto, e dela fez outra coisa", 1, ja=ef), lid, [], f"(segredo do Mestre) um enxerto: {tx}")
    elif k == 'mao_emprestada' and p.get('papel') == 'ferreiro':
        o = next((o for o in (E['itens'].get('obras') or {}).values() if o.get('quem') == d and o.get('oficio') in ('forja', 'couro') and _oc(E).get(f"emprestada/{o['id']}") is None), None)
        c = next(((q, i2, k2) for q in sorted(aqui) if E['gente'][q].get('papel') == 'ferreiro' for i2, k2 in _mao_pode(E, d, o, q)), None) if o else None
        if c: ef = [_m(f"emprestada/{o['id']}", dict(de=c[0], iid=c[1], ef=c[2])), _m(f'mao_deve/{c[0]}', dict(a=d, ate=hoje + V.ENXERTO_DIAS))]; _aplica(E, 'variedade', ef + _noticia(E, lid, f"{p['nome']} trouxe {_nm(E, c[0])} para uma obra só, e a praça viu quem entrou na oficina", 1, ja=ef), lid, [], f"{_nm(E, c[0])} empresta a mão a {p['nome']}")


# ==================== A MESA ====================
def mesa(E):
    if not G.vale(E): return []
    eu = estado.eu(E); L = []
    for i, r in ((k[5:], v) for k, v in _oc(E).items() if k.startswith('peca/') and isinstance(v, dict) and (v.get('fiado') or v.get('doses'))):
        it = _it(E, i)
        if (q := r.get('fiado')) and q['quem'] == eu: L.append(f"A palavra dada: {q['valor']} de prata a {_nm(E, q['credor'])} até o Dia {q['ate']} (`reacoes.py paga {i}`)")
        if it and r.get('doses') and it.get('dono') == eu: L += [f"Dorme veneno em {_nm(E, q)} (`reacoes.py dose {q}`: à vista de todos, e onde há lei é forca)" for q, v in r['doses'].items() if _dia(E) - v[0] < V.NOVOS['dose_que_espera']['n']['noites']][:1]
    p = E['gente'].get(eu) or {}
    if (p.get('marca') or {}).get('sem_sombra') == _dia(E): L.append('Sem sombra até o amanhecer: gente que repara nisso se benze')
    return L[:3] + MV.mesa(E)


def so_mestre(E):
    if not G.vale(E): return []
    q = [f"{k[8:]} já sabe quem lhe vendeu o segredo ({_nm(E, v['por'])})" for k, v in _oc(E).items() if k.startswith('vendido/') and isinstance(v, dict) and _dia(E) - v['dia'] <= 28]
    q += [f"{_nm(E, k[8:])} foi poupado por {_nm(E, v['por'])} no Dia {v['dia']}" for k, v in _oc(E).items() if k.startswith('poupado/') and isinstance(v, dict) and _dia(E) - v['dia'] <= 28]
    return (['peças: ' + '; '.join(q[:3])] if q else []) + MV.so_mestre(E)


def efeitos_entrada(E): return MV.efeitos_entrada(E)


def main(a):
    if not a or a[0] in ('-h', 'ajuda', 'ver') and len(a) == 1: print(__doc__); return
    E = estado.carrega()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    op = dict(x.split('=', 1) for x in a if x.split('=', 1)[0].isidentifier() and '=' in x); a = __import__('sombra').palavras('reacoes', [x for x in a if x.split('=', 1)[0] not in op or '=' not in x], op)      # a palavra e a opção que o comando não conhece recusam
    if op: sys.exit(f'aqui não se diz quem: `reacoes.py {a[0]}` é de quem joga. Nada mudou.')
    if a[0] in VERBOS: print(VERBOS[a[0]](E, a[1:]))
    elif not MV.cli(E, a): sys.exit(f'não há o comando "{a[0]}": ' + ', '.join(list(VERBOS) + list(MV.VERBOS)))
    if a[0] not in ('ver', 'marcas'): estado.grava(E)


if __name__ == '__main__': main(sys.argv[1:])
