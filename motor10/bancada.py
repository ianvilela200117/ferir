#!/usr/bin/env python3
"""bancada.py — MOTOR 10, A BANCADA INTEIRA: o que os ofícios ganham em cima do que já havia. Os números moram no tabelas_bancada.py.

  NA LUTA
    A POÇÃO NOVA (`beber fôlego`, cinza, sapo, coruja): o magia.bebe chama o `bebeu`.
    O FRASCO (`Nome: atirar fogo em Rui` · `atirar visgo casa 7`): 1 ação, um por turno, a até 4 casas; pega todos da casa, amigo ou inimigo. O magia.ordem lê a ordem; o `atira` a faz.
    O ÓLEO NA ARMA (passado antes, com `alquimia.py oleo`): rende uns poucos golpes que ferem e seca com a luta.
    A PEDRA DE FEITIÇO (`Nome: usar pedra de seta em Rui`): entra na luta como um encanto solto (duas à mão), sai uma vez e se parte.
  FORA DA LUTA
    python3 alquimia.py oleo brasa|fera [ARMA] [cat=K]      passa o óleo na arma
    python3 encanto.py pedra FEITICO CATEGORIA [blocos=N]   grava as pedras de feitiço (a mesa de runas; o feitiço que você sabe): duas do grau 1, uma do 2 e do 3
    python3 oficio.py batiza ITEM|BEM "Nome"                dá nome à obra dele: a peça, a poção, o frasco ou a pedra que ele fez vira receita própria (batiza esquece "Nome": larga a receita)
    python3 oficio.py entrega [ITEM|BEM]                    entrega a encomenda com história que ele aceitou (encomendas.py)
    python3 bancada.py agora                                o que a matéria que ele leva já dá na bancada deste lugar, com a chance e a ordem exata: toda leva, toda pedra que ele sabe gravar, o amuleto, o foco, a arma da
                                                            mão dele, o escudo, o elmo e o gibão (as outras peças: `oficio.py pede`)
    python3 bancada.py larga ITEM                           desfaz o laço com uma peça (cabem duas por pessoa): a vaga abre, os pontos se perdem
  A ENTRADA: efeitos_entrada(E) põe as poções novas, os óleos, os frascos e as pedras nas lojas do mundo que já existe (sem prata nova).
"""
import copy, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_magia as TM
import tabelas_bancada as B
import ganchos as G      # (variedade)


def _L(): import luta; return luta
def _mg(): import magia; return magia
def sem_acento(t): return ' '.join(_mg()._sem_acento(str(t)).replace('-', ' ').replace('_', ' ').split())


# ---------- o bem dito pelo nome, e quantos ----------
def quantos(n, bem):
    """"2 doses de poção de cura Incomum", "1 pedra de seta Rara", "2 frascos de fogo Comuns": a poção e o óleo contam-se em doses, como na botica; o frasco e a pedra, um a um"""
    nm = _E().nome_bem(bem); ps = nm.split(); pl = lambda w: w[:-1] + 'ns' if w.endswith('m') else w + 's'
    if ps[0] not in ('frasco', 'pedra'): return f"{_E().tantos(n, 'dose')} de {nm}"
    return f'1 {nm}' if n == 1 else ' '.join([f'{n:g}', pl(ps[0])] + ps[1:-1] + [pl(ps[-1])])


def acha_bem(chaves, dito):
    """a chave que a palavra quer dizer, entre as que se dão (na ordem delas): "cura:1", "cura Incomum", "poção de cura", "pedra de seta", "frasco de fogo Raro"; o acento, o hífen e a maiúscula não contam. None: nenhuma"""
    from itens import FEM
    alvo = sem_acento(dito)
    for k in chaves:
        n, c = M.le_materia(k)
        if c is None: continue
        nomes = {n, M.POCOES.get(n) or n, M.POCAO_NOME.get(n) or n, B.PEDRAS.get(n) or n}
        if alvo in {sem_acento(x) for y in nomes for x in (y, f'{y}:{c}', f'{y} {T.CATS[c]}', f'{y} {FEM[c]}')}: return k
    return None


def acha_cat(w):
    """a palavra é uma categoria? ("Comum", "rara", "Épica")"""
    from itens import FEM
    return sem_acento(w) in {sem_acento(x) for x in tuple(T.CATS) + tuple(FEM)}


def junta_nome(pos, nomes):
    """(a linha de comando) ["pede", "poção", "de", "cura", "Comum"] → ["pede", "cura", "Comum"]: o nome da receita ou do feitiço numa palavra ou em várias, com ou sem acento, hífen e maiúscula.
    nomes: {a chave: o outro nome dela}. O que não se acha volta como veio (quem confere recusa, com a lista do que há)"""
    for k in range(len(pos), 1, -1):
        a = sem_acento(' '.join(pos[1:k])); a = a[3:] if a.startswith('de ') else a; q = next((n for n, y in nomes.items() if a in (sem_acento(n), sem_acento(y))), None)      # ("pedra de seta Comum": a ordem já é a palavra pedra)
        if q: return [pos[0], q] + list(pos[k:])
    return pos


def a_beber(E, pid, pos):
    """(alquimia.py beber) a poção como se fala, entre as que ele leva: "poção de cura Incomum", "folego", "elixir de sangue". O que ele não leva recusa aqui, com o que leva"""
    estado = _E(); p = E['gente'][pid]; ca = p.get('carga') or {}; quer = ' '.join(pos[1:]); a = sem_acento(quer); tem = [k for k in sorted(ca) if ca[k] > 0 and estado.e_pocao(k)]
    dita = [k for k in tem if acha_bem([k], quer)]; elix = {i: it for i, it in E['itens']['itens'].items() if it.get('tipo') == 'elixir' and it.get('dono') == pid}
    if not dita: dita = [i for i, it in elix.items() if a in (sem_acento(it['nome']), sem_acento(M.POCAO_NOME.get(it.get('pocao'))), sem_acento(it.get('pocao')))]
    if len(dita) == 1: return ['beber', dita[0]]
    if dita and dita[0] in ca: return ['beber', M.le_materia(dita[0])[0]]      # ("poção de cura", e leva a Comum e a Rara: a recusa da botica diz as categorias que ele leva)
    if dita: sys.exit(f'{p["nome"]} leva mais de um "{quer}": diga qual pelo número (' + ', '.join(f"{elix[i]['nome']}, {i}" for i in dita) + '). Nada mudou.')
    nb = None if dita else acha_bem([f'{k}:0' for k in {**B.OLEO, **B.FRASCO}], ' '.join(w for w in pos[1:] if not acha_cat(w)).partition(':')[0])      # (o que não se bebe se diz mesmo quando ele não leva)
    if nb: sys.exit(f"{M.POCAO_NOME[nb[:-2]]} não se bebe: " + (f'passa-se na arma (`alquimia.py oleo {nb[:-2]}`)' if nb[:-2] in B.OLEO else f'atira-se na luta (a ordem `atirar {nb[:-2]} em NOME`)') + '. Nada mudou.')
    if not dita and M.le_materia(pos[1])[0] not in M.POCOES and sem_acento(pos[1]) != 'remedio':
        leva = ', '.join([quantos(ca[k], k) for k in tem] + [it['nome'] + f' ({i})' for i, it in elix.items()])
        sys.exit(f'{p["nome"]} não leva "{quer}"' + (f' (leva: {leva})' if leva else ': não há poção nenhuma na carga') + '. Nada mudou.')
    return pos


# ---------- o que saiu da mão dele ----------
def saiu(p, bem): x = (p.get('marca') or {}).get('fez'); return x.get(bem, 0) if isinstance(x, dict) else 0


def saiu_ef(E, pid, bem, n):
    """marca.fez {bem: quantas doses, frascos e pedras saíram da bancada dele e ainda não foram entregues por encomenda}: é o que diz se a poção é obra dele (a encomenda e a receita própria pedem obra da
    mão, e a dose não traz nome de autor como a peça)"""
    x = (E['gente'][pid].get('marca') or {}).get('fez'); x = dict(x) if isinstance(x, dict) else {}; x[bem] = max(0, x.get(bem, 0) + n)
    return [['pessoa', pid, 'marca.fez', 'poe', {k: v for k, v in x.items() if v}]]


def saiu_da(E, pid, ef):
    """(a leva e a gravação) as doses e as pedras que este evento põe na carga de quem as fez entram na conta do que ele fez"""
    import estado
    x = (E['gente'][pid].get('marca') or {}).get('fez'); x = dict(x) if isinstance(x, dict) else {}; n = 0
    for y in ef:
        if len(y) == 5 and y[0] == 'pessoa' and y[1] == pid and str(y[2]).startswith('carga.') and y[3] == 'soma' and y[4] > 0:
            b = y[2][len('carga.'):]
            if estado.e_pocao(b) or M.le_materia(b)[0] in M.PEDRAS: x[b] = x.get(b, 0) + y[4]; n += 1
    return [['pessoa', pid, 'marca.fez', 'poe', x]] if n else []


# ---------- a poção nova, na luta ----------
def bebeu(S, a, n, c, quem):
    """o que faz a poção nova que `a` acabou de beber (o magia.bebe já gastou a dose e contou o corpo)"""
    L = _L()
    if n == 'fôlego':
        tinha = max(a['fol'], 0); a['fol'] = min(a['folmax'], tinha + B.FOLEGO[c]); fv, fm = L._fol_visto(a)
        L.diz(S, f"  {quem}: o ar volta (+{a['fol'] - tinha} de fôlego: {fv}/{fm})")
    elif n in B.PELE:
        mal = B.PELE[n]; m = dict(a.get('males') or {}); m[mal] = max(m.get(mal, 0), B.RESISTE[c]); a['males'] = m
        L.diz(S, f"  {quem}: {'o fogo fere' if mal == 'fogo' else 'o veneno pesa'} {round(100 * m[mal])}% menos até o fim da luta")
    elif n == 'coruja':
        if 'noturno' not in a['tracos']: a['tracos'] = list(a['tracos']) + ['noturno']
        L.diz(S, f"  {quem}: os olhos se abrem, e o escuro não pesa mais")


def o_gole(f, cab):
    """(magia.ordem) a poção da ordem de luta como se fala: "folego", "poção de fôlego", "cura Incomum" → o bem que ele leva; a ordem de sempre ("cura", "cura:1") passa como veio, e o que ele não leva também (quem confere recusa)"""
    MG = _mg(); n = cab[0].partition(':')[0] if cab else ''
    if len(cab) == 1 and (n in TM.NAO_SE_BEBE or MG.pocoes(f, n)): return cab
    b = acha_bem(sorted((k for k, q in (f.get('carga') or {}).items() if q > 0), key=lambda k: -(M.le_materia(k)[1] or 0)), ' '.join(cab)) if cab else None
    return [b] if b else cab


def o_encanto(es, cab):
    """(magia.ordem) a pedra de feitiço como se fala: "a pedra de seta", "pedra seta" → o nome dela, entre os encantos prontos [(índice, encanto)]; o resto passa como veio"""
    sem = lambda t: ' '.join(w for w in sem_acento(t).split() if w not in ('a', 'o', 'de', 'do', 'da', 'minha')); q = sem(' '.join(cab))
    nm = next((e['nome'] for _, e in es if e.get('solta') and q and q in sem(e['nome'])), None)
    return nm.split() if nm else cab


