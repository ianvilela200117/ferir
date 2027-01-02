#!/usr/bin/env python3
"""gente.py — MOTOR 10, ETAPA FINAL: A GENTE COM NOME. A MEMÓRIA (até 12 fatos com peso, de quem e do quê), a OPINIÃO que sai dela (com os porquês),
os LAÇOS (pai, irmão, aprendiz, jurado...) e O QUERER DA SEMANA: no primeiro dia de cada semana, cada nomeado quer uma coisa do papel dele, e o querer vira
ato com efeito (o ferreiro forja para a loja, o caçador caça, o guarda patrulha, o senhor paga a missão contra a frente, o velho conta a história...).
Quando o querer toca o personagem (e há motivo no estado), vira pedido na caixa.

  python3 gente.py ver PID                    quem é, o que lembra (SÓ O MESTRE vê tudo), o que acha do personagem e por quê
  python3 gente.py quem [LUGAR]               a gente com nome de um lugar (do personagem, sem LUGAR), com o que acha dele
  python3 gente.py lembra PID "fato" PESO [de=QUEM]      o Mestre põe um fato na memória de alguém (peso de −5 a 5; de quem: o personagem, se não disser)
(A etapa do peso: projeto/etapa_peso/DESENHO.md, a parte B; os números no tabelas_lacos.py) O AFETO e o RANCOR de cada nomeado pelo personagem (0 a 100 cada, separados), que os
fatos da memória movem (o mesmo peso que a memória grava, com as portas do Carisma e da Empatia) e que o tempo gasta (o afeto sem alimento cai por semana; o rancor, por estação).
Os degraus (conhecido, amigo, amigo do peito, inimigo) vão à mesa pelo gesto, nunca pelo número. O amor e o casamento; o companheiro com querer e ganância (a lealdade é o
afeto menos o rancor, e quem não é pago pode trair); o inimigo que age no querer da semana; o amigo do peito que ajuda sem ser pago; a morte com nome.
A OPINIÃO segue a soma da memória, como era: a missão oculta, o pedido do ferreiro e o exame leem a opinião (o afeto não a muda).
  python3 gente.py presente PID PRATA         dá um presente (a prata vai a quem recebe; o fato bom pesa pelo valor)
  python3 gente.py dar PID ITEM               dá uma peça a quem está junto: entra em uso na hora (o fato bom pesa pelo valor; um presente por semana conta)
  python3 gente.py paga PID                   paga o querer do companheiro (a prata do preço; a vingança e a volta para casa, o Mestre atesta)
  python3 gente.py corte PID                  a corte (1 bloco; Carisma; pede o afeto 70 e os dois livres)
  python3 gente.py pede PID                   o pedido de casamento (o dado do mundo decide por quem é pedido; aceito, a festa: prata e tempo)
"""
import re, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_regiao as R
import estado
import ganchos as G      # (variedade)


def tem(E): return bool((E.get('mundo') or {}).get('meta'))


def _alma(E, nome):      # (variedade) uma função da área 14 (alma.py), se o mundo tem o marco e ela existe; senão None
    if not G.viva(E): return None
    try: return getattr(__import__('alma'), nome, None)
    except ModuleNotFoundError: return None


def lembra(E, pid, de, o_que, peso, ajudou=False):
    """o efeito que põe um fato na memória de alguém (vai no evento de quem causa). [] se a pessoa não há, morreu ou é o personagem. (A etapa dos atributos) o fato bom pesa +1
    quando quem o causou tem Carisma 70 ou mais; e o de quem foi ajudado no pedido que fez (`ajudou`), +1 com a Empatia 70 ou mais de quem ajudou"""
    p = E['gente'].get(pid) if isinstance(pid, str) else None
    if not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador') or pid == de: return []
    q = E['gente'].get(de) if isinstance(de, str) else None
    if peso > 0 and isinstance(q, dict) and estado.doze(E):
        import atributos, tabelas_atributos as TA
        peso += (atributos.le(E, q, 'Carisma') >= TA.FAMA_CARISMA) + (ajudou and atributos.le(E, q, 'Empatia') >= TA.EMPATIA_LE)
    peso = max(-M.MEMORIA_PESO, min(M.MEMORIA_PESO, int(peso)))
    return [['pessoa', pid, 'memoria', 'junta', dict(dia=E['relogio']['dia'], de=de, o_que=o_que, peso=peso)]] + afeto_ef(E, pid, de, peso)


# ---------- (a etapa do peso) o afeto e o rancor ----------
def _vale(E):
    import fio
    return fio.vale(E)


def afeto(E, pid, de):
    """(o afeto, o rancor) de pid por `de` (0 a 100 cada)"""
    r = ((E['gente'].get(pid) or {}).get('afeto') or {}).get(de) or {}
    return r.get('a', 0), r.get('r', 0)


def afeto_ef(E, pid, de, peso):
    """o efeito que o fato de peso `peso` (o mesmo que a memória grava) tem no afeto e no rancor de pid pelo personagem. [] fora do mundo do peso, ou se `de` não é o personagem"""
    import tabelas_lacos as TL
    q = E['gente'].get(de) if isinstance(de, str) else None; p = E['gente'].get(pid) if isinstance(pid, str) else None
    if not peso or not isinstance(q, dict) or not q.get('jogador') or not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador') or not _vale(E): return []
    d = dict(a=TL.POR_PESO_BOM * peso, r=-TL.CURA_RANCOR * peso) if peso > 0 else dict(a=TL.FERE_AFETO * peso, r=-TL.POR_PESO_RUIM * peso)
    if (_f := _alma(E, 'piso')): d = _f(E, pid, de, d)      # (variedade) a farpa segura o rancor
    return [['pessoa', pid, f'afeto.{de}', 'soma', d]]


def degrau(E, pid, de):
    """o degrau de pid para `de`: inimigo (rancor 60, maior que o afeto), amigo do peito (afeto 70), amigo (40) ou conhecido; e se guarda mágoa (rancor 30)"""
    import tabelas_lacos as TL
    a, r = afeto(E, pid, de)
    d = 'inimigo' if r >= TL.INIMIGO and r >= a else 'amigo do peito' if a >= TL.PEITO else 'amigo' if a >= TL.AMIGO else 'conhecido'
    return d, (r >= TL.MAGOA and d != 'inimigo')


def gesto(E, pid, de):
    """o que o personagem vê do degrau: o gesto (nunca o número)"""
    import tabelas_lacos as TL
    if not _vale(E): return ''
    d, mg = degrau(E, pid, de)
    g = [TL.GESTO[d]] if d in TL.GESTO else []
    if mg: g.append(TL.GESTO['magoa'])
    return ', '.join(g)


def entrada_ef(E, eu):
    """(a entrada do peso) o afeto e o rancor que a memória de cada nomeado já explica (e o laço): os efeitos, e a contagem"""
    import tabelas_lacos as TL
    ef = []; n = dict(afeto=0, rancor=0)
    for k, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo' or p.get('jogador') or k == eu: continue
        mem = [m for m in p.get('memoria') or [] if m.get('de') == eu]
        bom = sum(m['peso'] for m in mem if m['peso'] > 0); mau = -sum(m['peso'] for m in mem if m['peso'] < 0)
        laco = (E['gente'][eu].get('lacos') or {}).get(k) or (p.get('lacos') or {}).get(eu)
        a = max(0, min(TL.TETO, TL.POR_PESO_BOM * bom - TL.FERE_AFETO * mau + TL.LACO_ENTRADA.get(laco, 0)))
        r = max(0, min(TL.TETO, TL.POR_PESO_RUIM * mau - TL.CURA_RANCOR * bom + TL.LACO_RANCOR.get(laco, 0)))
        if not a and not r: continue
        reg = dict(a=a, r=r); da = max([m['dia'] for m in mem if m['peso'] > 0] or [0])
        if a: reg['da'] = da or E['relogio']['dia']         # o afeto só do laço começa alimentado no dia da entrada
        if laco in TL.COMPANHEIRO and (E['gente'][eu].get('lacos') or {}).get(k) == laco: reg['pago'] = E['relogio']['dia']
        ef.append(['pessoa', k, f'afeto.{eu}', 'poe', reg]); n['afeto'] += a > 0; n['rancor'] += r > 0
    return ef, n


