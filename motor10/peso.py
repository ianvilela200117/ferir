#!/usr/bin/env python3
"""peso.py — MOTOR 10, A ETAPA DO PESO: A ENTRADA e O PERIGO QUE CHEGA (o contrato: projeto/etapa_peso/DESENHO.md; os números: tabelas_fio.py e tabelas_lacos.py; a regra: o capítulo 34).

A ENTRADA (uma vez por save; a segunda recusa): tira o FIO do personagem (fio.py: o antepassado, a herança, o erro, o inimigo e as camadas dele, as cinco chaves, o relógio),
dá a todos os nomeados o AFETO e o RANCOR que a memória deles já explica (gente.py), e grava tudo num evento só ("entrada"). A saída inteira vai a saidas/entrada_peso.txt
(SÓ O MESTRE: o Mestre lê para narrar). O mundo que já passou pela entrada vive pela regra do peso: o personagem que nasce nele (cria.py) nasce com o fio.
O PERIGO QUE CHEGA (parte C): A FRENTE QUE SE ESPALHA (a de tipo que anda, no passo 4 ou mais, abre um ramo num lugar vizinho, pelo dado do mundo, por semana; sem frente viva
a duas estradas do personagem há quatro semanas, a chance de um ramo perto dele sobe; no máximo um ramo novo perto dele por mês) · A GUERRA (o desfecho da ambição do trono)
· A PESTE (o ramo da praga do gado que pega gente: adoece e mata pela regra do corpo). O diretor escolhe pelo peso e não grava nada (diretor.py).

  python3 peso.py entrada            (o Mestre, uma vez) a entrada do peso neste save
  python3 peso.py ver                SÓ O MESTRE: o fio, os laços que pesam, o perigo perto do personagem
"""
import os, sys
import tabelas_fio as TF
import tabelas_lacos as TL
import tabelas_mundo as M
import tabelas_regiao as R
import estado


def tem(E): return bool((E.get('mundo') or {}).get('meta'))
def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(TF.MARCO) is not None


# ---------- A ENTRADA ----------
def entrada(E):
    """o evento de entrada do peso: o marco, o fio do personagem vivo e o afeto e o rancor de todos. Devolve (evento, linhas da saída inteira)"""
    import fio, gente
    if not tem(E): sys.exit('este mundo não tem região: a etapa do peso é do mundo novo')
    W = (E.get('mundo') or {}).get('oculto') or {}
    if W.get(TF.MARCO) is not None: sys.exit(f"a entrada do peso já rodou neste save (Dia {W[TF.MARCO]}): não roda duas vezes")
    ef = [['mundo', 'oculto', TF.MARCO, 'poe', E['relogio']['dia']]]; eu = estado.eu(E); F = None
    if eu and E['gente'][eu]['estado'] == 'vivo':
        F, e = fio.tira(E, eu, ja=ef); ef += e
        a_ef, conta = gente.entrada_ef(E, eu); ef += a_ef
    else: conta = dict(afeto=0, rancor=0)
    ev = estado.aplica(E, 'entrada', ef, texto='a entrada do peso: o fio do personagem (segredo do Mestre), o afeto e o rancor que a memória de cada um já explica')
    L = ['A ENTRADA DO PESO (SÓ O MESTRE: o Mestre lê para narrar; nada disto vai à mesa)', f"Dia {E['relogio']['dia']}, evento {ev['id'] if ev else '?'}.", '']
    if F: L += [fio.mestre(E, eu), '']
    L += [f"O AFETO E O RANCOR: {conta['afeto']} nomeados com afeto pelo personagem, {conta['rancor']} com rancor (o que a memória e o laço já explicavam)."]
    if eu:
        xs = sorted(((gente.afeto(E, k, eu), k) for k in E['gente'] if k != eu and isinstance(E['gente'][k], dict) and E['gente'][k].get('estado') == 'vivo'), reverse=True)
        L.append('  os maiores afetos: ' + ', '.join(f"{E['gente'][k]['nome']} {a} ({gente.degrau(E, k, eu)[0]})" for (a, r), k in xs[:8] if a))
        rs = sorted(((gente.afeto(E, k, eu)[1], k) for k in E['gente'] if k != eu and isinstance(E['gente'][k], dict) and E['gente'][k].get('estado') == 'vivo'), reverse=True)
        L.append('  os maiores rancores: ' + (', '.join(f"{E['gente'][k]['nome']} {r} ({gente.degrau(E, k, eu)[0]})" for r, k in rs[:8] if r) or 'ninguém'))
        cs = gente.companheiros(E, eu)
        if cs: L.append('  os companheiros (o querer e o preço): ' + ', '.join(f"{E['gente'][k]['nome']}: {gente.ganancia(E, k)[0]} ({gente.ganancia(E, k)[1]})" for k in cs))
    return ev, L