def a_vista(S, f, mal):
    """o fogo ou o veneno do outro lado que a mesa já viu: o corpo da fera, o feitiço que alguém canaliza, o que já saiu nesta luta. O que o mago sabe e ainda não lançou é do Mestre: a oferta da poção não o conta"""
    MG = _mg(); outros = [e for e in S['L'] if e['lado'] != f['lado'] and e['estado'] == 'pe']
    for e in outros:
        tr = e.get('tracos') or (); c = (e.get('canaliza') or {}).get('nome')
        if mal in (e.get('soltou') or ()): return True
        if mal == 'fogo' and ('ardente' in tr or (e.get('sopro') and str(e.get('bicho') or '').startswith('dragão')) or (c and MG.de_fogo(c))): return True
        if mal == 'veneno' and ('veneno' in tr or (c and TM.FEITICOS[c].get('veneno'))): return True
    return False


def vale_beber(S, f, n):
    """a poção nova serve de alguma coisa agora? (a mesa só mostra a que serve)"""
    if n == 'fôlego': return f['fol'] < f['folmax']
    if n == 'coruja': return 'escuro' in S['tempo'] and 'noturno' not in (f.get('tracos') or ())
    if n in B.PELE: return not (f.get('males') or {}).get(B.PELE[n], 0) and a_vista(S, f, B.PELE[n])
    return True


# ---------- o frasco de atirar ----------
def frascos(f):
    """[(tipo, categoria, bem, quantos)] dos frascos que ele leva, o melhor de cada tipo"""
    out = []
    for n in B.FRASCO:
        ps = _mg().pocoes(f, n)
        if ps: out.append((n, ps[0][0], ps[0][1], sum((f.get('carga') or {}).get(b, 0) for _, b in ps)))
    return out


def nome_frasco(n, c): return f"{B.FRASCO[n]} {T.CATS[c]}"


def le_ordem(S, f, cab, o):
    """`atirar fogo em Rui` · `atirar frasco de fogo casa 7`: conferida inteira antes de qualquer dado"""
    sa = _mg()._sem_acento; pal = [x for x in cab if sa(x) not in ('frasco', 'de', 'o', 'um', 'do')]; fr = frascos(f); leva = ', '.join(f'{n} ({q})' for n, _, _, q in fr) or 'nenhum frasco'
    n = next((k for k in B.FRASCO if pal and sa(k) == sa(pal[0].partition(':')[0])), None)
    if n is None or len(pal) != 1: sys.exit(f'atirar o quê? {f["nome"]} leva: {leva} (a ordem: atirar fogo em NOME, ou atirar fogo casa N)')
    if n not in [x[0] for x in fr]: sys.exit(f'{f["nome"]} não leva {B.FRASCO[n]} (leva: {leva})')
    if not o.get('alvo') and o.get('casa') is None: sys.exit(f'atirar {n} onde? (atirar {n} em NOME, ou atirar {n} casa N): pega todos da casa, os seus também')
    if o.get('alvo') == f['nome'] or (o.get('casa') is not None and o['casa'] == f['x']): sys.exit(f"{f['nome']} não atira o frasco aos próprios pés: diga outro alvo, ou outra casa ({f['nome']} está na {f['x']})")
    xs = [e['x'] for e in _L().de_pe(S)]
    if o.get('casa') is not None and not min(xs) - B.ATIRA['alc'] <= o['casa'] <= max(xs) + B.ATIRA['alc']: sys.exit(f"não há ninguém perto da casa {o['casa']}: a gente está " + (f'na casa {xs[0]}' if min(xs) == max(xs) else f'entre a casa {min(xs)} e a {max(xs)}') + f' ({f["nome"]}, na {f["x"]})')
    o['bem'] = n


def vai(S, f, o):
    """a ordem de atirar, na vez dele: ('atira', bem, casa) · anda até o alcance · ou acaba, com a frase"""
    MG = _mg(); L = _L(); n = o['bem']; ps = MG.pocoes(f, n)
    if not ps: MG._volta(S, f, f"{f['nome']} não tem mais {B.FRASCO[n]}"); return None
    if f.get('_atirou') == S['r']: return None               # um por turno: a outra ação é a da ordem de antes
    if o.get('alvo'):
        e = L.por_nome(S, o['alvo'])
        if e is None or e['estado'] != 'pe': MG._volta(S, f, f"o alvo de {f['nome']} ({o['alvo']}) não está mais de pé"); return None
        x = e['x']
    else: x = o['casa']
    if abs(x - f['x']) > B.ATIRA['alc']: return MG._vai(S, f, x)
    if x == f['x']: MG._volta(S, f, f"{f['nome']} não atira o frasco aos próprios pés"); return None
    return ('atira', ps[0][1], x, dict(ordem=True, alvo=e['nome'] if o.get('alvo') else None))


def atira(S, f, bem, x, alvo=None):
    """o frasco voa e quebra na casa x: pega quem está nela (amigo ou inimigo), até AREA_ALVOS. O dado é o do feitiço de área: 2d20 + a melhor mão dele (de arma ou de alquimia) + metade do bônus
    de Agilidade + o bônus da categoria do frasco, contra a Defesa sem escudo e sem arma; o dano divide pela guarda (o amuleto, ou 0,6 da armadura do tronco). O fumo não erra.
    Com mais gente na casa do que o vidro pega, o alvo dito (`em NOME`) está sempre entre eles, e os outros vão à sorte (pela ordem da ficha, seriam os do lado dele)"""
    MG = _mg(); L = _L(); n, _, c = bem.partition(':'); c = int(c); d = B.FRASCOS[n]
    f['carga'][bem] -= 1; gs = f.setdefault('gastou', {}); gs[bem] = gs.get(bem, 0) + 1; f['_atirou'] = S['r']; MG.conta(S, 'frascos')
    if n == 'fogo': f.setdefault('soltou', []).append('fogo')
    if f['carga'][bem] <= 0: f['carga'].pop(bem)
    al = [e for e in L.de_pe(S) if e['x'] == x and e is not f]; ha = len(al)
    if ha > TM.AREA_ALVOS: resto = [e for e in al if e['nome'] != alvo]; al = [e for e in al if e['nome'] == alvo]; al += [resto.pop(L.D.d(len(resto)) - 1) for _ in range(TM.AREA_ALVOS - len(al))]
    L.diz(S, f"  {f['nome']} atira {nome_frasco(n, c)} na casa {x}" + (f' (pega {TM.AREA_ALVOS} dos {ha} que estão ali)' if ha > TM.AREA_ALVOS else '' if al else ': quebra no chão, em ninguém'))
    at = f.get('atributos') or {}; mm = f.get('maestria', 0); mao = max([mm] if isinstance(mm, (int, float)) else [mm.get('alquimia', 0)] + [v for k, v in mm.items() if k in T.FAMILIAS])
    bon = mao + T.bonus_luta(at.get('Agilidade', 50)) / 2 + T.BON[c] + f.get('pena', 0) + MG.penas(S, f)
    for e in al:
        if f['estado'] != 'pe' or e['estado'] != 'pe': continue
        if n == 'fumo': e.setdefault('est', {})['cego'] = max((e.get('est') or {}).get('cego') or 0, d['cego'][c]); L.diz(S, f"    {e['nome']} não vê nada ({d['cego'][c]} turno{'s' if d['cego'][c] > 1 else ''})"); L._para(S, e, f"{e['nome']} está no fumo", so_controlado=True); continue
        j = MG.jogada(bon + MG.mira(S, f, e, True)); df = MG.defesa(S, f, e, True) + (TM.CALEJO * e.get('calejo', 0) if n == 'visgo' else 0)
        if j['total'] < df and not j['crit']: L.diz(S, f"    em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}, erra"); continue
        L.diz(S, f"    em {e['nome']}: {L._n(j['total'])} contra {L._n(df)}" + (', CRÍTICO' if j['crit'] else ''))
        if n == 'visgo':
            q = 1 if e.get('tam') in ('grande', 'enorme') or (e.get('bicho') and e.get('chefe')) else d['preso']; e['calejo'] = e.get('calejo', 0) + 1; s = e.setdefault('est', {}); s['preso'] = max(s.get('preso') or 0, q)
            L.diz(S, f"    {e['nome']} fica PRESO no visgo ({q} turno{'s' if q > 1 else ''})"); L._para(S, e, f"{e['nome']} está preso no visgo", so_controlado=True); continue
        g, _ = MG.guarda(S, e); vh = 2 if j['crit'] else 1; dano = int(L.rola(d['dado'], vh) * TM.K * T.MULT[c] / (g / vh))
        if n == 'ácido':
            tr = e['partes'].get('tronco')
            if tr and L.inteiro(S, tr['item']): L._gasta_armadura(S, e, tr['nome'], tr['item'], d['gasta'][c])
        if n == 'fogo' and e.get('males'): import unica_oficio; dano = unica_oficio.morde(e, 'fogo', dano)
        MG.fere(S, f, e, dano, j['crit'], 'frasco-' + ('fogo' if n == 'fogo' else 'ácido'), c, d.get('queima', False))
        if d.get('expoe') and e['estado'] == 'pe':          # (o prazo é o do efeito Expõe: soma uma vez por rodada, e a classe que aguenta o exposto o testa)
            L._prazo(S, e, 'exposto', d['expoe'])
            if e['exposto'] >= S['r']: L.diz(S, f"    o ácido deixa {e['nome']} exposto (+50% no dano que leva)")


def robo(S, f):
    """quem o jogador não comanda atira quando a casa tem inimigo e nenhum dos seus: o fogo e o ácido de saída; o visgo em quem ainda vem chegando; o fumo em quem atira, ou quando ele está mal"""
    L = _L(); at = f.get('atributos') or {}
    if f['fol'] < f['folmax'] / 3 and f.get('doses', 0) < T.doses_dia(at.get('Vigor', 50)):      # e bebe o fôlego quando está sem ar
        ps = _mg().pocoes(f, 'fôlego')
        if ps: return ('bebe', ps[0][1], None, {})
    if f['chao'] or f.get('canaliza'): return None
    fr = frascos(f)
    if not fr or f.get('_atirou') == S['r']: return None
    meus = L.de_pe(S, f['lado']); casas = {}
    for e in L.inimigos(S, f):
        if 0 < abs(e['x'] - f['x']) <= B.ATIRA['alc'] and not any(o['x'] == e['x'] for o in meus): casas.setdefault(e['x'], []).append(e)
    if not casas: return None
    x = max(casas, key=lambda x: (len(casas[x]), -abs(x - f['x']))); v = casas[x]; longe = abs(x - f['x']) >= 2
    for n, c, bem, _ in fr:
        if n == 'visgo' and not (longe and L.arma_de(S, f)['distancia'] and any(not L.arma_de(S, e)['distancia'] and not (e.get('est') or {}).get('preso') for e in v)): continue
        if n == 'fumo' and not (all(not (e.get('est') or {}).get('cego') for e in v) and (f['pv'] < f['pvmax'] * 0.6 or any(L.arma_de(S, e)['distancia'] for e in v) or len(v) >= 2)): continue
        return ('atira', bem, x, {})
    return None