def ganancia(E, k):
    """o querer do companheiro (prata, fama, uma peça, vingança, voltar para casa) e o preço dele: da semente, fixo na pessoa"""
    import tabelas_lacos as TL
    r = estado.sorte_fixa(E, f'ganancia|{k}'); q = r.choices([x for x, _ in TL.QUERER_PESOS], [w for _, w in TL.QUERER_PESOS])[0]
    return q, r.randint(*TL.PRECO[q])


def companheiros(E, eu):
    import tabelas_lacos as TL
    return sorted(k for k, t in (E['gente'][eu].get('lacos') or {}).items() if t in TL.COMPANHEIRO and (E['gente'].get(k) or {}).get('estado') == 'vivo')


def conjuge(E, eu):
    return next((k for k, t in sorted((E['gente'][eu].get('lacos') or {}).items()) if t == 'cônjuge' and (E['gente'].get(k) or {}).get('estado') == 'vivo'), None)


def _querer_pago(E, eu, k):
    import tabelas_lacos as TL
    q, preco = ganancia(E, k); r = ((E['gente'][k].get('afeto') or {}).get(eu) or {}); hoje = E['relogio']['dia']
    if q == 'fama': return (E['gente'][eu].get('fama') or 0) >= preco
    if q == 'peça' and any(it.get('dono') == k and it.get('cat', 0) >= preco and it.get('tipo') in ('arma', 'armadura', 'escudo') for it in E['itens']['itens'].values()): return True
    return hoje - (r.get('pago') or r.get('da') or 0) < TL.QUERER_MES


def opiniao(E, pid, sobre):
    """(a opinião de pid sobre `sobre`, de −10 a 10; os porquês: os três fatos de maior peso)"""
    mem = [m for m in (E['gente'].get(pid, {}).get('memoria') or []) if m.get('de') == sobre]
    v = max(-M.OPINIAO_MAX, min(M.OPINIAO_MAX, sum(m['peso'] for m in mem)))
    return v, [m['o_que'] for m in sorted(mem, key=lambda m: (-abs(m['peso']), -m['dia']))[:3]]


def diz(v):
    return next(t for lim, t in R.OPINIAO_DIZ if v <= lim)


def lacos_de(E, pid): return dict(E['gente'].get(pid, {}).get('lacos') or {})
LACO_DIZ = {'pai': 'pai/mãe', 'mãe': 'pai/mãe', 'filho': 'filho/filha', 'irmão': 'irmão/irmã', 'cônjuge': 'cônjuge', 'aprendiz': 'aprendiz', 'mestre': 'mestre'}
def laco_diz(t): return LACO_DIZ.get(t, t)          # o motor não sabe o gênero de ninguém: o laço vai à mesa nas duas formas


def parentes(E, pid):
    """os parentes vivos de alguém (pelos laços dele)"""
    return [k for k, t in lacos_de(E, pid).items() if t in ('pai', 'mãe', 'filho', 'irmão', 'cônjuge', 'parente') and E['gente'].get(k, {}).get('estado') == 'vivo']