def nasce_fio(E, pid):
    """(cria.py) o personagem que nasce num mundo que já passou pela entrada nasce com o fio (um evento "gera")"""
    import fio, gente
    if not vale(E) or fio.de(E, pid): return None
    F, ef = fio.tira(E, pid); ef += gente.entrada_ef(E, pid)[0]           # e o afeto que o laço de sangue já dá (a família dele)
    if ef: estado.aplica(E, 'gera', ef, quem=[pid], texto=f"o fio de {E['gente'][pid]['nome']} (segredo do Mestre)")
    return F


# ---------- O PERIGO QUE CHEGA: a frente que se espalha ----------
def _perto(E, eu):
    """{lugar: estradas} a partir do lugar de povo de onde o personagem está (como o diretor conta)"""
    import regiao, noticias
    lid = estado.onde(E, eu); o = noticias.origem(E, lid) or lid
    return regiao.saltos(E, o, so_abertas=False)


def perto_dele(E, eu):
    """as frentes vivas (sem o fio) a duas estradas do personagem"""
    import frentes
    d = _perto(E, eu)
    return sorted(fid for fid, f in frentes.ativas(E).items() if f.get('tipo') != 'fio' and d.get(f.get('onde'), 99) <= TL.PERTO)


def ramo(E, fid, lid, perto=False):
    """a frente abre um ramo em `lid` (a mesma, com o mesmo dono, a força dela; a praga do gado, às vezes, vira a peste que pega gente): um evento, e o primeiro sinal"""
    import frentes
    f = frentes.todas(E)[fid]; molde = f['molde']; dono = f['dono']; alvo = f.get('alvo')
    rs = estado.sorte(E, f'ramo|{fid}|{lid}')
    if molde == 'praga' and rs.randint(1, TL.PESTE_DA_PRAGA) == 1: molde, dono, alvo = 'peste', f'lugar:{lid}', 'remédio'
    nf, ef = frentes.registro(E, molde, dono, lid, alvo=alvo, cat=f.get('cat', 1), ermo=f.get('ermo'), especie=f.get('especie'), forca=f.get('forca'), mais=dict(ramo_de=fid))
    ef.append(['mundo', 'frentes', fid, 'ramos', 'soma', 1])
    eu = estado.eu(E)
    if perto and eu: ef.append(['mundo', 'oculto', f'ramo_perto/{eu}', 'poe', E['relogio']['dia']])
    estado.aplica(E, 'frente', ef, onde=lid, texto=f"a frente {fid} ({f['nome']}) abre um ramo {estado.em(E, lid)}: {nf} (segredo do Mestre; o primeiro sinal anda)")
    frentes.passo(E, nf, 'o ramo')
    return nf