# ---------- o óleo na arma ----------
def banho(it):
    """o que o óleo passado na arma leva à luta: {tipo, cat, n (os golpes que rende)}; None: é veneno, ou nada"""
    v = it.get('veneno')
    return dict(tipo=v['tipo'], cat=v['cat'], n=B.OLEO_GOLPES[v['cat']]) if isinstance(v, dict) and v.get('tipo') in B.OLEO else None


def _rende(w): b = w['banho']; return B.OLEO_ACIMA ** max(0, w['cat'] - b['cat'])


def oleo_pecas(e, w):
    """o óleo de fera: o dano a mais em bicho, no grupo PEÇAS da pilha"""
    b = w['banho']; return B.OLEO_FERA[b['cat']] * _rende(w) if b['tipo'] == 'fera' and b['n'] > 0 and _L().tipo_alvo(e) == 'bicho' else 0


def oleo_feriu(S, a, e, w, dano):
    """o golpe da arma untada feriu: a brasa abre o filete de fogo; cada golpe que rende gasta um do banho, e o banho seca com a luta"""
    L = _L(); b = w['banho']
    if b['n'] <= 0 or (b['tipo'] == 'fera' and L.tipo_alvo(e) != 'bicho'): return
    b['n'] -= 1; iid = (S['itens'].get(w['item']) or {}).get('id')
    if iid and iid not in a.setdefault('venenos_gastos', []): a['venenos_gastos'].append(iid)
    if b['tipo'] == 'brasa' and e['estado'] == 'pe':
        tinha = list(e['filetes']); L._filete(S, e, max(1, int(dano * B.OLEO_BRASA[0] * _rende(w))), B.OLEO_BRASA[1], 'fogo', soma=True); a.setdefault('soltou', []).append('fogo')
        novo = next((x for x in e['filetes'] if not any(x is y for y in tinha)), None)      # (o _filete já desconta a pele de cinza, e em quem o fogo não pega não abre nada: a mesa diz o que ficou)
        if novo: L.diz(S, f"    o óleo de brasa pega em {e['nome']} ({novo[0]} por rodada)")
    if b['n'] == 0: L.diz(S, f"    o {B.OLEO[b['tipo']]} na arma de {a['nome']} acabou")


# ---------- a pedra de feitiço ----------
def pedras_de(p):
    """as pedras que vão à mão na luta: [(bem, feitiço, categoria)], as melhores primeiro, até PEDRA_LUTA"""
    out = []
    for b, q in (p.get('carga') or {}).items():
        n, c = M.le_materia(b)
        if n in B.PEDRAS and c is not None and isinstance(q, (int, float)) and q > 0: out += [(b, B.PEDRAS[n], c)] * int(q)
    vistos = sorted(out, key=lambda x: (-x[2], x[0]))        # uma de cada, antes de repetir
    uma = list(dict.fromkeys(vistos)); resto = list(vistos)
    for x in uma: resto.remove(x)
    return (uma + resto)[:B.PEDRA_LUTA]


def pedras_ficha(p):
    """as pedras como encantos soltos da ficha (o pessoas._magia_ficha as junta aos das peças)"""
    out = []
    for b, k, c in p.get('pedras') or []:
        nm = f"pedra de {T.nome_feitico(k)} {('Comum', 'Incomum', 'Rara')[c]}"
        out.append(dict(item=dict(nome=nm, cat=c, dur=[1, 1], tipo='pedra', efeitos=[]), idx=0, feitico=k, grau=B.PEDRA_GRAU[c], cat=c, carregado=True, dorme=False, nome=nm, solta=b))
    return out


def pedra_foi(S, f, e):
    """a pedra solta o feitiço e se parte: sai da carga (o ato.luta_fecha a tira do estado)"""
    g = f.setdefault('gastou', {}); g[e['solta']] = g.get(e['solta'], 0) + 1; _mg().conta(S, 'pedras'); _L().diz(S, f"    a {e['nome']} se parte na mão de {f['nome']}")


def leva(E, p, d, m, t):
    """(estado.lutador) o que a bancada nova leva do mundo à luta: as pedras de feitiço à mão; a pele e os olhos de quem bebeu antes (marca.bebeu: {poção: {cat, ate}}, até o bloco que marca)"""
    ps = pedras_de(p)
    if ps: d['pedras'] = ps
    if m.get('prato'):                                      # (o prato do dia) o assado dá fôlego, o bucho segura o veneno
        import cozinha
        if cozinha.vale(E, p, 'folego'): d['fol_menos'] = d.get('fol_menos', 0) - cozinha.vale(E, p, 'folego')
        if cozinha.vale(E, p, 'veneno'): d.setdefault('males_p', {})['veneno'] = cozinha.vale(E, p, 'veneno')
    for n, r in (m.get('bebeu') or {}).items():
        if not isinstance(r, dict) or r.get('ate', 0) <= t: continue
        if n in B.PELE: d.setdefault('males_p', {})[B.PELE[n]] = max((d.get('males_p') or {}).get(B.PELE[n], 0), B.RESISTE[r['cat']])
        elif n == 'coruja' and 'noturno' not in d.get('tracos', []): d['tracos'] = list(d.get('tracos') or []) + ['noturno']


# ====================================================================== FORA DA LUTA
def _E(): import estado; return estado


def o_oleo(E, pid, dito):
    """(alquimia.py oleo) a ordem como se fala: "brasa", "brasa:1", "óleo de brasa Comum", "de fera na espada", "brasa i0007", "brasa em Dente do Brejo" → (o óleo, a arma, a categoria)"""
    from itens import FEM
    sem = lambda t: [w for w in sem_acento(t).split() if w not in ('oleo', 'de', 'do', 'da', 'na', 'no', 'em', 'a', 'o')]; cat = None; resto = []
    for x in dito:
        w = sem(x)
        if not w: continue
        c = next((i for i, k in enumerate(T.CATS) if w in ([sem_acento(k)], [sem_acento(FEM[i])])), None)
        if c is not None and cat is None: cat = c
        else: resto.append(x)
    tipo = resto[0] if resto else None; quer = ' '.join(resto[1:])
    if tipo and ':' in tipo: tipo, _, c = tipo.partition(':'); cat = int(c) if c.isdigit() else cat
    if tipo and len(sem(tipo)) == 1: tipo = sem(tipo)[0]     # ("óleo de brasa" entre aspas)
    dele = sorted(((not it.get('uso'), i, it) for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('tipo') == 'arma'), key=lambda z: z[:2])
    return tipo, (quer if quer in E['itens']['itens'] else next((i for _, i, it in dele if sem(quer) in (sem(it['nome']), sem(it.get('familia') or ''))), quer)) if quer else None, cat


def passa_oleo(E, pid, tipo, arma=None, cat=None):
    """passa uma dose de óleo na arma: leva UM banho só (o óleo tira o veneno, e o veneno tira o óleo); seca em um dia ou com os golpes que rende"""
    from itens import FEM
    estado = _E(); tipo = next((k for k in B.OLEO if tipo and _mg()._sem_acento(k) == _mg()._sem_acento(str(tipo).partition(':')[0])), None) or sys.exit(f"diga o óleo: {', '.join(B.OLEO)} (`alquimia.py oleo brasa`)")
    p = E['gente'].get(pid) or sys.exit(f'não há a pessoa "{pid}"')
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não age: {estado.morte_diz(E, p)}")
    estado.sem_luta(E); estado.em_cena(E, pid); L = E['itens']['itens']
    iid = arma or (estado.pecas(E, pid)['arma'] or {}).get('id') or sys.exit(f"{p['nome']} não tem arma na mão: diga qual (`alquimia.py oleo {tipo} ITEM`)")
    it = L.get(iid) or sys.exit(f'não há o item "{iid}" no Livro de Itens')
    if it.get('dono') != pid or it.get('tipo') != 'arma': sys.exit(f"{it['nome']} não é uma arma de {p['nome']}")
    if it['dur'][0] <= 0: sys.exit(f"{it['nome']} está quebrada")
    ds = sorted((M.le_materia(k)[1], k) for k, q in (p.get('carga') or {}).items() if q > 0 and M.le_materia(k)[0] == tipo and estado.e_pocao(k))
    if cat is not None: from oficio import cat_i; cat = cat_i(cat); ds = [x for x in ds if x[0] == cat]
    if not ds: sys.exit(f"{p['nome']} não leva {B.OLEO[tipo]}" + (f' {T.CATS[cat]}' if cat is not None else '') + '. Nada mudou.')
    c, chave = ds[-1]; tirou = it.get('veneno')
    if isinstance(tirou, dict) and tirou.get('tipo') == tipo and tirou.get('cat', -1) >= c and tirou.get('ate', 0) >= estado.agora(E) + M.VENENO_DURA: sys.exit(f"{it['nome']} acabou de levar {B.OLEO[tipo]}: outro banho igual não acrescenta nada. Nada mudou.")
    estado.aplica(E, 'beber', [['pessoa', pid, 'carga.' + chave, 'soma', -1], ['item', iid, 'veneno', 'poe', dict(cat=c, ate=estado.agora(E) + M.VENENO_DURA, tipo=tipo)]], onde=estado.onde(E, pid), quem=[pid],
                  texto=f"{p['nome']} passa {B.OLEO[tipo]} em {it['nome']}")
    faz = f"os primeiros {B.OLEO_GOLPES[c]} golpes que ferirem pegam fogo ({round(100 * B.OLEO_BRASA[0])}% do golpe por rodada, {B.OLEO_BRASA[1]} rodadas)" if tipo == 'brasa' else f"os primeiros {B.OLEO_GOLPES[c]} golpes em bicho ferem {round(100 * B.OLEO_FERA[c])}% a mais"
    return (f"{p['nome']} passa uma dose de {estado.nome_bem(chave)} em {it['nome']}: na próxima luta, {faz}. Seca em um dia." + (f" A dose é {FEM[c]} e a arma {FEM[it['cat']]}: rende um terço por degrau." if it['cat'] > c else '')
            + (f" O banho de antes ({'o veneno' if not tirou.get('tipo') else B.OLEO[tirou['tipo']]}) saiu." if isinstance(tirou, dict) else ''))


def ja_bebeu(E, q, n, cat, nome):
    """(alquimia.beber, antes de gastar) a poção de antes da luta que não acrescenta nada se recusa: a mais fraca por cima da mais forte, e a mesma dose outra vez no mesmo bloco"""
    estado = _E(); r = ((E['gente'][q].get('marca') or {}).get('bebeu') or {}).get(n); t = estado.agora(E); nm = E['gente'][q]['nome']
    if not isinstance(r, dict) or r.get('ate', 0) <= t: return
    if n in B.PELE and r['cat'] > cat: sys.exit(f"{nm} ainda tem no corpo a {M.POCAO_NOME[n]} de antes, mais forte: {nome} tomaria o lugar dela. Nada mudou.")
    if r['ate'] >= t + B.ANTES_DURA and (r['cat'] >= cat or n not in B.PELE): sys.exit(f"{nm} acabou de beber {M.POCAO_NOME[n]}: outra agora não faria nada. Nada mudou.")