# ---------- o querer da semana ----------
def _vivos_nomeados(E):
    return [k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado') == 'vivo' and not p.get('jogador') and not p.get('rival') and p.get('papel') and not estado.fora(E, k)]


def virada(E):
    """no primeiro dia de cada semana (o dia que acabou de virar é o 1, 8, 15...), cada nomeado quer uma coisa do papel dele. (A etapa do peso) todo dia, a morte com nome;
    na semana, antes do querer: o tempo no afeto, o cônjuge, o companheiro (o querer dele e a traição); e o inimigo troca o querer por um ato contra o personagem"""
    if not tem(E): return
    peso = _vale(E); eu = estado.eu(E) if peso else None
    if peso: _luto(E)
    if (E['relogio']['dia'] - 1) % M.SEMANA != 0: return
    if peso: _semana_peso(E, eu)
    for pid in _vivos_nomeados(E):
        p = E['gente'][pid]; Q = R.QUERER.get(p['papel'])
        if peso and eu and pid in E['gente'] and E['gente'][pid].get('estado') == 'vivo' and _inimigo_age(E, pid, eu): continue
        if peso and eu and pid in E['gente'] and E['gente'][pid].get('estado') == 'vivo' and _peito_ajuda(E, pid, eu): continue
        if not Q or (peso and E['gente'][pid].get('estado') != 'vivo'): continue      # (a etapa do peso) quem morreu nesta semana (o capanga, a febre) não quer mais nada
        rs = estado.sorte(E, f'querer|{pid}'); q = rs.choices([x for x, _ in Q], [w for _, w in Q])[0]
        f = globals().get('_q_' + q)
        if f:
            try: f(E, pid, p, rs)
            except SystemExit: pass                         # o querer que não cabe (faltou prata, faltou matéria) não acontece: a semana passa


def _ap(E, pid, ef, texto):
    if ef: estado.aplica(E, 'querer', ef, onde=E['gente'][pid]['lugar'], quem=[pid], texto=texto)


def _paga(E, lid, pid, v):
    """a prata do lugar vai para a pessoa (o lugar compra o que ela fez), até o que o lugar tem"""
    v = int(min(v, E['lugares'][lid]['estoque'].get('prata', 0)))
    return [['estoque', lid, 'prata', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]] if v > 0 else []


def _q_forja(E, pid, p, rs):
    import mercado, itens
    lid = p['lugar']; est = E['lugares'][lid]['estoque']
    if est.get('metal:0', 0) < 3: return
    fam = rs.choice(['espada', 'lança', 'machado', 'adaga', 'maça']); it = itens.item('arma', 0, familia=fam, onde=lid)
    import pecas
    if pecas.vale(E):                                       # (fase 5a, 4.7) O FERREIRO DO MUNDO PELA LEI: a obra Comum rola a Lei do Valor com a faixa; perdida, o metal se vai
        lei = pecas.obra(E, pid, 0, lid, rs, teto=0, peca=it)      # (LEITURA) a peça da loja é Comum: a lei decide se sai, tosca e os efeitos
        if lei['cat'] is None:
            _ap(E, pid, [['estoque', lid, 'metal:0', 'soma', -3]], f"{p['nome']} perde o metal numa obra que não saiu"); return
        it['teto_efeitos'] = lei['teto']; it['feito_por'] = pid
        if lei['livres']: it['efeitos_livres'] = lei['livres']
        if lei['cheios']: it['cheios_livres'] = lei['cheios']
        if lei['tosca']: it['dur'][0] = max(1, int(it['dur'][1] * __import__('tabelas_oficio').TOSCA))
    v = int(mercado.valor(it) * mercado.C.PAGA_PECA); s0 = E['itens']['seq']
    it, ef_m = __import__('ramos_oficio').pelo_molde(E, pid, lid, it) if G.viva(E) else (it, [])      # (variedade) o molde na rua: troca o tipo, não nasce peça a mais
    _ap(E, pid, [['estoque', lid, 'metal:0', 'soma', -3], ['item', 'nasce', it]] + ef_m + _paga(E, lid, pid, v), f"{p['nome']} forja {it['nome']} para a loja {estado.de(E, lid)}")
    if it.get('efeitos_livres'):                            # o mundo escolhe sozinho: pelo jeito do ferreiro (a peça não tem dono)
        import oficio; oficio.escolhe_sozinho(E, f"i{s0 + 1:04d}", quem=pid)


def _q_curte(E, pid, p, rs):
    import mercado, itens
    lid = p['lugar']; est = E['lugares'][lid]['estoque']
    if est.get('couro:0', 0) < 4: return
    it = itens.item('armadura', 0, material='couro', onde=lid); v = int(mercado.valor(it) * mercado.C.PAGA_PECA)
    it, ef_m = __import__('ramos_oficio').pelo_molde(E, pid, lid, it) if G.viva(E) else (it, [])      # (variedade)
    _ap(E, pid, [['estoque', lid, 'couro:0', 'soma', -4], ['item', 'nasce', it]] + ef_m + _paga(E, lid, pid, v), f"{p['nome']} curte o couro e faz {it['nome']} para a loja")


def _ermo_perto(E, lid, quer=None):
    import caca
    es = [e for e in (E['lugares'][lid].get('vizinhos') or []) if e in E['lugares'] and caca.e_ermo(E, e)]
    if quer: es = [e for e in es if any(caca.bichos_de(E, e).get(x, 0) > 0 for x in quer)]
    return es[0] if es else None


def _q_caca(E, pid, p, rs):
    import caca, mercado
    if __import__('contrato').da_oficina(E, pid): return      # (REGRAS 38.8) nesta semana ele tira para a oficina de quem o pagou
    lid = p['lugar']; e = _ermo_perto(E, lid, ('corça', 'javali', 'ratazana'))
    if not e: return
    b = caca.bichos_de(E, e); esp = max((x for x in ('corça', 'javali', 'ratazana') if b.get(x, 0) > 0), key=lambda x: b[x])
    teto = caca.teto_de(E, e).get(esp, 1); n = 2 if b[esp] > teto * 0.6 else 1
    ef = [['lugar', e, f'bichos.{esp}', 'soma', -n], ['estoque', lid, 'comida', 'soma', 4 * n], ['estoque', lid, 'couro:0', 'soma', n]]
    ef += _paga(E, lid, pid, int(4 * n * mercado.preco(E, lid, 'comida') * 0.6))
    _ap(E, pid, ef, f"{p['nome']} caça {estado.tantos(n, estado.especie(esp)['nome'], estado.especie(esp).get('plural'))} {estado.em(E, e)} e vende a carne e o couro")


def _q_tira(E, pid, p, rs):
    import mercado
    if __import__('contrato').da_oficina(E, pid): return      # (REGRAS 38.8) nesta semana ele tira para a oficina de quem o pagou
    lid = p['lugar']; bem = {'lenhador': 'madeira:0', 'mineiro': 'metal:0', 'pescador': 'comida', 'lavrador': 'comida'}.get(p['papel'], 'comida'); n = 3
    _ap(E, pid, [['estoque', lid, bem, 'soma', n]] + _paga(E, lid, pid, int(n * mercado.preco(E, lid, bem) * 0.6)), f"{p['nome']} tira {n} de {estado.nome_bem(bem)} e vende no lugar")


def _q_serve(E, pid, p, rs):
    lid = p['lugar']
    if E['lugares'][lid]['estoque'].get('comida', 0) < 3: return
    _ap(E, pid, [['estoque', lid, 'comida', 'soma', -3]] + _paga(E, lid, pid, 4), f"{p['nome']} serve a semana na taverna")


def _q_lucra(E, pid, p, rs):
    lid = p['lugar']; _ap(E, pid, _paga(E, lid, pid, rs.randint(2, 6) + __import__('unica_gente').lucra(E, pid)), f"{p['nome']} fecha os negócios da semana")


def _q_colhe(E, pid, p, rs):
    import caca, mercado
    lid = p['lugar']; e = _ermo_perto(E, lid)
    if not e or caca.coleta_de(E, e).get('erva:0', 0) < 2: return
    _ap(E, pid, [['lugar', e, 'coleta.erva:0', 'soma', -2], ['estoque', lid, 'remédio', 'soma', 1]] + _paga(E, lid, pid, int(mercado.preco(E, lid, 'remédio') * 0.6)),
        f"{p['nome']} colhe erva {estado.em(E, e)} e faz remédio")


def _q_estuda(E, pid, p, rs):
    c = p.get('tradicao') or ('manha' if p['papel'] == 'ladino' else None)
    if c: _ap(E, pid, [['pessoa', pid, f'treino.{c}', 'soma', 6]], f"{p['nome']} estuda a semana")


def _q_treina(E, pid, p, rs):
    of = next(iter(p.get('maestria') or {}), None) or 'coleta'
    _ap(E, pid, [['pessoa', pid, f'treino.{of}', 'soma', 6]], f"{p['nome']} treina o ofício da casa")


def _q_corte(E, pid, p, rs):
    import dons                                             # (o conserto da fase 3) a Jura do Nome Calado: nunca tem fama
    if dons.fama(E, pid, 1): _ap(E, pid, dons.fama(E, pid, 1), f"{p['nome']} se mostra na corte")


def _q_imposto(E, pid, p, rs):
    lid = p['lugar']; v = int(E['lugares'][lid]['estoque'].get('prata', 0) * R.IMPOSTO)
    _ap(E, pid, _paga(E, lid, pid, v), f"{p['nome']} cobra o imposto {estado.de(E, lid)}")


def _q_patrulha(E, pid, p, rs):
    import regiao, noticias
    lid = p['lugar']; ests = [(e, o) for e, o in regiao.estradas(E, lid) if E['lugares'][e].get('bando', 0) > 0]
    if not ests: return
    e, o = max(ests, key=lambda x: E['lugares'][x[0]]['bando']); b = E['lugares'][e]['bando']
    forca = p['nivel'] // 10 + rs.randint(1, 10) + rs.randint(1, 10) + (4 if p['papel'] == 'capitão' else 0)
    forca += __import__('nome_lamina').patrulha(E, pid)      # (a equipe, nome) a arma da mão do personagem soma a categoria dela na ronda
    if forca >= 10 + b:
        n = min(b, 2 if p['papel'] == 'capitão' else 1)
        import dons                                         # (o conserto da fase 3) a Jura do Nome Calado: nunca tem fama
        _ap(E, pid, [['lugar', e, 'bando', 'soma', -n]] + dons.fama(E, pid, 1), f"{p['nome']} patrulha {E['lugares'][e]['nome']} e tira {estado.tantos(n, 'salteador', 'salteadores')} dela")
        __import__('nome_lamina').ronda(E, pid, e, n)      # (a equipe, nome) o feito da arma, e a peça que estava com o bando
    elif b >= 6 and rs.random() < 0.08:
        _ap(E, pid, [['pessoa', pid, 'estado', 'poe', 'morto']] + noticias.nova(E, lid, f"{p['nome']}, {sobre_visto(p)}, morreu numa emboscada {estado.em(E, e)}", 3, ('morte',)),
            f"{p['nome']} cai numa emboscada {estado.em(E, e)} e morre")


def _q_furta(E, pid, p, rs):
    if rs.random() > R.FURTO[0]: return
    lid = p['lugar']; alvos = [k for k in _vivos_nomeados(E) if k != pid and E['gente'][k]['lugar'] == lid and E['gente'][k]['moedas'] > 20]
    if not alvos: return
    v = rs.choice(alvos); q = min(40, int(E['gente'][v]['moedas'] * rs.uniform(0.1, 0.3)))
    if rs.random() < R.FURTO[1] * __import__('unica_gente').escapa(E, pid): _ap(E, pid, lembra(E, v, pid, 'tentou me roubar e a guarda pegou', -3), f"{p['nome']} tenta furtar {E['gente'][v]['nome']}, e a guarda pega")
    else: _ap(E, pid, [['pessoa', v, 'moedas', 'soma', -q], ['pessoa', pid, 'moedas', 'soma', q]], f"alguém furta {q} de prata de {E['gente'][v]['nome']}")



COMUM_NA_FRENTE = ('Nasce', 'Cai', 'Morre', 'Começa', 'Acaba', 'Os', 'As', 'O', 'A', 'Um', 'Uma')


def _no_meio(t):
    """a frase da crônica no meio de outra: a primeira letra só se abaixa quando a palavra é comum ("morre Sara"); o nome de gente fica como é ("Paio acha o Martelo")"""
    return t[0].lower() + t[1:] if t.split(' ', 1)[0] in COMUM_NA_FRENTE else t


def _q_conta(E, pid, p, rs):
    import noticias
    C = E['mundo'].get('cronica') or []
    if not C or rs.random() > 0.3: return
    x, _c = __import__('boca').conto(E, pid, rs) if G.viva(E) else (rs.choice(C), [])      # (variedade) nenhum dos 60 últimos
    _ap(E, pid, _c + noticias.nova(E, p['lugar'], f"{p['nome']} conta da história: no ano {x['ano']}, {_no_meio(__import__('historia_publica').limpa(x['texto']))}", 0, ('história',), f=dict(m='historia', quem=pid)), f"{p['nome']} conta uma história antiga")      # (variedade)


def _q_recompensa(E, pid, p, rs):
    import missoes, caca
    lid = p['lugar']; e = _ermo_perto(E, lid, ('lobo', 'urso', 'aranha', 'javali'))
    if not e: return
    b = caca.bichos_de(E, e); esp = next((x for x in ('urso', 'aranha', 'lobo', 'javali') if b.get(x, 0) >= 3), None)
    if esp and hasattr(missoes, 'posta'): missoes.posta(E, pid, lid, 'caça', esp, n=min(3, b[esp]), ermo=e)


def _q_escolta(E, pid, p, rs):
    import missoes, regiao
    lid = p['lugar']; ests = [(e, o) for e, o in regiao.estradas(E, lid, abertas=True) if E['lugares'][e].get('bando', 0) >= 3 and regiao.povoado(E, o)]
    if ests and hasattr(missoes, 'posta'): e, o = rs.choice(ests); missoes.posta(E, pid, lid, 'escolta', o, n=1, quem_vai=pid)


def _q_contra_frente(E, pid, p, rs):
    import missoes
    if hasattr(missoes, 'contra_frente'): missoes.contra_frente(E, pid, p['lugar'])


def _q_limpar(E, pid, p, rs):
    import missoes
    if hasattr(missoes, 'limpar'): missoes.limpar(E, pid, p['lugar'])


def _q_pede_materia(E, pid, p, rs):
    """o ferreiro sem metal pede ao personagem, se o personagem está no lugar e o ferreiro não o detesta"""
    import caixa, mercado
    eu = estado.eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo' or E['gente'][eu]['lugar'] != p['lugar'] or estado.fora(E, eu): return
    if opiniao(E, pid, eu)[0] < -2 or E['lugares'][p['lugar']]['estoque'].get('metal:0', 0) >= mercado.alvo(E, p['lugar'], 'metal:0') * 0.5: return      # o motivo: a loja com menos da metade do metal que quer ter
    n = 3; paga = int(n * mercado.preco(E, p['lugar'], 'metal:0') * 1.3) + 2; prazo = E['relogio']['dia'] + rs.randint(*R.CAIXA_PRAZO)
    rival = next((k for k in _vivos_nomeados(E) if k != pid and E['gente'][k]['papel'] in ('mineiro', 'mercador') and E['gente'][k]['lugar'] == p['lugar']), None)
    efs = dict(a=[['pessoa', eu, 'carga.metal:0', 'soma', -n], ['estoque', p['lugar'], 'metal:0', 'soma', n], ['pessoa', pid, 'moedas', 'soma', -paga], ['pessoa', eu, 'moedas', 'soma', paga]] + lembra(E, pid, eu, 'me trouxe o metal quando faltou', 2, ajudou=True),
               b=lembra(E, pid, eu, 'disse que não tinha o metal', -1),
               c=lembra(E, pid, eu, 'calou quando pedi o metal', -R.CAIXA_CUSTO) + (lembra(E, pid, rival, 'me arranjou o metal', 1) if rival else []))
    caixa.nova(E, pid, f"{n} de metal Comum (paga {paga} de prata)", prazo, dict(a='entrega o metal', b='diz que não tem', c='cala'), efs, 'c', motivo=f"a forja {estado.de(E, p['lugar'])} está sem metal")


# ---------- (a etapa do peso) a semana dos laços ----------
def _semana_peso(E, eu):
    """o tempo no afeto (o afeto sem alimento cai por semana; o rancor, por estação; o sangue tem piso), o cônjuge (a casa, a companhia, o querer; vai embora se o
    rancor passa do afeto), o companheiro (o querer sem paga vira rancor; com a lealdade baixa e a oferta de fora, trai)"""
    import tabelas_lacos as TL, noticias
    hoje = E['relogio']['dia']; estacao = (hoje - 1) % M.ESTACAO == 0; ef = []
    eu_vivo = bool(eu) and E['gente'][eu].get('estado') == 'vivo'
    for k, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'vivo' or not isinstance(p.get('afeto'), dict): continue
        for q, r in sorted(p['afeto'].items()):
            da = da_r = 0
            if hoje - (r.get('da') or 0) >= TL.FOME_AFETO and r.get('a', 0) > 0:
                sangue = (p.get('lacos') or {}).get(q) in TL.SANGUE or (E['gente'].get(q, {}).get('lacos') or {}).get(k) in TL.SANGUE
                junto = sangue and (E['gente'].get(q) or {}).get('estado') == 'vivo' and E['gente'][q].get('lugar') == p.get('lugar')      # o sangue que mora junto: o convívio alimenta
                da = 0 if junto else -min(TL.AFETO_CAI, max(0, r['a'] - (TL.SANGUE_PISO if sangue else 0)))
            if estacao and r.get('r', 0) > 0: da_r = -min(TL.RANCOR_CAI, r['r'])
            if da_r and (_f := _alma(E, 'piso')): da_r = _f(E, k, q, dict(a=da, r=da_r))['r']      # (variedade)
            if da or da_r: ef.append(['pessoa', k, f'afeto.{q}', 'soma', dict(a=da, r=da_r)])
    if not eu_vivo:
        if ef: estado.aplica(E, 'semana', ef, texto='o tempo nos laços: o afeto sem alimento cai; a mágoa dura')
        return
    c = conjuge(E, eu)
    if c:
        cl = E['gente'][c]['lugar']; junto = estado.onde(E, eu) == cl or E['gente'][eu]['lugar'] == cl
        ef.append(['pessoa', c, f'afeto.{eu}', 'soma', dict(a=TL.CONJUGE_JUNTO, r=0) if junto else dict(a=0, r=TL.CONJUGE_LONGE)])
        rs = estado.sorte(E, f'conjuge|{c}'); v = min(rs.randint(*TL.CONJUGE_GASTA), max(0, E['gente'][eu]['moedas']))
        if v > 0: ef += [['pessoa', eu, 'moedas', 'soma', -v], ['estoque', cl, 'prata', 'soma', v]]
    if ef: estado.aplica(E, 'semana', ef, quem=[eu], texto='o tempo nos laços; a casa (o que o cônjuge gasta vai ao lugar)')
    if c and E['gente'][c].get('estado') == 'vivo':
        a, r = afeto(E, c, eu)
        if r - a > TL.CONJUGE_VAI:
            volta = (E['gente'][c].get('marca') or {}).get('casou_de'); lid = volta if volta in E['lugares'] else E['gente'][c]['lugar']
            ef2 = [['pessoa', eu, f'lacos.{c}', 'poe', None], ['pessoa', c, f'lacos.{eu}', 'poe', None], ['pessoa', c, 'lugar', 'poe', lid]] + lembra(E, c, eu, 'fui embora: não aguentei mais', -4)
            ef2 += noticias.nova(E, E['gente'][c]['lugar'], f"{E['gente'][c]['nome']} deixou {E['gente'][eu]['nome']} e foi embora", 2, ('laço',), ja=ef2, f=dict(m='laco', k='largou', quem=c, com=eu))      # (variedade)
            estado.aplica(E, 'laco', ef2, onde=E['gente'][c]['lugar'], quem=[eu, c], texto=f"{E['gente'][c]['nome']} vai embora: o rancor passou do afeto")
    for k in companheiros(E, eu):
        if E['gente'][k].get('estado') != 'vivo': continue
        if (_f := _alma(E, 'irmao')) and _f(E, k): continue      # (variedade) o irmão de estrada não se vende nem cobra
        if not _querer_pago(E, eu, k): estado.aplica(E, 'semana', [['pessoa', k, f'afeto.{eu}', 'soma', dict(a=0, r=TL.RANCOR_FOME)]], quem=[k], texto=f"{E['gente'][k]['nome']} não tem o que quer ({ganancia(E, k)[0]})")
        _trai(E, eu, k)


def _oferta(E, eu, k):
    """quem faz a oferta de fora ao companheiro: o inimigo do fio vivo; um rival no lugar dele; o dono de uma frente viva no lugar dele (ou None)"""
    import fio, frentes
    F = fio.de(E, eu)
    if F:
        q = fio.inimigo(E, F)
        if (E['gente'].get(q) or {}).get('estado') == 'vivo': return q
    lid = E['gente'][k]['lugar']
    r = next((q for q, g in sorted(E['gente'].items()) if isinstance(g, dict) and g.get('rival') and g.get('estado') == 'vivo' and g.get('lugar') == lid and q != k), None)
    if r: return r
    return next((f['dono'] for f in frentes.ativas(E).values() if f['dono'] in E['gente'] and E['gente'][f['dono']]['estado'] == 'vivo' and E['gente'][f['dono']]['lugar'] == lid and f['dono'] != k), None)


def _trai(E, eu, k):
    if (_f := _alma(E, 'trai')): return _f(E, eu, k)      # (variedade) a traição com três sinais (lacos_var)
    import tabelas_lacos as TL, noticias, fio, frentes
    a, r = afeto(E, k, eu); leal = a - r
    if leal >= TL.LEALDADE_TRAI: return
    of = _oferta(E, eu, k)
    if not of: return
    rs = estado.sorte(E, f'trai|{k}')
    if rs.random() >= TL.TRAI_BASE + (TL.LEALDADE_TRAI - leal) / 100: return
    q, preco = ganancia(E, k); p = E['gente'][eu]; junto = E['gente'][k]['lugar'] == p['lugar']
    v = int(min(p['moedas'] * TL.TRAI_LEVA, (preco if q == 'prata' else 10) * 3)) if junto else 0
    ef = [['pessoa', eu, f'lacos.{k}', 'poe', 'inimigo'], ['pessoa', k, f'lacos.{eu}', 'poe', 'inimigo'], ['pessoa', k, f'afeto.{eu}', 'soma', dict(a=-a, r=0)]]
    if v > 0: ef += [['pessoa', eu, 'moedas', 'soma', -v], ['pessoa', k, 'moedas', 'soma', v]]
    ef += noticias.nova(E, E['gente'][k]['lugar'], f"{E['gente'][k]['nome']} traiu {p['nome']}" + (f" e levou {v} de prata" if v else '') + ' e foi embora', 2, ('laço', 'traição'), ja=ef)
    estado.aplica(E, 'laco', ef, onde=E['gente'][k]['lugar'], quem=[eu, k], texto=f"{E['gente'][k]['nome']} trai {p['nome']} (a lealdade {leal}; a oferta de {E['gente'][of]['nome']})")
    F = fio.de(E, eu)
    if F and of == fio.inimigo(E, F):                       # a venda ao inimigo do fio: o relógio dele anda
        f = frentes.todas(E).get(F['frente']) or {}
        if f and not f.get('fim') and f['passo'] < M.FRENTE_PASSOS: frentes.passo(E, F['frente'], 'o companheiro vendido')


def _inimigo_age(E, pid, eu):
    """o inimigo (o degrau: rancor 60) troca o querer da semana por um ato contra o personagem: o boato, a denúncia, o capanga, a venda ao inimigo do fio. True se agiu"""
    import tabelas_lacos as TL, regiao, fio, frentes
    if (_f := _alma(E, 'escondido')) and _f(E): return False      # (variedade) ninguém o acha
    if pid == eu or degrau(E, pid, eu)[0] != 'inimigo' or estado.fora(E, pid): return False
    if __import__('catalogo').com_medo(E, pid, eu): return False      # (a equipe, catálogo) a Ameaça Surda: quem foi ameaçado não arma nada enquanto ela pesa
    rs = estado.sorte(E, f'inimigo|{pid}')
    if rs.random() >= TL.INIMIGO_AGE: return False
    p = E['gente'][pid]; lid = p['lugar']; nome = p['nome']; eu_n = E['gente'][eu]['nome']
    ato = rs.choices([x for x, _ in TL.INIMIGO_ATOS], [w for _, w in TL.INIMIGO_ATOS])[0]
    F = fio.de(E, eu); f = (frentes.todas(E).get(F['frente']) or {}) if F else {}
    if ato == 'vende' and not (f and not f.get('fim') and f['passo'] < M.FRENTE_PASSOS): ato = 'boato'
    if ato == 'vende':
        frentes.passo(E, F['frente'], f'{nome} vendeu o que sabia'); return True
    ef = []
    if ato == 'boato' and G.viva(E): ef = __import__('boca').boato_ef(E, pid, eu)      # (variedade) a culpa anda com a próxima notícia dele
    if ato == 'boato' and not ef:      # (variedade)
        xs = sorted(k for k, g in E['gente'].items() if isinstance(g, dict) and g.get('estado') == 'vivo' and g.get('lugar') == lid and k not in (pid, eu) and not g.get('jogador'))
        for x in rs.sample(xs, min(TL.BOATO_QUANTOS, len(xs))): ef += lembra(E, x, eu, f'ouviu de {nome} que {eu_n} não presta', -1)
    elif ato == 'denuncia':
        g = next((k for k, x in sorted(E['gente'].items()) if isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('lugar') == lid and x.get('papel') in ('guarda', 'capitão', 'senhor') and k != pid), None)
        if g: ef += lembra(E, g, eu, f'{nome} denunciou {eu_n}', -2)
    else:
        es = sorted(regiao.estradas(E, E['gente'][eu]['lugar'])); v = min(TL.CAPANGA_PRATA, p.get('moedas', 0))
        if es and v > 0 and E['lugares'][es[0][0]].get('bando', 0) < R.BANDO_TETO: ef += [['lugar', es[0][0], 'bando', 'soma', 1], ['pessoa', pid, 'moedas', 'soma', -v], ['estoque', es[0][0], 'prata', 'soma', v]]
    if not ef: return False
    estado.aplica(E, 'querer', ef, onde=lid, quem=[pid], texto=f"{nome} age contra {eu_n} ({ato}; o rancor dele)")
    return True


def _peito_ajuda(E, pid, eu):
    """o amigo do peito no mesmo lugar ajuda sem ser pago (a prata dele, se o personagem está sem) ou diz a verdade que dói (quem quer mal ao personagem). True se agiu"""
    import tabelas_lacos as TL
    if pid == eu or degrau(E, pid, eu)[0] != 'amigo do peito' or E['gente'][pid]['lugar'] != E['gente'][eu]['lugar'] or estado.fora(E, pid): return False
    rs = estado.sorte(E, f'peito|{pid}')
    if rs.random() >= TL.PEITO_AJUDA: return False
    p = E['gente'][pid]; q = E['gente'][eu]
    if q['moedas'] < 20 and p.get('moedas', 0) >= 30:
        estado.aplica(E, 'querer', [['pessoa', pid, 'moedas', 'soma', -TL.PEITO_PRATA], ['pessoa', eu, 'moedas', 'soma', TL.PEITO_PRATA]], onde=p['lugar'], quem=[pid, eu],
                      texto=f"{p['nome']} dá {TL.PEITO_PRATA} de prata a {q['nome']}, sem pedir nada"); return True
    ini = sorted(k for k, g in E['gente'].items() if isinstance(g, dict) and g.get('estado') == 'vivo' and k not in (pid, eu) and degrau(E, k, eu)[0] == 'inimigo')
    if not ini: return False
    x = rs.choice(ini)
    if ((q.get('marca') or {}).get('aviso') or {}).get('quem') == x: return False
    estado.aplica(E, 'querer', [['pessoa', eu, 'marca.aviso', 'poe', dict(dia=E['relogio']['dia'], de=pid, quem=x)]], onde=p['lugar'], quem=[pid, eu], texto=f"{p['nome']} avisa {q['nome']}: {E['gente'][x]['nome']} lhe quer mal")
    return True


def _luto(E):
    """A MORTE COM NOME: quem morreu ontem deixa o fato de peso na memória de quem tinha laço com ele, e a notícia diz quem ficou (o amigo do personagem vai ao SÓ O MESTRE)"""
    import tabelas_lacos as TL, noticias
    ontem = E['relogio']['dia'] - 1; ef = []
    for k, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or p.get('estado') != 'morto' or (p.get('morte') or {}).get('dia') != ontem: continue
        ficam = sorted(q for q, g in E['gente'].items() if isinstance(g, dict) and g.get('estado') == 'vivo' and ((g.get('lacos') or {}).get(k) or (p.get('lacos') or {}).get(q)))
        if not ficam: continue
        for q in ficam: ef += lembra(E, q, k, f"a morte de {p['nome']}", TL.LUTO_PESO) if not E['gente'][q].get('jogador') else []
        lid = (p.get('morte') or {}).get('onde') or p['lugar']
        ef += noticias.nova(E, lid, f"{p['nome']} morreu; ficam " + ', '.join(f"{E['gente'][q]['nome']} ({laco_diz((E['gente'][q].get('lacos') or {}).get(k) or 'parente')})" for q in ficam[:4]), 1, ('morte', 'luto'), ja=ef)
    if ef: estado.aplica(E, 'semana', ef, texto='a morte com nome: quem ficou lembra')


# ---------- (a etapa do peso) os atos: o presente, a paga, a corte, o pedido ----------
def _junto(E, eu, k, o_que):
    p = estado.presente(E, eu, o_que); q = E['gente'].get(k) or sys.exit(estado.falta_pessoa(k))
    if q.get('estado') != 'vivo' or q.get('jogador'): sys.exit(f"{q['nome']} não está aqui para isso")
    if q['lugar'] != estado.onde(E, eu) or estado.fora(E, k): sys.exit(f"{q['nome']} está {estado.em(E, q['lugar'])}")
    if not _vale(E): sys.exit('os laços com peso valem depois da entrada do peso (`python3 peso.py entrada`)')
    return p, q


def presente(E, eu, k, v):
    import tabelas_lacos as TL
    p, q = _junto(E, eu, k, 'dar um presente')
    if v < TL.PRESENTE_MIN or p['moedas'] < v: sys.exit(f"o presente é de {TL.PRESENTE_MIN} de prata ou mais, e {p['nome']} tem {p['moedas']}")
    r = ((q.get('afeto') or {}).get(eu) or {}); hoje = E['relogio']['dia']
    peso = 0 if hoje - (r.get('presente') or -99) < M.SEMANA * TL.PRESENTE_SEMANA else next((w for lim, w in TL.PRESENTE if v <= lim), TL.PRESENTE[-1][1])
    ef = [['pessoa', eu, 'moedas', 'soma', -v], ['pessoa', k, 'moedas', 'soma', v]] + (lembra(E, k, eu, f'me deu um presente ({v} de prata)', peso) if peso else [])
    ef.append(['pessoa', k, f'afeto.{eu}', 'presente', hoje])
    estado.aplica(E, 'laco', ef, onde=q['lugar'], quem=[eu, k], texto=f"{p['nome']} dá um presente a {q['nome']} ({v} de prata)")
    return f"{q['nome']} recebe o presente" + (f": {gesto(E, k, eu) or 'agradece'}" if peso else ' (outro presente na mesma semana é só prata)')


def paga(E, eu, k):
    import tabelas_lacos as TL
    p, q = _junto(E, eu, k, 'pagar o querer')
    if k not in companheiros(E, eu): sys.exit(f"{q['nome']} não é companheiro de {p['nome']} (jurado, aprendiz ou amigo)")
    qr, preco = ganancia(E, k); ef = [['pessoa', k, f'afeto.{eu}', 'pago', E['relogio']['dia']]]
    if qr == 'prata':
        if p['moedas'] < preco: sys.exit(f"{q['nome']} quer {preco} de prata; {p['nome']} tem {p['moedas']}")
        ef += [['pessoa', eu, 'moedas', 'soma', -preco], ['pessoa', k, 'moedas', 'soma', preco]]
    elif qr == 'fama': sys.exit(f"o querer de {q['nome']} (fama) se paga sozinho, pelo estado: a fama {preco} do personagem")
    elif qr == 'peça': sys.exit(f"o querer de {q['nome']} (uma peça) se paga sozinho, pelo estado: uma arma, armadura ou escudo {['Comum', 'Incomum', 'Rara', 'Épica'][min(preco, 3)]} ou melhor na mão dele (a peça se dá com `gente.py dar {k} ITEM`)")
    ef += lembra(E, k, eu, f"me deu o que eu queria ({TL.QUERERES[qr]})", 1)
    estado.aplica(E, 'laco', ef, onde=q['lugar'], quem=[eu, k], texto=f"{p['nome']} paga o querer de {q['nome']} ({TL.QUERERES[qr]})")
    return f"{q['nome']} tem o que queria ({TL.QUERERES[qr]})"


def _familia(E, eu, k):
    import tabelas_lacos as TL
    return (E['gente'][eu].get('lacos') or {}).get(k) in TL.FAMILIA or (E['gente'][k].get('lacos') or {}).get(eu) in TL.FAMILIA


def _livre(E, k): return not conjuge(E, k) if E['gente'][k].get('jogador') else not any(t == 'cônjuge' and (E['gente'].get(x) or {}).get('estado') == 'vivo' for x, t in (E['gente'][k].get('lacos') or {}).items())


def corte(E, eu, k):
    import tabelas_lacos as TL, teste, atributos, ato
    p, q = _junto(E, eu, k, 'fazer a corte')
    a, r = afeto(E, k, eu)
    if a < TL.CORTE_AFETO or r >= TL.CORTE_RANCOR: sys.exit(f"{q['nome']} não está para isso ({gesto(E, k, eu) or 'conhecido'})")
    if not (_livre(E, eu) and _livre(E, k)): sys.exit('os dois não estão livres')
    if (q.get('idade') or 99) < TL.CORTE_IDADE or (p.get('idade') or 99) < TL.CORTE_IDADE or q.get('papel') == 'criança': sys.exit('a corte é só entre adultos: os dois de 20 anos ou mais')
    if _familia(E, eu, k): sys.exit(f"{q['nome']} é da família: não há corte")
    contra = T.cd(TL.CORTE_CONTRA) - (a - TL.CORTE_AFETO) // 5
    rr = teste.rola(E, f"a corte a {q['nome']}", 'Carisma', contra, bonus=T.bonus(atributos.le(E, p, 'Carisma')))
    cs = dict((p.get('marca') or {}).get('corte') or {})
    if rr['passou']: cs[k] = E['relogio']['dia']; ef = [['pessoa', eu, 'marca.corte', 'poe', cs]] + lembra(E, k, eu, 'me cortejou, e eu gostei', 2)
    else: ef = lembra(E, k, eu, 'a corte não me tocou', -1)
    ato.passa(E, eu, TL.CORTE_BLOCOS, 'laco', esforco='leve', texto=f"{p['nome']} faz a corte a {q['nome']}", mais=lambda i: ef if i == 0 else [])
    return f"A corte ({rr['total']} contra {contra}): " + ('aceita: o pedido pode vir (`gente.py pede PID`)' if rr['passou'] else f"{q['nome']} não se deixa levar")


def pede(E, eu, k):
    import tabelas_lacos as TL, ato, noticias
    p, q = _junto(E, eu, k, 'pedir em casamento')
    cs = dict((p.get('marca') or {}).get('corte') or {}); hoje = E['relogio']['dia']
    if hoje - cs.get(k, -999) > TL.CORTE_VALE: sys.exit(f"sem a corte aceita nos últimos {TL.CORTE_VALE} dias, não há pedido (`gente.py corte {k}`)")
    if not (_livre(E, eu) and _livre(E, k)): sys.exit('os dois não estão livres')
    if _familia(E, eu, k): sys.exit(f"{q['nome']} é da família: não há pedido")
    a, r = afeto(E, k, eu)
    if a < TL.CORTE_AFETO: sys.exit(f"{q['nome']} esfriou ({gesto(E, k, eu) or 'conhecido'})")
    ch = max(0.0, min(TL.PEDE_TETO, TL.PEDE_BASE + (a - TL.CORTE_AFETO) / 100 - 2 * r / 100))
    sim = estado.sorte(E, f'pede|{eu}|{k}').random() < ch
    if not sim:
        cs.pop(k, None); ef = [['pessoa', eu, 'marca.corte', 'poe', cs]] + lembra(E, k, eu, 'pediu cedo demais', -1)
        estado.aplica(E, 'laco', ef, onde=q['lugar'], quem=[eu, k], texto=f"{q['nome']} recusa o pedido de {p['nome']}")
        return f"{q['nome']} diz que não (agora)."
    if p['moedas'] < TL.FESTA_PRATA: sys.exit(f"{q['nome']} diz que sim; mas a festa custa {TL.FESTA_PRATA} de prata, e {p['nome']} tem {p['moedas']} (nada mudou: volte com a prata)")
    lid = E['gente'][eu]['lugar']; cs.pop(k, None)
    ef = [['pessoa', eu, 'moedas', 'soma', -TL.FESTA_PRATA], ['estoque', lid, 'prata', 'soma', TL.FESTA_PRATA], ['pessoa', eu, 'marca.corte', 'poe', cs],
          ['pessoa', eu, f'lacos.{k}', 'poe', 'cônjuge'], ['pessoa', k, f'lacos.{eu}', 'poe', 'cônjuge'], ['pessoa', k, 'marca.casou_de', 'poe', q['lugar']]]
    if q['lugar'] != lid: ef.append(['pessoa', k, 'lugar', 'poe', lid])
    ef += lembra(E, k, eu, 'casamos', 5)
    for x, t in sorted((q.get('lacos') or {}).items()):
        if t in ('pai', 'mãe', 'filho', 'irmão') and (E['gente'].get(x) or {}).get('estado') == 'vivo' and x != eu and not (p.get('lacos') or {}).get(x):
            ef += [['pessoa', eu, f'lacos.{x}', 'poe', 'parente'], ['pessoa', x, f'lacos.{eu}', 'poe', 'parente']] + lembra(E, x, eu, f"casou com {q['nome']}", 1)
    ef += noticias.nova(E, lid, f"{p['nome']} e {q['nome']} se casam: há festa", 2, ('laço', 'casamento'), ja=ef, f=dict(m='laco', k='casa', quem=eu, com=k))      # (variedade)
    ato.passa(E, eu, TL.FESTA_BLOCOS, 'laco', esforco='leve', texto=f"a festa: {p['nome']} e {q['nome']} se casam", mais=lambda i: ef if i == 0 else [])
    return f"{q['nome']} diz que sim. A festa ({TL.FESTA_PRATA} de prata, {TL.FESTA_BLOCOS} blocos): agora é {laco_diz('cônjuge')}."


def gera(E, r):
    """o Dia 1: a gente já se conhece (os laços da família vêm do gerador); nada mais a fazer aqui"""
    return []


# ---------- a apresentação (a etapa do Dia 310) ----------
def _dela(p):
    """o nome é de mulher? (só o do povo humano: a lista de nomes tem os dela depois de 'Alba'; o nome feito de sílabas, pela letra do fim)"""
    import nomes as NM
    if p.get('povo') not in (None, 'humano'): return False
    a = (p.get('nome') or '').split(' ')[0]; D = NM.HUMANO_DADO
    return D.index(a) >= D.index('Alba') if a in D else a.endswith('a')


def sobre_visto(p):
    """(a equipe, a estrada) o `sobre` no nome de quem o tem: 'a capitã da guarda', 'a maga', 'aventureira, anda sozinha' (o texto do papel nasce no masculino, e a lista de quem está aqui já diz 'capitã')"""
    s = p.get('sobre') or ''; pap = p.get('papel')
    if not pap or not _dela(p): return s
    s = re.sub(rf"^(o )?{re.escape(pap)}\b", lambda m: ('a ' if m[1] else '') + R.PAPEL_ELA.get(pap, pap), s)
    return re.sub(r'^o mestre\b', 'a mestra', re.sub(r'^o mais velho\b', 'a mais velha', re.sub(r'\b(veteran|novat|sozinh|herdeir)o\b', r'\1a', s)))


def oficio_visto(p, truque=True):
    """a classe e a magia que se VEEM numa pessoa: 'Benzedor; cura, bênção' ('' se não há; `truque` falso cala quem só tem truque). A Secreta não se vê; no máximo dois feitiços, os mais altos (só truque, o truque)"""
    c = p.get('classe'); out = []
    if isinstance(c, dict) and c.get('nome') and not c.get('apagada') and not str(c.get('chave', '')).startswith('S:'):
        a, _, b = c['nome'].partition(' '); nm = b if a.lower() in ('o', 'a', 'os', 'as') and b else c['nome']; out.append(nm[0].upper() + nm[1:])
    fs = sorted(p.get('feiticos') or [], key=lambda f: -T.FEITICOS.get(f, {}).get('grau', 0)); alto = [f for f in fs if T.FEITICOS.get(f, {}).get('grau', 0) >= 1]
    if alto or fs and truque: out.append(', '.join(T.nome_feitico(f) for f in (alto or fs)[:2]))
    return '; '.join(out)


def unica_vista(p, E=None, nome=False):
    """(a etapa 310, a parte 10) a ÚNICA da classe de alguém, só o que se vê: o nome e o que ela faz, sem número ('' se não há, ou se a classe é Secreta)"""
    if not isinstance(p.get('classe'), dict) or p['classe'].get('apagada') or str(p['classe'].get('chave', '')).startswith('S:'): return ''
    import unica; return unica.a_vista(p, E, nome)


def _conhecido(E, p):
    """o personagem conhece esta pessoa? (um laço, ou ela tem memória dele)"""
    eu = estado.eu(E); return bool(eu) and (eu in (p.get('lacos') or {}) or any(m.get('de') == eu for m in p.get('memoria') or [] if isinstance(m, dict)))


def apresenta(E, pid, truque=True):
    """como a mesa diz alguém: 'Fábio, sacerdote (Benzedor; cura, bênção)'. O papel, a classe e a magia que se veem; quem tem um dizer só seu (o rival da guilda, a bruxa do brejo, o nobre da casa)
    fica com o dizer. Quem não tem papel (a vila de teste) sai como sempre: o nome e o `sobre`"""
    p = E['gente'][pid]; s = p.get('sobre') or ''; pap = p.get('papel')
    if not pap: return p['nome'] + (f' ({s})' if s else '')
    padrao = (R.SOBRE.get(pap) or pap).split('{')[0]; v = oficio_visto(p, truque); un = unica_vista(p, E, True) if v and _conhecido(E, p) else ''      # (de quem ele conhece, o nome da única vai junto)
    if un: v += f'; {un}'
    if pap != 'nobre' and (not s or s.startswith(padrao)): return f"{p['nome']}, {R.PAPEL_ELA.get(pap, pap) if _dela(p) else pap}" + (f' ({v})' if v else '')
    return p['nome'] + f" ({'; '.join(x for x in (s.split(';')[0], v) if x)})"


# ---------- a mesa ----------
def mesa(E):
    if not tem(E): return []
    eu = estado.eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo' or estado.fora(E, eu): return []
    lid = E['gente'][eu]['lugar']; L = []
    for k, q in E['gente'].items():
        if k == eu or q.get('estado') != 'vivo' or q.get('lugar') != lid or estado.fora(E, k): continue
        v, pq = opiniao(E, k, eu); laco = lacos_de(E, eu).get(k); gs = gesto(E, k, eu)      # (a etapa do peso) o degrau pelo gesto, nunca o número
        if v or laco or gs: L.append(f"- {q['nome']}" + (f" ({laco_diz(laco)})" if laco else '') + f": {diz(v)}" + (f" ({v:+d})" if v else '') + (f"; {gs}" if gs else '') + (f" — {'; '.join(x + (f' (× {pq.count(x)})' if pq.count(x) > 1 else '') for x in dict.fromkeys(pq))}" if pq else ''))
    L = __import__('sombra').junta(L)                       # (a equipe, sombra) a praça que viu o mesmo flagrante sai numa linha só
    L = ['**O que a gente daqui lembra de você:**'] + L if L else []
    av = (E['gente'][eu].get('marca') or {}).get('aviso')                 # (a etapa do peso) a verdade que dói, do amigo do peito (uma semana)
    if isinstance(av, dict) and E['relogio']['dia'] - av.get('dia', 0) < M.SEMANA and av.get('quem') in E['gente'] and av.get('de') in E['gente']:
        L.append(f"- {E['gente'][av['de']]['nome']} avisou: {E['gente'][av['quem']]['nome']} lhe quer mal")
    import atributos, tabelas_atributos as TA               # (a etapa dos atributos) LER O QUERER: com Empatia 70 ou mais, o querer da semana de quem está à frente, em palavras
    if estado.doze(E) and atributos.le(E, E['gente'][eu], 'Empatia') >= TA.EMPATIA_LE:
        qs = [f"{q['nome']}: {q['querer'].get('o_que')}" for k, q in E['gente'].items() if k != eu and q.get('estado') == 'vivo' and q.get('lugar') == lid and not estado.fora(E, k)
              and isinstance(q.get('querer'), dict) and q['querer'].get('o_que')]
        if qs: L += ['**O que a gente daqui quer nesta semana** (a sua Empatia lê): ' + ' · '.join(qs[:TA.EMPATIA_QUANTOS]) + (f" · e mais {len(qs) - TA.EMPATIA_QUANTOS}" if len(qs) > TA.EMPATIA_QUANTOS else '')]
    return L


def ver(E, pid):
    p = E['gente'].get(pid) or sys.exit(estado.falta_pessoa(pid))
    eu = estado.eu(E); pap = p.get('papel', '?'); L = [f"{p['nome']} [{pid}] · {R.PAPEL_ELA.get(pap, pap) if _dela(p) else pap} · {estado.em(E, p['lugar'])} · " + (estado.morte_diz(E, p) if p['estado'] != 'vivo' else f"nível {p['nivel']}, {p.get('idade', '?')} anos")]
    if p.get('papel') and oficio_visto(p): L.append(f"  classe e magia que se veem: {oficio_visto(p)}")
    if unica_vista(p, E): L.append(f"  a única da classe: {unica_vista(p, E)}")
    if p.get('casa'): L.append(f"  casa: {(E['mundo'].get('casas') or {}).get(p['casa'], {}).get('nome', p['casa'])}")
    if p.get('lacos'): L.append('  laços: ' + ', '.join(f"{E['gente'][k]['nome']} ({laco_diz(t)})" for k, t in p['lacos'].items() if k in E['gente']))
    if eu and eu != pid:
        v, pq = opiniao(E, pid, eu); L.append(f"  sobre você: {diz(v)} ({v:+d})" + (f" — {'; '.join(x + (f' (× {pq.count(x)})' if pq.count(x) > 1 else '') for x in dict.fromkeys(pq))}" if pq else ''))
    if p.get('memoria'): L.append('  SÓ O MESTRE, a memória: ' + ' · '.join(f"Dia {m['dia']}, {E['gente'].get(m['de'], {}).get('nome', m['de'])}: {m['o_que']} ({m['peso']:+d})" for m in p['memoria']))
    if p.get('querer'): L.append(f"  quer: {p['querer'].get('o_que')}")
    if eu and eu != pid and _vale(E):                       # (a etapa do peso) o afeto e o rancor: o número é SÓ O MESTRE; o personagem vê o gesto
        a, r = afeto(E, pid, eu); d, mg = degrau(E, pid, eu)
        L.append(f"  SÓ O MESTRE, o afeto: {a}, o rancor: {r} ({d}{', guarda mágoa' if mg else ''}; a lealdade {a - r})" + (f" · o querer de companheiro: {ganancia(E, pid)[0]} ({ganancia(E, pid)[1]})" if pid in companheiros(E, eu) else '')
                 + (f" · o gesto: {gesto(E, pid, eu)}" if gesto(E, pid, eu) else ''))
    L += [f"  SÓ O MESTRE, {x}" for x in G.junta('gente.ver', E, pid)]      # (variedade)
    return '\n'.join(L)


def so_mestre(E):
    """(a etapa do peso) os laços que pesam: os amigos do peito, os inimigos, o cônjuge e o companheiro com a lealdade baixa (uma linha, os nomes)"""
    import tabelas_lacos as TL
    eu = estado.eu(E)
    if not tem(E) or not eu or not _vale(E): return []
    pe = []; ini = []
    for k, q in sorted(E['gente'].items()):
        if not isinstance(q, dict) or q.get('estado') != 'vivo' or k == eu: continue
        d = degrau(E, k, eu)[0]
        if d == 'amigo do peito': pe.append(q['nome'])
        elif d == 'inimigo': ini.append(q['nome'])
    baixos = [E['gente'][k]['nome'] for k in companheiros(E, eu) if afeto(E, k, eu)[0] - afeto(E, k, eu)[1] < TL.LEALDADE_TRAI]
    L = (['os amigos do peito: ' + ', '.join(pe[:6])] if pe else []) + (['os inimigos (rancor 60): ' + ', '.join(ini[:6])] if ini else []) + (['a lealdade baixa: ' + ', '.join(baixos)] if baixos else [])
    return ['os laços: ' + ' · '.join(L)] if L else []


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if a and a[0] == 'dar':                                 # (a equipe, nome) O AFILHADO: a peça muda de mão ali, e entra em uso na hora
        if len(a) != 3: sys.exit('use: `gente.py dar PID ITEM`')
        E = estado.carrega(); eu = estado.eu(E) or sys.exit('não há personagem'); out = __import__('nome_lamina').da(E, eu, a[1], a[2]); estado.grava(E); print(out); print(__import__('ato').ultima_linha(E, eu)); sys.exit()
    if not a or a[0] not in ('ver', 'quem', 'lembra', 'presente', 'paga', 'corte', 'pede'): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'ver':
        if len(a) != 2: sys.exit('use: `gente.py ver PID`')
        print(ver(E, a[1]))
    elif a[0] in ('presente', 'paga', 'corte', 'pede'):
        eu = estado.eu(E) or sys.exit('não há personagem')
        if a[0] == 'presente':
            if len(a) != 3 or not a[2].isdigit(): sys.exit('use: `gente.py presente PID PRATA`')
            print(presente(E, eu, a[1], int(a[2])))
        else:
            if len(a) != 2: sys.exit(f'use: `gente.py {a[0]} PID`')
            print(dict(paga=paga, corte=corte, pede=pede)[a[0]](E, eu, a[1]))
        estado.grava(E)
    elif a[0] == 'quem':
        lid = a[1] if len(a) > 1 else (E['gente'][estado.eu(E)]['lugar'] if estado.eu(E) else None)
        if lid not in E['lugares']: sys.exit('diga o lugar: `gente.py quem LUGAR`')
        eu = estado.eu(E)
        for k, q in E['gente'].items():
            if q.get('lugar') == lid and q.get('estado') == 'vivo' and k != eu:
                print(f"- {q['nome']} [{k}]: {sobre_visto(q)}" + (f" · {oficio_visto(q)}" if q.get('papel') and oficio_visto(q) else '') + (f" · {diz(opiniao(E, k, eu)[0])}" if eu else ''))
    else:
        op = dict(x.split('=', 1) for x in a[1:] if '=' in x); pos = [x for x in a[1:] if '=' not in x]
        if len(pos) != 3 or not pos[2].lstrip('-').isdigit(): sys.exit('use: `gente.py lembra PID "fato" PESO [de=QUEM]`')
        ef = lembra(E, pos[0], op.get('de') or estado.eu(E), pos[1], int(pos[2]))
        if not ef: sys.exit(f'{pos[0]} não guarda memória (não há, morreu, ou é o personagem)')
        estado.aplica(E, 'mestre', ef, quem=[pos[0]], texto=f"{E['gente'][pos[0]]['nome']} lembra: {pos[1]}"); estado.grava(E); print('feito.')