def espalha(E):
    """por semana: o ramo da frente que anda (passo 4 ou mais, pelo dado do mundo, num lugar vizinho); e o mundo que não fica quieto perto do personagem"""
    import frentes, regiao
    hoje = E['relogio']['dia']
    if (hoje - 1) % M.SEMANA != 0: return
    eu = estado.eu(E); vivo = bool(eu) and E['gente'][eu]['estado'] == 'vivo'
    oc = E['mundo'].get('oculto') or {}; d = _perto(E, eu) if vivo else {}
    def pode_perto(): return hoje - (oc.get(f'ramo_perto/{eu}') if eu and oc.get(f'ramo_perto/{eu}') is not None else -999) >= TL.RAMO_PERTO_MES
    for fid, f in sorted(frentes.ativas(E).items()):
        if f['molde'] not in TL.ANDA or f['passo'] < TL.RAMO_PASSO or f.get('ramos', 0) >= TL.RAMO_MAX or f.get('ramo_de'): continue
        if estado.sorte(E, f'ramo|{fid}').random() >= TL.RAMO_CHANCE: continue
        ja = {g['onde'] for g in frentes.ativas(E).values() if g['molde'] == f['molde']}
        alvos = sorted(o for e, o in regiao.estradas(E, f['onde']) if regiao.povoado(E, o) and o not in ja)
        if not alvos: continue
        lid = estado.sorte(E, f'ramo|{fid}|onde').choice(alvos); perto = vivo and d.get(lid, 99) <= TL.PERTO
        if perto and not pode_perto(): continue
        ramo(E, fid, lid, perto); oc = E['mundo'].get('oculto') or {}
    if not vivo: return
    k = f'quieto/{eu}'; q0 = oc.get(k)
    if perto_dele(E, eu):
        if q0 is not None: estado.aplica(E, 'frente', [['mundo', 'oculto', k, 'poe', None]], texto='uma frente anda perto do personagem')
        return
    if q0 is None:
        estado.aplica(E, 'frente', [['mundo', 'oculto', k, 'poe', hoje]], texto='nenhuma frente viva perto do personagem (o mundo está quieto em volta dele)'); return
    if hoje - q0 < TL.QUIETO or not pode_perto(): return
    ch = TL.QUIETO_CHANCE[0] + TL.QUIETO_CHANCE[1] * ((hoje - q0 - TL.QUIETO) // M.SEMANA)
    if estado.sorte(E, f'quieto|{eu}').random() >= ch: return
    perto = sorted(o for o, s in d.items() if s <= TL.PERTO and regiao.povoado(E, o))
    if not perto: return
    fs = sorted(frentes.ativas(E).items(), key=lambda x: (x[1]['molde'] not in TL.ANDA, -x[1]['passo'], x[0]))
    fs = [x for x in fs if x[1].get('tipo') not in ('fio', 'calamidade', 'nêmesis')]
    if not fs: return
    fid, f = fs[0]; dd = regiao.saltos(E, f['onde'], so_abertas=False)
    lid = min(perto, key=lambda o: (dd.get(o, 99), o))
    ramo(E, fid, lid, True)


# ---------- a guerra e a peste ----------
def desfecho(E, fid):
    """(frentes.passo, no passo 6) o desfecho do trono vira guerra (na capital, contra a casa que quis a coroa)"""
    import frentes, regiao
    if not vale(E): return
    f = frentes.todas(E).get(fid) or {}
    if f.get('molde') not in TL.GUERRA_DA: return
    cap = __import__('ganchos').passa('capital', next((k for k in regiao.povoados(E) if E['lugares'][k]['tipo'] == 'capital'), f['onde']), E)      # (variedade)
    cid = str(f['dono']).partition(':')[2]
    chefe = max((q for q, g in E['gente'].items() if isinstance(g, dict) and g.get('casa') == cid and g.get('estado') == 'vivo' and not g.get('jogador')), key=lambda q: (E['gente'][q]['nivel'], q), default=None)
    nf, ef = frentes.registro(E, 'guerra', f['dono'], cap, alvo=chefe, cat=2, forca=f.get('forca'), mais=dict(de_frente=fid))
    ef += frentes._janela(E, cap, f"A guerra: {E['mundo']['casas'].get(cid, {}).get('nome', 'a casa')} toma armas pela coroa")
    estado.aplica(E, 'frente', ef, onde=cap, texto=f"o desfecho de {f['nome']} vira guerra: {nf} (segredo do Mestre; o primeiro sinal anda)")


def verbo(E, fid, f, verbo, rs, ja=()):
    """(frentes._efeitos) os verbos da peste e da guerra: (efeitos, textos)"""
    import mercado, itens
    onde = f['onde']; ef = []; txt = []
    if verbo == 'adoece':
        xs = sorted(k for k, g in E['gente'].items() if isinstance(g, dict) and g.get('estado') == 'vivo' and g.get('lugar') == onde and not g.get('jogador') and not estado.fora(E, k))
        for x in rs.sample(xs, min(TL.PESTE_ADOECE, len(xs))):
            g = E['gente'][x]; dano, un = __import__('unica_gente').febre(E, x, int(estado.pv_max(g) * TL.PESTE_PV))      # (a etapa 310, a parte 10) quem tem alguém ao pé da cama perde menos; e fica doente
            if g['pv'] - dano <= 0: ef.append(['pessoa', x, 'estado', 'poe', 'morto']); txt.append(f"{g['nome']} morreu da febre")
            else: ef += [['pessoa', x, 'pv', 'soma', -dano]] + un
    elif verbo == 'armas':
        q = f.get('alvo') if (E['gente'].get(f.get('alvo')) or {}).get('estado') == 'vivo' else None
        fs = sorted(k for k, g in E['gente'].items() if isinstance(g, dict) and g.get('estado') == 'vivo' and g.get('papel') == 'ferreiro' and g.get('lugar') == onde and not g.get('jogador'))
        est = E['lugares'][onde]['estoque']; metal = est.get('metal:0', 0); s0 = E['itens']['seq'] + sum(1 for x in ja if list(x[:2]) == ['item', 'nasce'])
        if q and fs:
            bolsa = E['gente'][q].get('moedas', 0); n = 0
            for i in range(TL.GUERRA_ARMAS):
                if metal < 3: break
                it = itens.item('arma', 0, familia='espada', dono=q); v = int(mercado.valor(it) * TL.GUERRA_PAGA)
                if bolsa < v: break
                fr = fs[i % len(fs)]; metal -= 3; bolsa -= v; n += 1
                ef += [['estoque', onde, 'metal:0', 'soma', -3], ['item', 'nasce', it], ['pessoa', q, 'moedas', 'soma', -v], ['pessoa', fr, 'moedas', 'soma', v]]
            if n: txt.append(f"{n} espadas forjadas para a guerra")
    return ef, txt


# ---------- o diretor lê daqui (o peso de uma frente; nada grava) ----------
def peso_da_frente(E, f, d, recente):
    """o peso de uma frente para o diretor: o passo, a força, a distância, se andou na semana, e se toca alguém de laço do personagem (mora onde ela está)"""
    import gente
    W = TL.DIRETOR; eu = estado.eu(E)
    toca = bool(eu) and any(isinstance(g, dict) and g.get('estado') == 'vivo' and g.get('lugar') == f.get('onde') and k != eu
                            and ((E['gente'][eu].get('lacos') or {}).get(k) or (vale(E) and gente.afeto(E, k, eu)[0] >= TL.AMIGO)) for k, g in E['gente'].items())
    return W['passo'] * f.get('passo', 0) + W['forca'] * f.get('forca', 0) + W['perto'] * (TL.PERTO - d) + W['laco'] * toca + W['recente'] * recente, toca


def so_mestre(E):
    if not tem(E) or not vale(E): return []
    eu = estado.eu(E)
    if not eu or E['gente'][eu]['estado'] != 'vivo': return []
    oc = E['mundo'].get('oculto') or {}; q = oc.get(f'quieto/{eu}')
    return [f"o perigo: quieto em volta dele desde o Dia {q}"] if q is not None and E['relogio']['dia'] - q >= TL.QUIETO // 2 else []


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if not a or a[0] not in ('entrada', 'ver'): print(__doc__); sys.exit()
    E = estado.carrega()
    if a[0] == 'entrada':
        ev, L = entrada(E); estado.grava(E)
        os.makedirs(os.path.join(estado.pasta(), 'saidas'), exist_ok=True)
        arq = os.path.join(estado.pasta(), 'saidas', 'entrada_peso.txt'); open(arq, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
        print(f"a entrada do peso: feita (evento {ev['id'] if ev else '?'}). A saída inteira (SÓ O MESTRE): {arq}")
    else:
        import fio, gente
        eu = estado.eu(E)
        print('\n'.join([fio.mestre(E, eu) if eu else 'sem personagem'] + gente.so_mestre(E) + so_mestre(E) + [f"as frentes perto dele: {', '.join(perto_dele(E, eu)) or 'nenhuma'}" if eu else '']))