def bebeu_fora(E, q, n, cat, ef, quem_bebe, nome):
    """a poção nova bebida antes da luta: a pele e os olhos valem por ANTES_DURA blocos (estado.lutador os leva); o fôlego só serve na luta"""
    estado = _E(); ate = estado.agora(E) + B.ANTES_DURA; m = {k: v for k, v in ((E['gente'][q].get('marca') or {}).get('bebeu') or {}).items() if isinstance(v, dict) and v.get('ate', 0) > estado.agora(E) and k != n}
    ef.append(['pessoa', q, 'marca.bebeu', 'poe', {**m, n: dict(cat=cat, ate=ate)}])
    faz = {'cinza': f'o fogo fere {round(100 * B.RESISTE[cat])}% menos', 'sapo': f'o veneno pesa {round(100 * B.RESISTE[cat])}% menos', 'coruja': 'enxerga no escuro (o escuro não pesa na luta)'}[n]
    return f"{quem_bebe} {nome}: por {B.ANTES_DURA} blocos, {faz}"


def sangue_pode(E, q, cat, at, nome, de=None):
    """(alquimia.beber, antes de gastar e de rolar) o atributo que o elixir de sangue alimenta, já conferido. Quem não o disse ouve a conta do Vigor antes do gole: a mesma que o dado vai pedir"""
    import atributos, corpo, tabelas_atributos as TA
    estado = _E(); p = E['gente'][q]; ja = (p.get('marca') or {}).get('sangue') or []; dito = next((a for a in atributos.ATRS if sem_acento(a) == sem_acento(at or '')), None)
    if cat in ja: sys.exit(f"{p['nome']} já teve o seu elixir de sangue {T.CATS[cat]}: o corpo só o aceita uma vez na vida. Nada mudou.")
    if not all(a in p['atributos'] for a in atributos.ATRS): sys.exit(f"o {nome} não acha o que alimentar em {p['nome']}. Nada mudou.")
    n = estado.hoje(E, p, 'doses')                          # o corpo cheio poria o elixir para fora inteiro (o dado do enjoo): e esperar um dia não custa nada
    if n >= T.doses_dia(p['atributos']['Vigor']) + __import__('unica_gente').doses(E, de or q, q): sys.exit(f"{p['nome']} já bebeu {estado.tantos(n, 'poção', 'poções')} hoje, o que o corpo aguenta num dia: poria para fora o {nome} inteiro. Amanhã ele entra. Nada mudou.")
    if not dito:
        v = p['atributos']['Vigor']; c = T.chance_teste(B.SANGUE_CD[cat] - T.bonus(v) - corpo.pena(p, estado.agora(E)), v)
        sys.exit((f'"{at}" não é um atributo. ' if at else '') + f"Diga o atributo que ele alimenta: `alquimia.py beber ID atributo=Força` ({', '.join(atributos.ATRS)}). O corpo de {p['nome']} aceita o gole inteiro em {c:.0%} (Vigor contra "
                 f"{B.SANGUE_CD[cat]}); se recusar, entra a metade do treino, e vêm {B.SANGUE_RECUSA[0]} de cansaço e a perda de {B.SANGUE_RECUSA[1]:.0%} do PV. Nada mudou.")
    if p['atributos'][dito] >= TA.TETO_USO: sys.exit(f"{dito} de {p['nome']} já está em {p['atributos'][dito]}: o treino não passa de {TA.TETO_USO}. Nada mudou.")
    return dito


def bebe_sangue(E, q, cat, at, ef, quem_bebe, nome):
    """O ELIXIR DE SANGUE: o treino de meses num gole, num atributo que quem bebe escolhe; um de cada categoria na vida. O corpo que recusa (Vigor) fica com a metade, e paga em febre"""
    import atributos, teste
    estado = _E(); at = sangue_pode(E, q, cat, at, nome); p = E['gente'][q]; ja = (p.get('marca') or {}).get('sangue') or []
    r = teste.rola(E, f'aguentar o {nome}', 'Vigor', B.SANGUE_CD[cat], quem=q); n = B.SANGUE[cat] if r['passou'] else B.SANGUE[cat] // 2; v0 = p['atributos'][at]
    ef += atributos.treina(E, q, {at: n}, ja=ef, forca=True) + [['pessoa', q, 'marca.sangue', 'poe', sorted(set(ja + [cat]))]]; sobe = sum(x[4] for x in ef if x[2] == f'atributos.{at}' and x[3] == 'uso')
    if not r['passou']: ef += [['pessoa', q, 'cansaco', 'soma', B.SANGUE_RECUSA[0]], ['pessoa', q, 'pv', 'soma', -min(max(0, p['pv'] - 1), int(estado.pv_max(p) * B.SANGUE_RECUSA[1]))]]
    return teste.diz(E, r) + f"\n{quem_bebe} {nome}: {at} {v0} → {v0 + sobe}" + ('' if r['passou'] else '. O corpo RECUSA: entrou a metade, e a febre toma conta')


# ---------- o fogo: brando ou alto ----------
def blocos_fogo(n, fogo):
    import math
    if fogo in (None, ''): return n
    if fogo not in B.FOGO: sys.exit(f'fogo= pede brando (metade a mais dos blocos, +{B.FOGO["brando"][1]} no teste) ou alto (um terço a menos, {B.FOGO["alto"][1]})'.replace(' -', ' −'))
    v = B.FOGO[fogo][0]; m = math.ceil(n * v - 1e-9) if v > 1 else math.floor(n * v + 1e-9)
    if m < 1 or m == n: sys.exit(f'com {n} bloco só, o fogo {fogo} não muda nada. Nada mudou.')
    return m


def fogo_fora(op, forja=False):
    """(oficio.main, encanto.main) o fogo dito numa obra que não o tem é recusado antes de a matéria entrar: opção calada é promessa quebrada"""
    if op.get('fogo'): sys.exit('o fogo brando ou alto é da leva (`alquimia.py fazer ... fogo=brando`) e da pedra de feitiço (`encanto.py pedra ... fogo=brando`)' + ('; na forja e no couro, quem muda a obra é o quarto dado e o capricho (`oficio.py pede` mostra os dois)' if forja else '; nesta obra ele não muda nada') + '. Nada mudou.')


def fogo_na_conta(k, fogo):
    if fogo in B.FOGO:
        import oficio
        n = B.FOGO[fogo][1]; k['mais'] += n; k['soma'] += n; k['fogo'] = n; k['acerta'], k['pouco'], k['perde'] = oficio.chances(k['soma'], k['contra'], folga=k.get('folga', 0))
    return k


def diz_fogos(k, n):
    """a linha da escolha, na hora de pedir: o que cada fogo custa e dá hoje"""
    import oficio; out = []
    for f, (v, m) in B.FOGO.items():
        try: b = blocos_fogo(n, f)
        except SystemExit: continue
        out.append(f"fogo={f}: {_E().tantos(b, 'bloco')}, acerta {oficio.chances(k['soma'] + m, k['contra'], folga=k.get('folga', 0))[0]:.0%}")
    return 'Ou, na hora de abrir, ' + ' · '.join(out) if out else ''


# ---------- a pedra de feitiço: a gravação ----------
def _pedra(f, c): return M.materia(f'pedra de {f}', c)
def num_(p, b): return _E().num((p.get('carga') or {}).get(b, 0))


def pedra_pede(E, pid, f, cat, com=None):
    """confere tudo antes de qualquer coisa mudar: (feitiço, categoria, quem sabe, matéria, blocos)"""
    import oficio, encanto, tabelas_oficio as O
    from itens import FEM
    c = oficio.cat_i(cat)
    if f not in T.FEITICOS: sys.exit(f'feitiço desconhecido: "{f}" (os que se guardam em pedra: {", ".join(B.PEDRA_DE)})')
    if f not in B.PEDRA_DE: sys.exit(f"{T.nome_feitico(f)} não se guarda em pedra (os que se guardam: {', '.join(B.PEDRA_DE)}). A cura e o campo ficam com quem os sabe, e com a poção")
    if not B.PEDRA_DE[f] <= c <= M.POCAO_ATE: sys.exit(f"a pedra de {f} " + (f"vai da {FEM[B.PEDRA_DE[f]]} à {FEM[M.POCAO_ATE]}" if B.PEDRA_DE[f] < M.POCAO_ATE else f"só existe na {FEM[M.POCAO_ATE]}") + f" (veio {FEM[c]}). Nada mudou.")
    p = oficio._vivo(E, pid)
    if oficio.banca(E, p['lugar'], 'encanto') is None: sys.exit(f"{E['lugares'][p['lugar']]['nome']} não tem mesa de runas: não se grava aqui")
    s = encanto._quem_sabe(E, pid, f, com)
    return c, s, *__import__('unica_gente').grava_menos(E, pid, f, {M.materia(k, c): n for k, n in B.PEDRA_MATERIA.items()}, O.blocos(c))      # (a equipe, o jogador de ofício) a Pedra que Lembra do Riscador vale também na pedra: é a mesma gravação


def pedra_convida(p):
    """(encanto.ver) quem sabe um feitiço que se guarda em pedra lê aqui que ela existe, com a ordem pronta"""
    f = next((k for k in B.PEDRA_DE if k in (p.get('feiticos') or [])), None); return f", ou solto, em pedra que qualquer um usa (`encanto.py pedra {f} {T.CATS[B.PEDRA_DE[f]]} conta` diz a essência e a chance)" if f else ''


def grava_pedra(E, pid, f, cat, com=None, blocos=None, so_conta=False, fogo=None):
    """abre a gravação de pedras de feitiço: a mesa de runas, um feitiço que se sabe (ou com quem o sabe ali), a essência; sai pelo teste da gravação"""
    import oficio
    estado = _E(); c, s, mat, pede = pedra_pede(E, pid, f, cat, com); p = oficio._vivo(E, pid); lid = p['lugar']; k = fogo_na_conta(soma_receita(p, oficio.conta(E, pid, c, 'encanto', lid), 'pedra', f), fogo); base = pede; pede = blocos_fogo(pede, fogo); n = B.PEDRA_RENDE[max(1, T.FEITICOS[f]['grau'])]
    import catalogo; catalogo.folga_na_conta(p, k, 'traco_fiel')      # (a equipe, catálogo) o Traço Fiel já na chance da pedra
    nm = lambda q: ', '.join(f"{v} de {estado.nome_bem(x)}" for x, v in q.items()); nome = f"a gravação de {quantos(n, _pedra(f, c))}"
    reg = dict(quem=pid, lugar=lid, tipo='pedra', oficio='encanto', feitico=f, cat=c, sabe=s, blocos=0, pede=pede, materia=mat, nucleo=None, nome=nome, **({'fogo': fogo} if fogo else {}))      # (variedade) subiu para cá: a conta também a mostra
    if so_conta: return dict(texto=f"{nome}: {estado.tantos(pede, 'bloco pesado', 'blocos pesados')} na mesa de runas; a essência: {', '.join(f'{v} de {estado.nome_bem(x)} (você tem {num_(p, x)})' for x, v in mat.items())}; " + oficio.diz_conta(k, pouco='sai uma categoria abaixo' if c > B.PEDRA_DE[f] else 'sai rachada, e se perde', banca='runas') + ('' if fogo else '\n' + diz_fogos(k, base)) + ''.join('\n' + x for x in oficio._nao_abre(E, pid, dict(reg, previa=True)) + G.junta('obra.mostra', E, pid, dict(reg, previa=True))))      # (variedade)
    ca = p.get('carga', {}); falta = {x: v - ca.get(x, 0) for x, v in mat.items() if ca.get(x, 0) < v}
    if falta: sys.exit(f"falta essência para {nome}: {nm(falta)}")
    if nao := G.primeiro('obra.recusa', E, pid, reg): sys.exit(nao)      # (variedade) antes de a essência sair da carga
    estado.aplica(E, 'encantar', [['pessoa', pid, 'carga.' + x, 'soma', -v] for x, v in mat.items()] + [['obra', 'abre', reg]], onde=lid, quem=[pid], texto=f"{p['nome']} abre {nome}")
    R = oficio.continua(E, pid, f"o{E['itens']['oseq']:04d}", blocos); R['texto'] = f"Obra o{E['itens']['oseq']:04d} aberta: {nome}. Entrou a essência: {nm(mat)}.\n" + R['texto']
    return R


def remata_pedra(E, o):
    """os blocos fecharam: o teste da gravação. Passou: as pedras. Por pouco: uma categoria abaixo (se o feitiço cabe nela). Senão, a essência some."""
    import oficio, teste, talento, nivel, tabelas_oficio as O
    estado = _E(); oid = o['id']; pid = o['quem']; p = E['gente'][pid]; c = o['cat']; f = o['feitico']; lid = o['lugar']; k = oficio.conta(E, pid, c, 'encanto', lid)
    fogo_na_conta(soma_receita(p, k, 'pedra', f), o.get('fogo'))
    r = teste.rola(E, o['nome'], 'Afinidade', k['contra'], mais=k['mais'], quem=pid, **oficio._bonus_lei(p, k), **({'dom': k['oculto']} if k['oculto'] else {}))
    margem = r['total'] - r['contra']; oficio._faixa_do_dom(r, k, margem); n = B.PEDRA_RENDE[max(1, T.FEITICOS[f]['grau'])]; ef = []; fr = ''
    sai = c if margem >= 0 else c - 1 if margem > -O.POR_POUCO and c - 1 >= B.PEDRA_DE[f] else None; ct = f"{teste.total_visto(r)} contra {r['contra']}"
    import catalogo; tf = catalogo.traco(p, margem); sai = c if tf else sai      # (a equipe, catálogo) o Traço Fiel: a gravação que errou por pouco sai inteira
    sai, sal_, sal_d = __import__('elementos').salga(E, pid, lid, sai, B.PEDRA_DE[f]); ef += sal_; tf = tf and not sal_d      # (variedade) o chão de sal
    if sai is None: txt = f"{o['nome']} falha ({ct}): a pedra racha na mesa e some a essência"
    else:
        ef.append(['pessoa', pid, 'carga.' + _pedra(f, sai), 'soma', n]); txt = f"{p['nome']} {'acerta' if margem >= 0 else 'erra por pouco'} {o['nome']} ({ct}): {quantos(n, _pedra(f, sai))}"
        for g, quer in sorted(O.FEITO_OBRA.items()):
            if sai >= quer and (p.get('marca') or {}).get('feito_encanto', 0) < g: ef.append(['pessoa', pid, 'marca.feito_encanto', 'poe', g])
        xp = nivel.feito(E, pid, [nivel.nivel_obra(sai, primeira=nivel.primeira_obra(p, sai))], 'encanto', 'a gravação', ja=ef); ef += xp; fr = nivel.frase(E, pid, xp)
        if nivel.primeira_obra(p, sai): ef.append(['pessoa', pid, 'marca.primeiras', 'poe', sorted(set(((p.get('marca') or {}).get('primeiras') or []) + [sai]))])
        rf = receita_feita(E, pid, 'pedra', f, ja=ef); ef += rf; ef += saiu_da(E, pid, ef); txt += receita_diz(E, pid, rf)
    txt += sal_d      # (variedade)
    if tf: txt += catalogo.traco_diz(margem, 'sai da categoria certa')      # (a equipe, catálogo) 
    ef.append(['obra', oid, 'fecha'])
    if talento.decidiu(r): ef += talento.mostra(E, pid)
    estado.aplica(E, 'encantar', ef, onde=lid, quem=[pid], texto=txt); gr = oficio.sobe(E, pid, 'encanto')
    catalogo.gravou(E, pid, r, sai == c)      # (a equipe, catálogo) a marca do Traço Fiel
    out = oficio._cola(teste.diz(E, r) + '\n' + txt[0].upper() + txt[1:] + '.', oficio._diz_dom(E, pid, r), gr) + (f'\n{fr}' if fr else '')
    return dict(obra=oid, fim='acertou' if margem >= 0 or tf else 'abaixo' if sai is not None else 'perdeu', item=None, rolagem=r, texto=out)


# ====================================================================== A PEÇA QUE CRESCE
def laco(p, iid): x = ((p.get('marca') or {}).get('laco') or {}).get(iid); return x if isinstance(x, dict) else None
def laco_grau(p, iid): return (laco(p, iid) or {}).get('grau', 0)


def volta(E, S, f, pid, ja=()):
    """(ato.luta_fecha) O LAÇO: a peça usada numa luta de verdade pelo dono ganha pontos pela dureza dela; o grau que chega vale na hora:
      1. CONHECE A MÃO: assenta em quem a usa como se fosse sob medida (pede 10 a menos do atributo, e o que o LACO_ASSENTA diz de cada peça), e aceita nome (`oficio.py batiza ITEM "Nome"`). Isto é da pessoa,
         e não da peça (estado.lutador, pessoas._assenta): ela não fica cortada para um corpo só, e a outra pessoa, e na loja, serve e vale o mesmo que antes
      2. TEM VONTADE PRÓPRIA: mais um efeito por escolher, uma casa acima do teto dela (`oficio.py efeito ITEM`)
      3. CRESCE COM O DONO: aceita o REFORÇO (`oficio.py forjar ... reforca=ITEM`): sobe de categoria guardando nome, história e efeitos, pagando a obra nova
    A luta fácil não conta; quem fugiu, rendeu-se ou morreu não conta; outro dono recomeça do zero (o laço é da pessoa com a peça); a peça que quebrou nesta luta não ganha."""
    if not S.get('mundo') or f['estado'] not in ('pe', 'caido'): return []
    estado = _E(); p = E['gente'][pid]; d = (S.get('dureza') or {}).get(f['lado'], 1); pts = B.LACO_PONTOS.get(d, 0); venceu = S.get('fim') == f['lado'] and f['estado'] == 'pe'
    if not pts: return []
    usadas = set(S.get('usadas') or []); vestidas = {pc.get('item') for pc in list((f.get('partes') or {}).values()) + [f.get('escudo')] if isinstance(pc, dict)}      # a arma conta se bateu; o que se veste, se esteve na luta
    ids = {(S['itens'].get(k) or {}).get('id') or k for k in usadas | vestidas}
    m = {k: v for k, v in ((p.get('marca') or {}).get('laco') or {}).items() if (E['itens']['itens'].get(k) or {}).get('dono') == pid}; novo = {k: dict(v) for k, v in m.items()}; ef = []
    largou = (p.get('marca') or {}).get('laco_largou') or []      # (a que ele largou espera a vez: a vaga é da que ele ainda não largou)
    for iid in sorted((x for x in ids if x in E['itens']['itens']), key=lambda x: (x not in novo, x in largou, ('arma', 'foco', 'armadura', 'escudo').index(E['itens']['itens'][x]['tipo']) if E['itens']['itens'][x]['tipo'] in B.LACO_TIPOS else 9, x)):
        it = E['itens']['itens'].get(iid)
        if not it or it.get('dono') != pid or not it.get('uso') or it['tipo'] not in B.LACO_TIPOS: continue
        fica = next((x['dur'][0] for x in S['itens'].values() if x.get('id') == iid), it['dur'][0])
        if fica <= 0: continue
        if iid not in novo and len(novo) >= B.LACO_PEGA: continue
        x = novo.setdefault(iid, dict(n=0, grau=0, forte=0)); x['n'] += pts; x['forte'] = max(x['forte'], d if venceu else 0); g = x['grau']
        while g < 3 and x['n'] >= B.LACO[g] and x['forte'] >= B.LACO_VENCE[g]:
            g += 1; da = _laco_da(E, pid, it, g, ef); ef += da; sm = it.get('sob_medida') or {}; dele = sm.get('dono') == p['nome']      # (a que a oficina já cortou para esta pessoa, e no topo, não assenta mais do que já assenta)
            veio = any(y[2] == 'efeitos_livres' for y in da) if g == 2 else not (g == 1 and dele and sm.get('grau', 1) >= T.SOB_MEDIDA_GRAUS[1])
            S.setdefault('hab_mesa', []).append((pid, f"{it['nome']} {B.LACO_NOME[g]} ({x['n']} pontos de luta de verdade): " + ('o que esse grau dá, a peça já tinha' if not veio else 'pede 10 a menos do atributo' + ('' if dele else f" e {B.LACO_ASSENTA[it['tipo']]}") + ', só com você' + (f'; dê-lhe um nome (`oficio.py batiza {iid} "Nome"`)' if it['nome'] == _padrao(it) else '') if g == 1 else
                                                 f'mais um efeito por escolher (`oficio.py efeito {iid}`)' if g == 2 else f'aceita o REFORÇO: volta à bigorna e sobe de categoria guardando o nome e os efeitos (`oficio.py forjar ... reforca={iid}`)')))
        x['grau'] = g
    fora = [k for k in largou if k not in novo]             # (a que voltou à mão, por não haver outra, deixa de ser largada)
    return ([['pessoa', pid, 'marca.laco', 'poe', novo]] if novo != m else []) + ([['pessoa', pid, 'marca.laco_largou', 'poe', fora]] if fora != largou else []) + ef


def _laco_da(E, pid, it, g, ja=()):
    """o que o grau novo do laço muda na peça"""
    iid = it['id']; dia = E['relogio']['dia']; p = E['gente'][pid]; diz = f"{B.LACO_NOME[g]}, de {p['nome']}"; h = ['item', iid, 'historia', 'junta', f'Dia {dia}: {diz}']
    if g < 3 and any(str(y).endswith(diz) for y in it.get('historia') or []): return []      # o laço que se largou e se refez com a mesma pessoa não dá outra vez o efeito que já deu
    if g == 2:
        import tabelas_oficio as O
        te = it.get('teto_efeitos') or O.efeitos_max(it['cat'])
        return ([['item', iid, 'teto_efeitos', 'poe', te + 1], ['item', iid, 'efeitos_livres', 'soma', 1]] if te < O.efeitos_max(it['cat']) + 2 else []) + [h]
    return [h]


def reforca_ok(E, pid, rv):
    """a peça de luta aceita o reforço? (o laço no grau 3 com quem forja, ou com quem a trouxe)"""
    return rv['tipo'] in B.LACO_TIPOS and laco_grau(E['gente'][rv['dono']], rv['id']) >= 3


def reforca_mesma(rv, peca):
    """a obra é da MESMA peça? (a família da arma e a forma do foco o oficio.forjar já confere; a armadura, pelo material e pelo que cobre: o capuz não vira cota)"""
    return rv['tipo'] != 'armadura' or (rv.get('material') == peca.get('material') and set(rv.get('cobre') or []) == set(peca.get('cobre') or []))


def _padrao(x):
    """o nome que a peça tem quando ninguém lhe deu nome (espada Comum)"""
    import oficio
    return oficio.molde(x['tipo'], x['cat'], familia=x.get('familia'), material=x.get('material'), cobre=x.get('cobre'), forma=x.get('forma') if x['tipo'] == 'foco' else None, talhe=x.get('talhe'))['nome']


def cresceu(E, pid, velho, it, o=None):
    """(oficio._remata_valor; reforca_foco) o reforço da peça de luta pegou: o que era dela fica (o sob medida, os encantos e as marcas deles, a casa a mais, o efeito que ainda faltava escolher; quem
    não tinha nome próprio troca só a categoria do nome), e o laço passa para a peça nova no grau 2: para subir outra vez, é preciso lutar outra vez"""
    import tabelas_oficio as O
    for k in ('sob_medida', 'encantos', 'unicas', 'sinete', 'maldita', 'talhe', 'tecnica', 'legado'):
        if velho.get(k) and not it.get(k): it[k] = copy.deepcopy(velho[k])
    if velho['nome'] == _padrao(velho): it['nome'] = _padrao(it)
    te = lambda x: x['teto_efeitos'] if isinstance(x.get('teto_efeitos'), int) else O.efeitos_max(x['cat']); base = O.efeitos_max(it['cat'])
    n = sum(1 for e in it['efeitos'] if not str(e.get('chave')).startswith('lenda_') and not e.get('runa'))
    it['teto_efeitos'] = min(base + 2, max(te(it), base + max(0, te(velho) - O.efeitos_max(velho['cat'])), n))
    livres = min((it.get('efeitos_livres') or 0) + (velho.get('efeitos_livres') or 0), max(0, it['teto_efeitos'] - n))
    if livres: it['efeitos_livres'] = livres
    m = {k: v for k, v in ((E['gente'][pid].get('marca') or {}).get('laco') or {}).items() if k != velho['id']}
    novo_ = f"i{E['itens']['seq'] + 1:04d}"; fa_ef = []
    if G.vale(E):      # (variedade) o reforço é a mesma peça: o que veio de nascença fica, e o que o mundo guarda dela passa ao id novo
        import forja_alta
        fa_ef = forja_alta.segue(E, o, velho, it)      # (variedade)
    return fa_ef + [['pessoa', pid, 'marca.laco', 'poe', {**m, novo_: dict(n=B.LACO[1], grau=2, forte=0)}]]


def no_lugar(E, velho):
    """depois de a peça velha sumir: a reforçada volta ao lugar onde a velha estava em uso (quem mandou a espada à bigorna não sai de mãos vazias)"""
    return [['item', f"i{E['itens']['seq'] + 1:04d}", 'uso', 'poe', velho['uso']]] if velho.get('uso') and velho['tipo'] in B.LACO_TIPOS else []


def reforca_foco(E, o, it, ef):
    """(oficio._remata_forja) O REFORÇO DO FOCO, que segue no teste de passar da mesa de runas: a peça nova toma o lugar da velha se saiu acima dela; se não, a velha fica como estava, e a
    matéria se gasta. Devolve (a peça que nasce, ou None; os efeitos do evento; a frase)"""
    pid = o['quem']; velho = E['itens']['itens'].get(o['reforca'])
    if it is None or velho is None or velho.get('dono') != pid or it['cat'] <= velho['cat']:
        ef = [e for e in ef if not (e[0] == 'item' and e[1] == 'nasce') and not (e[0] == 'pessoa' and str(e[2]).startswith('marca.feito_'))]
        return None, ef, f"o REFORÇO não pega: {velho['nome'] if velho else o.get('reforca_nome') or o['reforca']} fica como estava, e a matéria se gasta" + (f": {__import__('oficio')._lista(o['materia'])}" if G.vale(E) and o.get('materia') else '')      # (variedade) o nome guardado, e o que se gastou
    it['nome'] = velho['nome']; ja = {e.get('chave') for e in velho.get('efeitos') or []}
    it['efeitos'] = [dict(e) for e in velho.get('efeitos') or []] + [e for e in it.get('efeitos') or [] if e.get('chave') not in ja]
    laco = cresceu(E, pid, velho, it, o)
    it['historia'] = list(velho.get('historia') or []) + [h + f"; REFORÇADO: era {velho['nome']} ({velho['id']}, {T.CATS[velho['cat']]})" for h in it['historia']]
    return it, ef + laco + [['item', velho['id'], 'some']] + no_lugar(E, velho), f"o REFORÇO pega: {velho['nome']} volta da mesa de runas na categoria {__import__('itens').FEM[it['cat']]}, com o que tinha" + ('. ' + __import__('forja_alta').reforco_diz(E, pid, o, velho, feito=True).rstrip('.') if G.vale(E) else '')      # (variedade)


def larga(E, pid, iid=None):
    """`bancada.py larga ITEM`: desfaz o laço com uma peça e abre a vaga (cabem duas por pessoa). O efeito que o laço já deu fica na peça; os pontos se perdem, e o assento da mão com eles"""
    estado = _E(); p = E['gente'][pid]; m = {k: v for k, v in ((p.get('marca') or {}).get('laco') or {}).items()}; nm = lambda k: (E['itens']['itens'].get(k) or {}).get('nome', k)
    tem = ', '.join(f'{nm(k)} ({k})' for k in m) or 'nenhuma'
    if iid not in m: sys.exit(f"diga a peça que já tem laço com {p['nome']}: `python3 bancada.py larga ITEM` (as que há: {tem}). Nada mudou.")
    m.pop(iid); foi = [k for k in (p.get('marca') or {}).get('laco_largou') or [] if k != iid and (E['itens']['itens'].get(k) or {}).get('dono') == pid] + [iid]
    estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.laco', 'poe', m], ['pessoa', pid, 'marca.laco_largou', 'poe', foi]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} deixa de se fiar em {nm(iid)}")
    return f"{p['nome']} larga o laço com {nm(iid)}: os pontos se perdem, a peça volta a pedir o que pedia, e a vaga (cabem {B.LACO_PEGA}) é da próxima que lutar de verdade com {p['nome']} e que ainda não tenha sido largada. O nome e o efeito que ela já ganhou ficam nela."


def laco_mesa(E, pid):
    p = E['gente'][pid]; L = []; tem = [k for k in ((p.get('marca') or {}).get('laco') or {}) if (E['itens']['itens'].get(k) or {}).get('dono') == pid]
    for iid in tem:
        it = E['itens']['itens'][iid]; x = laco(p, iid)
        g = x['grau']; L.append(f"{it['nome']} ({iid}), {B.LACO_NOME[g]}: " + (f"{min(x['n'], B.LACO[g])} de {B.LACO[g]} pontos para o grau {g + 1}" + (f', e falta uma vitória de dureza {B.LACO_VENCE[g]} com ela' if B.LACO_VENCE[g] > x['forte'] else '') if g < 3 else f'aceita o reforço (`oficio.py forjar ... reforca={iid}`)')
                                + (f'; fora de uso, segura uma das {B.LACO_PEGA} vagas (`bancada.py larga {iid}` abre a vaga)' if len(tem) >= B.LACO_PEGA and not it.get('uso') else ''))      # (a peça nova na mão não cresce, e ele tem de saber por quê)
    return [f"**As peças que crescem com você** (a luta fácil não conta): {' · '.join(L)}"] if L else []


# ====================================================================== A RECEITA PRÓPRIA
def _receitas(p): x = (p.get('marca') or {}).get('receitas'); return x if isinstance(x, dict) else {}
def _molde_de(it): return dict(tipo=it['tipo'], q=it.get('familia') or it.get('material') or it.get('forma') or it.get('oficio') or '')


def receita_vagas(p):
    mm = p.get('maestria') or {}; mao = max([mm.get(k, 0) for k in ('forja', 'couro', 'alquimia', 'encanto')] or [0]); return max(v for k, v in B.RECEITA_VAGAS.items() if k <= mao)


def receita_de_(p, tipo, q): return next(((nm, r) for nm, r in _receitas(p).items() if r['tipo'] == tipo and r['q'] == (q or '')), (None, None))
def _nivel_rec(r): return sum(1 for n in B.RECEITA_FEITAS if r['feitas'] >= n)
def receita_prumo(p, peca): _, r = receita_de_(p, peca['tipo'], peca.get('familia') or peca.get('material') or peca.get('forma') or peca.get('oficio')) if peca else (None, None); return B.RECEITA_PRUMO[_nivel_rec(r) - 1] if r else 0
def receita_soma(p, tipo, q): _, r = receita_de_(p, tipo, q); return B.RECEITA_SOMA[_nivel_rec(r) - 1] if r else 0
NO_TESTE = ('leva', 'pedra', 'foco', 'amuleto')                # as obras do teste de passar: a receita própria soma no teste; as da Lei do Valor (a arma, a armadura, o escudo) ganham prumo


def soma_receita(p, k, tipo, q):
    """a receita própria na conta do teste de passar (a leva, a pedra, o foco, o amuleto): entra no que a mesa mostra e no dado, pela mesma parcela"""
    n = receita_soma(p, tipo, q)
    if n:
        import oficio
        k['mais'] += n; k['soma'] += n; k['receita'] = n; k['acerta'], k['pouco'], k['perde'] = oficio.chances(k['soma'], k['contra'], folga=k.get('folga', 0))
    return k


def receita_feita(E, pid, tipo, q, ja=()):
    """mais uma obra da receita própria: a conta sobe; na 5ª, a receita corre o mundo: a notícia e a fama, UMA VEZ NA VIDA por obra (marca.correu): esquecer a receita e batizar outra vez a mesma obra não paga de novo;
    e a fama vem só das quatro primeiras que correm (trocar de receita a cada cinco obras não é moinho de fama)"""
    import noticias
    p = E['gente'][pid]; nm, r = receita_de_(p, tipo, q)
    if not r: return []
    n = dict(_receitas(p)); n[nm] = dict(r, feitas=r['feitas'] + 1); ef = [['pessoa', pid, 'marca.receitas', 'poe', n]]; k = f"{tipo}|{q or ''}"; correu = list((p.get('marca') or {}).get('correu') or [])
    if n[nm]['feitas'] >= B.RECEITA_FAMA[0] and k not in correu:
        ef += [['pessoa', pid, 'marca.correu', 'poe', correu + [k]]] + ([['pessoa', pid, 'fama', 'soma', B.RECEITA_FAMA[1]]] if len(correu) < B.RECEITA_FAMA[2] else []) + noticias.nova(E, p['lugar'], f"{nm} é receita de {p['nome']} ({_receita_obra(tipo, q)}), e já " + ('a pedem pelo nome' if _pedivel(tipo, q) else 'se fala dela longe daqui'), 2, ('obra',), quem=pid, ja=ja)
    return ef


def _pedivel(tipo, q):
    """chega encomenda por esta receita? (encomendas._receita_falada) o foco é da mão de quem o usa, o veneno é crime, e o elixir de sangue ninguém paga: destes a fama corre, e o pedido não vem"""
    return tipo in ('arma', 'armadura', 'escudo', 'amuleto', 'pedra') or tipo == 'leva' and q not in ('veneno', 'remédio') + B.SO_DO_EPICO


def _receita_obra(tipo, q): return M.POCAO_NOME.get(q, q) if tipo == 'leva' else f'pedra de {q}' if tipo == 'pedra' else ' '.join(x for x in (tipo if tipo not in ('arma', 'foco') else '', ('de ' if tipo == 'armadura' else '') + (q or '')) if x.strip())


def receita_diz(E, pid, ef):
    """a frase da receita que cresceu nesta obra (a parcela que sobe, a 5ª que corre o mundo); '' quando nada mudou"""
    novo = next((y[4] for y in ef if len(y) == 5 and y[2] == 'marca.receitas'), None); velho = _receitas(E['gente'][pid]); out = ''
    for nm, r in (novo or {}).items():
        if nm not in velho or velho[nm]['feitas'] == r['feitas']: continue
        a, b = _nivel_rec(velho[nm]), _nivel_rec(r); bem = r['tipo'] in NO_TESTE
        if b > a: out += f"; {nm}, {r['feitas']} obras feitas: a receita passa a dar +{(B.RECEITA_SOMA if bem else B.RECEITA_PRUMO)[b - 1]} {'no teste' if bem else 'de prumo'}"
        if any(len(y) == 5 and y[2] == 'marca.correu' for y in ef): out += f"; {nm} corre o mundo" + (': já a pedem pelo nome' if _pedivel(r['tipo'], r['q']) else '') + (f' (+{B.RECEITA_FAMA[1]} de fama)' if any(len(y) == 5 and y[2] == 'fama' for y in ef) else '')
    return out


def batiza(E, pid, alvo, nome):
    """`oficio.py batiza ITEM "Nome"`: a peça que ele fez (ou a que conhece a mão dele) ganha o nome; a que ELE FEZ vira receita própria. Com a poção ou a pedra, o alvo é o bem ("cura:0", "pedra de seta:0")"""
    import ato
    estado = _E(); p = ato._vivo(E, pid); nome = ' '.join(str(nome or '').split())      # (quem morreu não batiza; e com uma luta aberta nada mais anda)
    if not 2 <= len(nome) <= 40 or '"' in nome or ':' in nome: sys.exit('diga o nome, de 2 a 40 letras: `oficio.py batiza i0007 "Dente do Brejo"`')
    if alvo == 'esquece':                                   # a vaga volta; a conta das obras feitas se perde
        if nome not in _receitas(p): sys.exit(f'não há receita sua com o nome "{nome}" (as que há: {", ".join(_receitas(p)) or "nenhuma"})')
        estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.receitas', 'poe', {k: v for k, v in _receitas(p).items() if k != nome}]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} deixa de lado a receita {nome}"); return f'{p["nome"]} deixa de lado a receita {nome}: a vaga volta.'
    if nome in _receitas(p): sys.exit(f'já há uma receita sua com o nome "{nome}"')
    it = E['itens']['itens'].get(alvo); ef = []; vira = None
    if it:
        if it.get('dono') != pid: sys.exit(f"{it['nome']} não é de {p['nome']}")
        fez = it.get('feito_por') == pid and it['tipo'] in ('arma', 'armadura', 'escudo', 'foco', 'amuleto', 'elixir')
        if not fez and laco_grau(p, alvo) < 1: sys.exit(f"{it['nome']} ainda não é sua a ponto de levar nome: batiza-se a peça que você fez, ou a que já conhece a sua mão (o laço no grau 1)")
        ef += [['item', alvo, 'nome', 'poe', nome], ['item', alvo, 'historia', 'junta', f"Dia {E['relogio']['dia']}: {p['nome']} lhe deu o nome de {nome}"]]
        if fez: vira = dict(_molde_de(it) if it['tipo'] != 'elixir' else dict(tipo='leva', q=it['pocao']), cat=it['cat'], efeitos=[e['chave'] for e in it.get('efeitos') or []])
    else:
        ca = p.get('carga') or {}; alvo = acha_bem(sorted((k for k, v in ca.items() if v > 0), key=lambda k: (saiu(p, k) < 1, M.le_materia(k)[1] or 0)), alvo) or alvo; n, c = M.le_materia(alvo)
        if c is None or not (n in M.POCOES or n in M.PEDRAS) or ca.get(alvo, 0) < 1: sys.exit(f'não há "{alvo}": diga o id da peça, ou a poção, o frasco ou a pedra que você leva ("cura:0")')
        if saiu(p, alvo) < 1: sys.exit(f"a receita própria é da obra que saiu da mão de {p['nome']}, e {estado.nome_bem(alvo)} que ele leva não saiu: faça uma leva dela antes. Nada mudou.")
        mao = 'encanto' if n in M.PEDRAS else 'alquimia'
        if (p.get('maestria') or {}).get(mao, 0) < 2: sys.exit(f'a receita própria de {mao} pede mão de Iniciante')
        vira = dict(tipo='pedra' if n in M.PEDRAS else 'leva', q=M.PEDRAS.get(n, n), cat=c, efeitos=[])
    txt = f"{p['nome']} dá o nome de {nome} a {it['nome'] if it else estado.nome_bem(alvo)}"
    if vira:
        R = _receitas(p); vag = receita_vagas(p); ja, _ = receita_de_(p, vira['tipo'], vira['q'])
        if ja: txt += f' (a receita dessa obra já é sua: "{ja}")'
        elif len(R) >= vag: txt += f' (sem vaga para mais uma receita própria: {len(R)} de {vag}; a mão que sobe abre mais)' if vag else ' (a receita própria pede mão de Iniciante num ofício)'
        else: ef.append(['pessoa', pid, 'marca.receitas', 'poe', {**R, nome: dict(vira, feitas=1, dia=E['relogio']['dia'])}]); txt += f': vira RECEITA PRÓPRIA ({len(R) + 1} de {vag}): da próxima, ' + (f'+{B.RECEITA_PRUMO[0]} de prumo (mais efeitos na peça)' if vira['tipo'] not in NO_TESTE else f'+{B.RECEITA_SOMA[0]} no teste') + ', e cresce com as obras feitas'
    if not ef: sys.exit(txt + '. Nada mudou.')
    estado.aplica(E, 'mestre', ef, onde=p['lugar'], quem=[pid], texto=txt)
    return txt + '.'


def receitas_mesa(E, pid):
    p = E['gente'][pid]; R = {} if _E().fora(E, pid) else _receitas(p)      # (no ermo não há bancada: a linha volta com a vila)
    return [f"**Receitas próprias ({len(R)} de {receita_vagas(p)}):** " + ' · '.join(f"{nm} ({r['q'] or r['tipo']}; {r['feitas']} feita{'s' if r['feitas'] > 1 else ''}; +{B.RECEITA_PRUMO[_nivel_rec(r) - 1]}" + (' de prumo' if r['tipo'] not in NO_TESTE else ' no teste') + ')' for nm, r in R.items())] if R else []


# ====================================================================== A MESA
def da_agora(E, pid):
    """A BANCADA DE AGORA: o que a bolsa e a mão dele já fazem, na bancada deste lugar: ([(nome, chance, a ordem)], [(nome, o que falta)]). De cada receita, a maior categoria que a bolsa paga e em que a
    mão acerta pelo menos AGORA_CHANCE das vezes (se nenhuma chega lá, a de maior chance); nada rola"""
    import oficio, alquimia, tabelas_oficio as O, tabelas_magia_mundo as W
    estado = _E(); p = E['gente'][pid]; lid = p['lugar']; carga = p.get('carga') or {}; out = []; quase = []
    if estado.fora(E, pid): return [], []
    def olha(of, nome, cats, mat, chance, ordem):
        if oficio.banca(E, lid, of) is None or not (oficio.mao(p, of) or oficio.bancada(p, of)): return
        pode = []
        for c in cats:
            falta = {k: n - carga.get(k, 0) for k, n in mat(c).items() if carga.get(k, 0) < n}
            if not falta:
                pode.append((chance(c), c))
                if pode[-1][0] >= B.AGORA_CHANCE: break
        if pode: q, c = max(pode); out.append((nome(c), q, ordem(c))); return
        if sum(falta.values()) <= 2: quase.append((nome(c), oficio._falta(falta)))
    ate = lambda of: range(min(M.MATERIA_ATE, max((c for c in range(6) if O.MAO_DA_OBRA[c] <= oficio.mao(p, of)), default=0)), -1, -1)
    for r in [x for x in W.RECEITAS if x not in B.SO_DO_EPICO]: olha('alquimia', lambda c: alquimia.nome_pocao(r, c), ate('alquimia'), lambda c: alquimia.materia_leva(r, c), lambda c: soma_receita(p, oficio.conta(E, pid, c, 'alquimia', lid), 'leva', r)['acerta'], lambda c: f'alquimia.py fazer {r} {T.CATS[c]}')
    for f in [x for x in B.PEDRA_DE if x in (p.get('feiticos') or [])]:
        cs = [c for c in ate('encanto') if c >= B.PEDRA_DE[f]]
        if cs: olha('encanto', lambda c: estado.nome_bem(f'pedra de {f}:{c}'), cs, lambda c: {f'{k}:{c}': n for k, n in B.PEDRA_MATERIA.items()}, lambda c: soma_receita(p, oficio.conta(E, pid, c, 'encanto', lid), 'pedra', f)['acerta'], lambda c: f'encanto.py pedra {f} {T.CATS[c]}')
    fo = next((it['forma'] for it in sorted((it for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('tipo') == 'foco'), key=lambda it: (not it.get('uso'), -it['cat'], it['id'])) if it.get('forma') in M.MATERIA_FOCO), next(iter(M.MATERIA_FOCO)))
    for d in (dict(tipo='amuleto'), dict(tipo='foco', forma=fo)):      # o amuleto, e o foco na forma que a mão dele já usa
        faz = lambda c: oficio.molde(d['tipo'], c, forma=d.get('forma'))
        olha('encanto', lambda c: oficio._peca(faz(c)), ate('encanto'), lambda c: oficio.materia_da_obra(E, pid, faz(c)), lambda c: soma_receita(p, oficio.conta(E, pid, c, 'encanto', lid), d['tipo'], d.get('forma'))['acerta'], lambda c: f"encanto.py fazer {' '.join(x for x in (d['tipo'], d.get('forma')) if x)} {T.CATS[c]}")
    mm = p.get('maestria') or {}; fam = sorted((k for k in T.FAMILIAS if mm.get(k) and not T.FAMILIAS[k].get('natural')), key=lambda k: -mm[k])[:2]
    for of, d in [('forja', dict(tipo='arma', familia=k)) for k in fam] + [('forja', dict(tipo='escudo')), ('forja', dict(tipo='armadura', material='malha', cobre=['cabeça'])), ('couro', dict(tipo='armadura', material='couro', cobre=['tronco']))]:
        faz = lambda c: oficio.molde(d['tipo'], c, **{k: v for k, v in d.items() if k != 'tipo'})
        try: olha(of, lambda c: oficio._peca(faz(c)), ate(of), lambda c: oficio.materia_da_obra(E, pid, faz(c)), lambda c: sum(q for k, q in oficio.valor(E, pid, c, of, lid, peca=faz(c))['chances'].items() if k is not None and k >= c),
                  lambda c: f"oficio.py forjar {' '.join(x for x in (d['tipo'], d.get('familia') or d.get('material')) if x)} {T.CATS[c]}" + (f" cobre={','.join(d['cobre'])}" if d.get('cobre') else ''))
        except SystemExit: continue
    return out, quase


def agora_mesa(E, pid):
    """uma linha: o que a bolsa já paga aqui, com a chance (a mesma do dado), o que falta pouco, e uma ordem pronta de cada ofício (as outras: `bancada.py agora`)"""
    out, quase = da_agora(E, pid); v = B.AGORA_MOSTRA; L = []
    if out: L.append(' · '.join(f'{n} {c:.0%}' for n, c, _ in out[:v]) + (f' · e mais {len(out) - v} (`bancada.py agora`)' if len(out) > v else ''))
    if quase: L.append('falta pouco: ' + ', '.join(f'{n} ({f})' for n, f in quase[:B.AGORA_QUASE]))
    ordens = list({o.split()[0]: f'`{o}`' for _, _, o in reversed(out)}.values())[::-1]
    return [f"**A bancada de agora** ({'o que a matéria que você leva já dá aqui, e a chance' if out else 'a matéria que você leva ainda não dá para nada'}): " + '; '.join(L) + (f" ({', '.join(ordens)})" if ordens else '')] if L else []


def agora_ver(E, pid):
    """`bancada.py agora`: a lista inteira do da_agora, uma por linha, com a ordem exata"""
    out, quase = da_agora(E, pid)
    return '\n'.join([f'- {n}: {c:.0%} (`{o}`)' for n, c, o in out] + [f'- {n}: {f}' for n, f in quase]) or f"nada: aqui não há bancada do ofício de {E['gente'][pid]['nome']}, ou a bolsa não tem a matéria."


def mesa(E):
    estado = _E(); pid = estado.eu(E)
    if not pid or E['gente'][pid]['estado'] != 'vivo': return []
    L = laco_mesa(E, pid) + receitas_mesa(E, pid) + agora_mesa(E, pid)
    return ['## O que é seu'] + L if L else []


# ====================================================================== A ENTRADA NO SAVE QUE JÁ EXISTE
MARCO = 'entrada/bancada'
def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None


def e_nova(bem): return M.le_materia(bem)[0] in B.NOVAS or M.le_materia(bem)[0] in B.PEDRAS


def na_loja(E, pid, lid, bens, curta=False):
    """as poções, os óleos, os frascos e as pedras à venda aqui, numa linha só (como a feira rara): uma linha por bem punha mais 2 KB na MESA de toda vila. Junta os que têm o mesmo tanto e o mesmo preço;
    o que a bolsa de hoje não paga (e ele não leva) entra só na conta: quantas são, e de quanto a quanto. `curta` (a MESA de quem já a leu uma vez: explica.py): só a compra, junta pelo preço; da
    Incomum para cima, só a cura e o que ele leva pelo nome"""
    import mercado
    from itens import FEM
    est = E['lugares'][lid]['estoque']; p = E['gente'][pid]; ca = p.get('carga') or {}; m = mercado._m; g = {}; caro = {}
    if curta:
        for b in bens:
            t = est.get(b, 0); lv = ca.get(b, 0); n, c = M.le_materia(b); pr = mercado.custa(E, lid, b, 1, pid) if t >= 1 else None; nome = mercado.nome_bem(b).rsplit(' ', 1)[0]
            if lv: g.setdefault(c, {})[nome] = f"{nome} (você leva {m(lv)}; a loja paga {m(mercado.paga(E, pid, b, 1, vista=True))})" + (f", a {m(pr)}" if pr else ', acabou')
            elif pr and (c and n != 'cura' or pr > p.get('moedas', 0)): caro.setdefault(c, []).append(pr)
            elif pr: g.setdefault(c, {}).setdefault(pr, []).append(nome)
        curto = lambda ns: ', '.join(n.split(' ', 1)[1] if i and n.split(' ', 1)[0] == ns[i - 1].split(' ', 1)[0] else n for i, n in enumerate(ns))
        linha = lambda c: [x if isinstance(x, str) else f'{curto(sorted(x))}, a {m(k)}' for k, x in (g.get(c) or {}).items()] + ([f"{'mais ' if c in g else ''}{len(caro[c])}, {f'de {m(min(caro[c]))} a {m(max(caro[c]))}' if min(caro[c]) < max(caro[c]) else f'a {m(caro[c][0])}'}"] if c in caro else [])
        return ['**As poções, os óleos, os frascos e as pedras** (o preço de um; todos: `mercado.py ver`): ' + ' · '.join(f"**{FEM[c]}:** " + '; '.join(linha(c)) for c in sorted(set(g) | set(caro))) + '.'] if g or caro else []
    for b in bens:
        t = est.get(b, 0); lv = ca.get(b, 0); c = M.le_materia(b)[1]; pr = mercado.custa(E, lid, b, 1, pid) if t >= 1 else None
        if pr and pr > p.get('moedas', 0) and not lv: caro.setdefault(c, []).append(pr); continue
        g.setdefault(c, {}).setdefault((f"{m(t)}, a {m(pr)}" if pr else 'acabou') + f" ({m(mercado.paga(E, pid, b, 1, vista=True))}{f'; você leva {m(lv)}' if lv else ''})", []).append(mercado.nome_bem(b).rsplit(' ', 1)[0])
    curto = lambda ns: ', '.join(n.split(' ', 1)[1] if i and n.split(' ', 1)[0] == ns[i - 1].split(' ', 1)[0] else n for i, n in enumerate(ns))
    linha = lambda c: [f'{curto(ns)} {r}' for r, ns in sorted((g.get(c) or {}).items(), key=lambda z: (z[1][0] != 'poção de cura', z[1][0]))] + ([f"{'e mais ' if c in g else ''}{len(caro[c])} acima da sua bolsa, " + (f'de {m(min(caro[c]))} a {m(max(caro[c]))}' if min(caro[c]) < max(caro[c]) else f'a {m(caro[c][0])}')] if c in caro else [])
    return ['', '**As poções, os óleos, os frascos e as pedras** (quantos há, o preço de um, e o que a loja paga): ' + ' · '.join(f"**{FEM[c]}:** " + '; '.join(linha(c)) for c in sorted(set(g) | set(caro))) + '. A conta de qualquer um: `mercado.py preco fogo:0 3`'] if g or caro else []


def efeitos_loja(E, lid):
    """o que a loja deste lugar passa a ter: a poção, o óleo e o frasco Comuns onde há botica (até a categoria que ela faz), e as pedras de feitiço pelo tipo do lugar. Estoque no alvo e produção no
    consumo: a prateleira volta a encher. Sem prata: os bens novos nascem no evento 'gera', como os da Maré."""
    import mercado, tabelas_mercado as C, tabelas_magia_mundo as W
    l = E['lugares'][lid]; pop = mercado.povo(E, lid); est = l.get('estoque') or {}; prod = l.get('produz') or {}; ef = []
    if not pop or not mercado.tem_mercado(E, lid): return []
    bot = l.get('botica'); faz = W.BOTICA_FAZ.get(bot, -1) if isinstance(bot, int) else -1; ate = B.PEDRA_ATE_LUGAR.get(l.get('tipo'), -1)
    bens = [M.materia(n, c) for n in B.NOVAS for c in range(faz + 1)] + [M.materia(n, c) for n, k in B.PEDRAS.items() for c in range(B.PEDRA_DE[k], ate + 1)]
    for b in bens:
        q = pop * C.consumo(b); quer = max(C.ALVO_MIN, round(C.alvo_dias(b) * q))
        if q and prod.get(b, 0) < q: ef.append(['lugar', lid, 'produz.' + b, 'poe', round(q, 4)])
        if quer > est.get(b, 0): ef.append(['estoque', lid, b, 'soma', quer - est.get(b, 0)])
    return ef


def efeitos_entrada(E):
    """[(tipo, efeitos, texto, lugar)] da entrada: o marco e as lojas. Recusa rodar duas vezes."""
    if vale(E): sys.exit('a bancada inteira já entrou neste save: não roda duas vezes')
    out = [('entrada', [['mundo', 'oculto', MARCO, 'poe', E['relogio']['dia']]], 'a bancada inteira: a botica nova, a pedra de feitiço, a peça que cresce, a receita própria e a encomenda com história passam a valer', None)]
    for lid in E['lugares']:
        ef = efeitos_loja(E, lid)
        if ef: out.append(('gera', ef, f"{E['lugares'][lid]['nome']}: a botica e a prateleira ganham o que é novo", lid))
    return out


def entrada(E):
    import estado, mercado
    prata = lambda: sum(p.get('moedas', 0) for p in E['gente'].values()) + sum(l['estoque'].get('prata', 0) for l in E['lugares'].values())
    antes = prata()
    for tipo, ef, txt, lid in efeitos_entrada(E): estado.aplica(E, tipo, ef, onde=lid, texto=txt)
    P = estado.valida(E)
    if P: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(P[:8]))
    if prata() != antes: sys.exit('A ENTRADA NÃO FOI GRAVADA: a prata do mundo mudou')
    return f"a bancada inteira entrou (Dia {E['relogio']['dia']}); a prata do mundo é a mesma ({antes})."


if __name__ == '__main__':
    __import__('ganchos').tela_inteira()      # (variedade)
    import estado
    a = sys.argv[1:]
    if a[:1] == ['entrada']: E_ = estado.carrega(); t_ = entrada(E_); estado.grava(E_); print(t_)
    elif a[:1] in (['agora'], ['larga']):
        import ato
        E_ = estado.carrega(); q_ = next((x[5:] for x in a if x.startswith('quem=')), None) or estado.eu(E_); pos_ = __import__('sombra').palavras('bancada', [x for x in a if '=' not in x], {})[1:]      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
        if q_ not in E_['gente']: sys.exit(estado.falta_pessoa(q_))
        if a[0] == 'agora': print(agora_ver(E_, q_))
        else: ato._vivo(E_, q_); t_ = larga(E_, q_, pos_[0] if pos_ else None); estado.grava(E_); print(t_)
    else: print(__doc__)
