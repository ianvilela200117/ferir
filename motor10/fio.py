#!/usr/bin/env python3
"""fio.py — MOTOR 10, A ETAPA DO PESO: O FIO DO PERSONAGEM (a parte A; o contrato: projeto/etapa_peso/DESENHO.md; os números: tabelas_fio.py; a regra: o capítulo 34).

O gancho pessoal, tirado da HISTÓRIA DO MUNDO: o ANTEPASSADO (para o ferreiro, um dos mestres da crônica; para outro berço, uma lenda morta ou uma casa caída), a HERANÇA
(a peça que ele deixou, onde ela está hoje; ou a bigorna, o túmulo, o selo, guardados numa masmorra), o ERRO e o HERDEIRO DO ERRO (o inimigo, com as CAMADAS DO INIMIGO).
O fio sai da semente e do estado, UMA VEZ (a entrada do peso, ou o nascimento do personagem num mundo que já passou por ela), e fica no mundo.oculto['fio/PID'] (SÓ O MESTRE).
AS CINCO CAMADAS abrem em ordem; a chave de cada uma o estado confere: (1) quem lembra conta, se a opinião deixar · (2) a investigação no lugar do antepassado (Percepção) ·
(3) o feito (o ferreiro forja uma peça Rara ou melhor; os outros limpam uma masmorra) · (4) o lugar da herança (Percepção) · (5) a herança na mão, ou o erro desfeito.
Cada camada DÁ alguma coisa pelas portas de hoje, e tira um passo do relógio do inimigo (a frente do tipo fio) e da frente que é a raiz do erro.
O MESTRE ANTEPASSADO É O DO LEGATÁRIO: quando o antepassado é um mestre da crônica de peça Única ou Lendária, a quinta camada fecha a chave do legado da classe dele
(o Legatário da Bigorna daquele mestre: classe.py; a cadeia das quatro obras segue a dela), e a peça na mão leva o legado da Roda (5 lutas, a porta de hoje).

  python3 fio.py ver                 o que o personagem já sabe do fio (as camadas abertas e a pista da próxima)
  python3 fio.py investigar          a próxima camada, onde ela pede a pessoa ou o lugar (1 bloco; a pessoa conta, ou Percepção contra o lugar)
  python3 fio.py mestre              SÓ O MESTRE: o fio inteiro (as camadas, as chaves, o inimigo, as camadas do inimigo, o relógio)
"""
import sys
import tabelas as T
import tabelas_fio as TF
import tabelas_mundo as M
import tabelas_regiao as R
import estado


def tem(E): return bool((E.get('mundo') or {}).get('meta'))
def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(TF.MARCO) is not None
def chave(pid): return f'fio/{pid}'
def de(E, pid): return ((E.get('mundo') or {}).get('oculto') or {}).get(chave(pid)) if pid else None
def _nm(E, k): return (E['gente'].get(k) or {}).get('nome', k)
def _lug(E, lid): return (E['lugares'].get(lid) or {}).get('nome', lid)


# ---------- o berço ----------
def berco(E, p):
    """o berço do personagem: pelo que ele é (o `sobre` do berço), ou pelo papel do pai; sem nada, None"""
    for molde, b in R.BERCOS.items():
        if (p.get('sobre') or '').startswith(b[2][:30]): return molde
    pai = next((k for k, t in (p.get('lacos') or {}).items() if t in ('pai', 'mãe') and k in E['gente']), None)
    pp = (E['gente'].get(pai) or {}).get('papel')
    return next((m for m, b in R.BERCOS.items() if b[0] == pp), None)


# ---------- a herança: onde está hoje ----------
def item_da_peca(E, nome):
    n = (nome or '').lower()
    return next((k for k, it in sorted(E['itens']['itens'].items()) if it.get('cat', 0) >= 3 and it.get('tipo') != 'nucleo' and it.get('nome', '').lower() == n), None)


def onde_item(E, iid):
    """(o lugar, quem tem) da peça: com dono vivo, o lugar dele; largada numa sala, a masmorra; noutro lugar, ele"""
    it = E['itens']['itens'].get(iid) or {}
    d = it.get('dono')
    if d in E['gente'] and E['gente'][d].get('estado') == 'vivo': return estado.onde(E, d), d
    o = it.get('onde'); l = E['lugares'].get(o) or {}
    return (l.get('masmorra') if l.get('tipo') == 'sala' else o), None


def onde_heranca(E, F):
    h = F['heranca']
    if h.get('item') and h['item'] in E['itens']['itens']: return onde_item(E, h['item'])
    return h.get('masmorra'), None


def do_sangue(p, x):
    """a lenda x podia ser do sangue de p: do povo dele; o mestiço também descende de gente humana (a crônica só diz o povo de quem não é humano)"""
    import historia
    pov = p.get('povo') or 'humano'; quem = next((k for k, pl in historia.PLURAL.items() if x['feito'].startswith(f"{x['nome']}, dos {pl} ")
                                                  or x['feito'].startswith(f"{x['nome']}, dos {pl},")), 'humano')
    return quem == pov or pov.startswith('meio') and quem in ('humano', pov.split('-')[-1])


# ---------- TIRAR O FIO (a função pura da semente e do estado; nada grava) ----------
def tira(E, pid, ja=()):
    """o fio de pid: (registro, efeitos que o gravam). Os efeitos: o inimigo novo que nasce (se nenhum vivo casa), a prata dele (do lugar), a frente do fio e o registro no oculto.
    `ja`: os efeitos que vão antes no mesmo evento (as frentes e os ids que eles fazem nascer contam). Mesma semente e mesmo estado, mesmo fio."""
    import historia, tabelas_classes as TC
    p = E['gente'][pid]; C = (E.get('mundo') or {}).get('cronica') or []
    r = estado.sorte_fixa(E, f'fio|{pid}|{p["nome"]}')
    tipo = TF.DO_BERCO.get(berco(E, p), 'lenda')
    ms = historia.mestres(C); ls = [x for x in historia.lendas_mortas(C)]; cs = historia.casas_caidas((E.get('mundo') or {}).get('casas'))
    if tipo == 'mestre' and not ms: tipo = 'lenda'
    if tipo == 'casa' and not cs: tipo = 'lenda'
    lend_cls = {de_: k for k, de_, feito, t in TC.lendas_da_cronica(C) if t == 'mestre'}
    if tipo == 'mestre':
        x = r.choice(ms); ant = dict(nome=x['nome'], diz=f"o mestre {x['nome']}", ano=x['ano'], onde=x['onde'], peca=x['peca'], cat=x['cat'], classe=lend_cls.get(x['nome']))
    elif tipo == 'lenda':
        com = [x for x in ls if x.get('peca')] or ls
        com = [x for x in com if do_sangue(p, x)] or com      # (o jogador de magia) o antepassado é do povo dele: o elfo descendia de um anão
        if not com: return None, []
        x = r.choice(com); ant = dict(nome=x['nome'], diz=x['nome'], ano=x['ano'], onde=x['onde'], peca=x.get('peca'), feito=x['feito'], classe=None)
    else:
        k, c = r.choice(cs); ant = dict(nome=c['nome'][3:], diz=f"a casa dos {c['nome'][3:]}", ano=c['caiu'], onde=c.get('sede'), peca=None, casa=k, classe=None)
    if ant['onde'] not in E['lugares']: ant['onde'] = p['lugar']
    # A HERANÇA
    iid = item_da_peca(E, ant.get('peca')) if ant.get('peca') else None
    kinds = [(k, w) for k, w in TF.HERANCAS[tipo] if k != 'peça' or iid]
    hk = r.choices([k for k, _ in kinds], [w for _, w in kinds])[0] if kinds else 'selo'
    if hk == 'peça':
        it = E['itens']['itens'][iid]; heranca = dict(tipo='peça', nome=it['nome'], item=iid)
    else:
        mms = sorted(k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') == 'masmorra' and l.get('molde') in TF.GUARDADO_ONDE and not l.get('limpa'))
        mms = mms or sorted(k for k, l in E['lugares'].items() if isinstance(l, dict) and l.get('tipo') == 'masmorra')
        mid = r.choice(mms) if mms else None
        heranca = dict(tipo=hk, nome=TF.HERANCA_DIZ[hk].format(de=estado.de_nome(ant['diz'])), masmorra=mid)
    # O ERRO
    erros = sorted(k for k, e in TF.ERROS.items() if tipo in e['tipos']); ek = r.choice(erros); er = TF.ERROS[ek]
    # O HERDEIRO DO ERRO e as CAMADAS DO INIMIGO
    n = r.choices([a for a, _ in TF.INIMIGO_CAMADAS], [w for _, w in TF.INIMIGO_CAMADAS])[0]
    ef = []; inimigos = []; raiz = None
    familia = set((p.get('lacos') or {}).keys())
    fr = [(fid, f) for fid, f in sorted(((E.get('mundo') or {}).get('frentes') or {}).items()) if not f.get('fim') and f.get('molde') in er['frentes']]
    def dono_pessoa(f):
        d = f.get('dono')
        if d in E['gente']: return d
        k, _, v = str(d).partition(':')
        if k == 'casa':
            vs = [q for q, g in E['gente'].items() if g.get('casa') == v and g.get('estado') == 'vivo' and not g.get('jogador')]
            return max(vs, key=lambda q: (E['gente'][q]['nivel'], q)) if vs else None
        return None
    seq_p = 0
    for i in range(n):
        alvo = TF.forca_alvo(p['nivel'], i, n); lo, hi = alvo * TF.FAIXA[0], alvo * TF.FAIXA[1]
        def serve(q):
            g = E['gente'].get(q) or {}
            return g.get('estado') == 'vivo' and not g.get('jogador') and q not in familia and q not in inimigos and q != pid and g.get('papel') != 'criança' and lo <= g.get('nivel', 0) <= hi
        cand = []
        for fid, f in fr:
            q = dono_pessoa(f)
            if q and serve(q): cand.append((0, q, fid))
        cand += [(1, q, None) for q, g in sorted(E['gente'].items()) if serve(q) and g.get('papel') in er['papeis']]
        cand += [(2, q, None) for q, g in sorted(E['gente'].items()) if serve(q) and g.get('rival')]
        if cand:
            best = min(c[0] for c in cand); grupo = [c for c in cand if c[0] == best]; _, q, fid = r.choice(grupo)
            inimigos.append(q)
            if fid and raiz is None: raiz = fid
            continue
        q, e2 = _novo_inimigo(E, pid, er, alvo, r, fr, seq_p, list(ja) + ef); seq_p += 1; ef += e2; inimigos.append(q)
    # AS CINCO CAMADAS
    import regiao
    vivos = [(q, g) for q, g in sorted(E['gente'].items()) if isinstance(g, dict) and g.get('estado') == 'vivo' and not g.get('jogador') and not g.get('rival') and q not in inimigos
             and q not in familia and regiao.povoado(E, g.get('lugar')) and g.get('papel') != 'criança']
    quem = None
    for pp in TF.LEMBRA_PAPEIS:
        xs = [(q, g) for q, g in vivos if g.get('papel') == pp]
        if xs:
            aqui = [x for x in xs if x[1]['lugar'] == ant['onde']] or xs
            quem = max(aqui, key=lambda x: (x[1].get('idade') or 0, x[0]))[0]; break
    if quem is None and vivos: quem = max(vivos, key=lambda x: (x[1].get('idade') or 0, x[0]))[0]
    inv = ant['onde'] if regiao.povoado(E, ant['onde']) else (__import__('noticias').origem(E, ant['onde']) or p['lugar'])
    forja = tipo == 'mestre' or berco(E, p) == 'forja'
    camadas = [dict(k='lembra', quem=quem, onde=(E['gente'].get(quem) or {}).get('lugar')), dict(k='investiga', onde=inv, contra=TF.INVESTIGA_CONTRA),
               dict(k='feito', cat=TF.FEITO_CAT) if forja else dict(k='limpa'), dict(k='lugar', contra=TF.LUGAR_CONTRA), dict(k='heranca')]
    # O RELÓGIO DO INIMIGO
    q0 = inimigos[0]; g0 = E['gente'].get(q0) or next(x[3] for x in ef if x[:2] == ['pessoa', 'nasce'] and x[2] == q0)
    import frentes
    fid, fe = frentes.registro(E, 'fio', q0, g0['lugar'], alvo=q0, cat=2, forca=r.randint(*TF.FORCA), mais=dict(fio=pid), ja=list(ja) + ef)
    ef += fe
    F = dict(pid=pid, dia=E['relogio']['dia'], tipo=tipo, berco=berco(E, p), antepassado=ant, heranca=heranca, erro=dict(k=ek, diz=er['diz']), inimigos=inimigos,
             titulos=list(er['camadas'][-n:]), ativo=0, frente=fid, raiz=raiz, camadas=camadas, abertas=0, dias=[], perdido=None, tomada=None, desfeito=None, fim=None)
    ef.append(['mundo', 'oculto', chave(pid), 'poe', F])
    return F, ef


def _novo_inimigo(E, pid, er, alvo, r, fr, i, ja):
    """o herdeiro do erro que ninguém vivo é: nasce com a força certa (o nível do alvo), no lugar da frente que casa com o erro (ou na capital, ou numa cidade), com a prata
    que sai do lugar (a prata nunca nasce)"""
    import nomes, pessoas, talento, vila_teste, itens, regiao
    N = nomes.Nomes(r, usados=[g['nome'] for g in E['gente'].values()])
    nome = N.gente('humano'); q = 'fio_' + nomes._sem_acento(nome).replace(' ', '_')
    while q in E['gente']: q += '_'
    pov = regiao.povoados(E)
    cid = [k for k in pov if E['lugares'][k]['tipo'] in ('capital', 'cidade')]
    lid = (fr[0][1]['onde'] if fr and fr[0][1].get('onde') in E['lugares'] and regiao.povoado(E, fr[0][1]['onde']) else None) or (r.choice(sorted(cid)) if cid else r.choice(sorted(pov)))
    papel = er['papeis'][0]; nivel = max(5, int(alvo))
    fam = r.choice(['espada', 'machado', 'lança', 'maça']); mao = 8 if nivel >= 60 else 6 if nivel >= 30 else 4
    at = pessoas.padrao(nome, nivel, molde='guerreiro')['atributos']
    reg = talento.nasce(E, q, dict(nome=nome, nivel=nivel, atributos=at, lugar=lid, grau_oficio='mestre' if nivel >= 40 else 'oficial', maestria={fam: mao}, treino=vila_teste.treino_da_mao({fam: mao}),
                                   moedas=0, sobre=er['camadas'][min(i, len(er['camadas']) - 1)], papel=papel, marca=dict(fio_de=pid)))
    s0 = E['itens']['seq'] + sum(1 for x in ja if list(x[:2]) == ['item', 'nasce'])
    cat = 3 if nivel >= 60 else 2 if nivel >= 30 else 1
    prata = int(min(E['lugares'][lid]['estoque'].get('prata', 0) * TF.PRATA_NOVO[0], TF.PRATA_NOVO[1]))
    ef = [['pessoa', 'nasce', q, reg], ['item', 'nasce', itens.item('arma', cat, f"{fam.capitalize()} de {nome}", familia=fam, dono=q)], ['item', f'i{s0 + 1:04d}', 'uso', 'poe', 'arma']]
    if prata > 0: ef += [['estoque', lid, 'prata', 'soma', -prata], ['pessoa', q, 'moedas', 'soma', prata]]
    return q, ef


# ---------- as chaves e o que cada camada dá ----------
def inimigo(E, F): return F['inimigos'][min(F['ativo'], len(F['inimigos']) - 1)]


def pista(E, F):
    """a pista da próxima camada, em palavras do mundo (o que o personagem vê; nada de número nem do nome do inimigo antes da terceira)"""
    k = F['abertas']
    if F.get('fim'): return 'o fio está fechado' + (': a herança está na sua mão' if F['fim'] == 'heranca' else ': o erro foi desfeito')
    c = F['camadas'][k]; lo, quem = onde_heranca(E, F)
    if c['k'] == 'lembra':
        q = c.get('quem'); g = E['gente'].get(q) or {}
        if g.get('estado') == 'vivo':
            import gente; v = gente.opiniao(E, q, F.get('pid') or estado.eu(E))[0]      # (a equipe, a estrada) quem anda até lá sabe antes que ela não vai falar
            return f"{g['nome']} {estado.em(E, g['lugar'])} conheceu gente do seu sangue, e lembra" + ('' if v >= TF.LEMBRA_OPINIAO else f", mas {gente.diz(v)}, e assim não conta: um presente ou um favor desfaz a mágoa")
        return f"quem lembrava do seu sangue morreu {estado.em(E, c.get('onde'))}: o que ele deixou ainda está lá" if c.get('onde') in E['lugares'] else 'quem lembrava do seu sangue morreu'
    if c['k'] == 'investiga': return f"o que restou {estado.de_nome(F['antepassado']['diz'])} está {estado.em(E, c['onde'])}"
    if c['k'] == 'feito': return f"só quem forja uma peça {['Comum', 'Incomum', 'Rara', 'Épica'][c['cat']]} ou melhor lê o que {F['antepassado']['diz']} deixou escrito na obra"
    if c['k'] == 'limpa': return 'o resto da história está no fundo de uma masmorra: limpe uma, e ela fala'
    if c['k'] == 'lugar': return f"a herança está {estado.em(E, lo)}" + (f", com {_nm(E, quem)}" if quem else '') if lo in E['lugares'] else 'a herança se perdeu de vista'
    return f"tome a herança ({F['heranca']['nome']})" + (f": está com {_nm(E, quem)}" if quem else f" ({estado.em(E, lo)})" if lo in E['lugares'] else '')


def _no_lugar(E, pid, lid):
    if lid not in E['lugares']: return False
    o = estado.onde(E, pid); lo = E['lugares'].get(o) or {}
    m = lo.get('masmorra') if lo.get('tipo') == 'sala' else o
    return o == lid or m == lid or (E['lugares'][lid].get('tipo') == 'masmorra' and o in (E['lugares'][lid].get('vizinhos') or []))


def chave_auto(E, F):
    """a camada de agora se abre sozinha pelo estado? (o feito, a masmorra limpa, a herança na mão, o erro desfeito)"""
    pid = F['pid']; k = F['abertas']
    if k >= TF.CAMADAS or F.get('fim'): return False
    c = F['camadas'][k]; desde = F['dias'][-1] if F['dias'] else F['dia']
    if c['k'] == 'feito':
        s0 = c.get('seq0', 0)
        return any(it.get('feito_por') == pid and it.get('cat', 0) >= c['cat'] and it.get('tipo') != 'nucleo' and int(i[1:]) > s0 for i, it in E['itens']['itens'].items() if i[1:].isdigit())
    if c['k'] == 'limpa':
        return any(isinstance(l, dict) and l.get('tipo') == 'masmorra' and isinstance(l.get('limpa'), dict) and pid in (l['limpa'].get('quem') or []) and (l['limpa'].get('dia') or 0) >= desde
                   for l in E['lugares'].values())
    if c['k'] == 'heranca':
        if F.get('desfeito'): return True
        h = F['heranca']
        if h.get('item'): return (E['itens']['itens'].get(h['item']) or {}).get('dono') == pid
        l = E['lugares'].get(h.get('masmorra')) or {}
        return isinstance(l.get('limpa'), dict) and not F.get('tomada') and (pid in (l['limpa'].get('quem') or []) or _no_lugar(E, pid, h.get('masmorra')))
    return False


def abre_ef(E, F):
    """os efeitos de abrir a camada de agora: o registro, o passo que o inimigo perde (e a raiz), e o que ela dá. (efeitos, linhas da mesa)"""
    import dons
    pid = F['pid']; p = E['gente'][pid]; k = F['abertas']; c = F['camadas'][k]; ant = F['antepassado']; dia = E['relogio']['dia']
    G = dict(F, abertas=k + 1, dias=F['dias'] + [dia]); ef = []; L = []
    if k + 1 < TF.CAMADAS and G['camadas'][k + 1]['k'] == 'feito':
        G['camadas'] = [dict(x) for x in G['camadas']]; G['camadas'][k + 1]['seq0'] = E['itens']['seq']      # o feito conta da obra que nasce depois desta camada
    for fid in (F.get('frente'), F.get('raiz')):
        f = ((E['mundo'].get('frentes') or {}).get(fid) or {}) if fid else {}
        if f and not f.get('fim') and f.get('passo', 0) > 0: ef.append(['mundo', 'frentes', fid, 'passo', 'soma', -1])
    if k == 0:
        L.append(f"A PRIMEIRA CAMADA DO FIO: você descende {estado.de_nome(ant['diz'])}" + (f" ({__import__('historia_publica').limpa(ant['feito']).rstrip('.')})" if ant.get('feito') else f", que fez {ant['peca']}" if ant.get('peca') else '') + f". O erro: {F['erro']['diz']}.")
        if F['camadas'][2]['k'] == 'feito' or F.get('berco') == 'forja':
            cur = (p.get('marca') or {}).get('prep_receita')
            if not isinstance(cur, int) or cur < TF.RECEITA_CAT: ef.append(['pessoa', pid, 'marca.prep_receita', 'poe', TF.RECEITA_CAT]); L.append(f"a receita do mestre: o preparo da receita até o {['Comum', 'Incomum', 'Raro', 'Épico'][TF.RECEITA_CAT]}")
        else:
            ef += dons.fama(E, pid, TF.FAMA_CAMADA); L.append('os da casa contam a história: a fama sobe')
    elif k == 1:
        lo, quem = onde_heranca(E, F)
        L.append(f"A SEGUNDA CAMADA: {F['heranca']['nome']} {'estão' if F['heranca'].get('tipo') in ('selo', 'tumulo') else 'está'} " + (f"com {_nm(E, quem)}, " if quem else '') + (estado.em(E, lo) if lo in E['lugares'] else 'perdida'))
    elif k == 2:
        q = inimigo(E, F); g = E['gente'].get(q) or {}
        L.append(f"A TERCEIRA CAMADA: o herdeiro do erro tem nome: {g.get('nome', q)}" + (f", {estado.em(E, g['lugar'])}" if g.get('estado') == 'vivo' else ' (e já morreu)') + (f" ({F['titulos'][F['ativo']]})" if F.get('titulos') else ''))
    elif k == 3:
        x = dons.alcunha(E, pid, 'fio', estado.onde(E, pid), ja=ef, texto=f"{p['nome']} é do sangue {estado.de_nome(ant['diz'])}", de=('de ' + ant['nome']) if F['tipo'] != 'casa' else ant['diz'].replace('a casa ', ''))
        ef += x; L.append('A QUARTA CAMADA: o nome do antepassado anda com você' + (' (uma alcunha)' if x else ''))
    else:
        h = F['heranca']; L.append(f"A QUINTA CAMADA: {'o erro está desfeito' if F.get('desfeito') and not chave_heranca_mao(E, F) else 'a herança na sua mão'}")
        if h.get('item') and (E['itens']['itens'].get(h['item']) or {}).get('dono') == pid:
            it = E['itens']['itens'][h['item']]
            if F['tipo'] == 'mestre' and not it.get('legado'):
                ef.append(['item', h['item'], 'legado', 'poe', dict(tecnica=TF.LEGADO_TECNICA, de=ant['diz'], **({'classe': ant['classe']} if ant.get('classe') else {}))])
                L.append(f"{it['nome']} acorda para o sangue: leva o legado {estado.de_nome(ant['diz'])} (a Roda, em 5 lutas de verdade com ela)")
            ef.append(['item', h['item'], 'historia', 'junta', f"Dia {dia}: voltou ao sangue {estado.de_nome(ant['diz'])} ({p['nome']})"])
        elif h['tipo'] == 'bigorna' and not F.get('tomada'):
            l = E['lugares'][p['lugar']]; cur = (l.get('preparo') or {}).get('bigorna') if isinstance(l.get('preparo'), dict) else None
            if not isinstance(cur, int) or cur < TF.BIGORNA_CAT: ef.append(['lugar', p['lugar'], 'preparo.bigorna', 'poe', TF.BIGORNA_CAT]); L.append(f"a bigorna do mestre vai para a forja {estado.de(E, p['lugar'])} (o preparo da bigorna até o Épico)")
        elif h['tipo'] in ('selo', 'tumulo') and not F.get('tomada'):
            ef += dons.fama(E, pid, TF.FAMA_GUARDADO); L.append('o nome do sangue volta a correr: a fama sobe')
        if F.get('desfeito'): ef += dons.fama(E, pid, TF.FAMA_DESFEITO)
        if ant.get('classe'):
            fs = list((p.get('marca') or {}).get('feitos_classe') or [])
            if ant['classe'] not in fs: ef.append(['pessoa', pid, 'marca.feitos_classe', 'poe', fs + [ant['classe']]]); L.append(f"a chave do legado {estado.de_nome(ant['diz'])} fecha (o Legatário da Bigorna dele: `classe.py ver`)")
        G['fim'] = 'heranca' if not F.get('desfeito') or chave_heranca_mao(E, F) else 'desfeito'
    ef.append(['mundo', 'oculto', chave(pid), 'poe', G])
    return ef, L


def chave_heranca_mao(E, F):
    h = F['heranca']
    return bool(h.get('item') and (E['itens']['itens'].get(h['item']) or {}).get('dono') == F['pid'])


def confere(E, pid):
    """abre as camadas que o estado já fecha (o feito, a masmorra, a herança na mão, o erro desfeito), uma por evento, em ordem. Devolve as linhas da mesa."""
    L = []
    while True:
        F = de(E, pid)
        if not F or not chave_auto(E, F): return L
        ef, l = abre_ef(E, F); estado.aplica(E, 'fio', ef, onde=estado.onde(E, pid), quem=[pid], texto=f"o fio de {E['gente'][pid]['nome']}: a camada {F['abertas'] + 1} abre"); L += l


def investigar(E, pid):
    """a próxima camada onde ela pede a pessoa ou o lugar: 1 bloco. Quem lembra conta (a opinião dele sobre o personagem de 0 para cima); o lugar, Percepção contra a dureza."""
    import ato, teste, gente, atributos
    p = estado.presente(E, pid, 'investigar o fio'); F = de(E, pid) or sys.exit(f"{p['nome']} não tem fio (a entrada do peso: `python3 peso.py entrada`)")
    if F.get('fim'): sys.exit('o fio já está fechado')
    k = F['abertas']; c = F['camadas'][k]
    if c['k'] in ('feito', 'limpa', 'heranca'): sys.exit(f"esta camada não se investiga: {pista(E, F)}")
    if c['k'] == 'lembra':
        q = c.get('quem'); g = E['gente'].get(q) or {}
        if g.get('estado') == 'vivo':
            if estado.onde(E, pid) != g['lugar']: sys.exit(f"{g['nome']} está {estado.em(E, g['lugar'])}")
            v, pq = gente.opiniao(E, q, pid)
            if v < TF.LEMBRA_OPINIAO: sys.exit(f"{g['nome']} não quer falar com você: {gente.diz(v)}" + (f" ({pq[0]})" if pq else '') + f". Um presente (`gente.py presente {q} PRATA`) ou um favor desfaz a mágoa, e aí ela conta")
            ef, L = abre_ef(E, F); ef += __import__('porta').ouviu(E, pid)      # (a equipe, porta) o pedido do fio na caixa se fecha com a conversa
            ato.passa(E, pid, 1, 'investigar', esforco='leve', texto=f"{p['nome']} ouve {g['nome']} contar do passado", mais=lambda i: ef if i == 0 else [])
            return [f"{g['nome']} conta o que lembra{__import__('porta').de_quem(E, c)}."] + L      # (a equipe, porta) quem ouviu de outro diz de quem
        lid = c.get('onde')                                 # quem lembrava morreu: o que ele deixou (a investigação no lugar dele)
        if not _no_lugar(E, pid, lid): sys.exit(pista(E, F))
        contra = T.cd(TF.INVESTIGA_CONTRA)
    elif c['k'] == 'investiga':
        lid = c['onde']
        if not _no_lugar(E, pid, lid): sys.exit(pista(E, F))
        contra = T.cd(c.get('contra', TF.INVESTIGA_CONTRA))
    else:
        lid, quem = onde_heranca(E, F)
        if not _no_lugar(E, pid, lid): sys.exit(pista(E, F))
        contra = T.cd(c.get('contra', TF.LUGAR_CONTRA))
    rr = teste.rola(E, 'investigar o fio', 'Percepção', contra, mais=atributos.por_cima(E, p, 'Inteligência'))
    ef, L = abre_ef(E, F) if rr['passou'] else ([], [])
    ato.passa(E, pid, 1, 'investigar', esforco='leve', texto=f"{p['nome']} procura o que o sangue deixou {estado.em(E, lid)}", mais=lambda i: ef if i == 0 else [])
    return [f"Investigou ({rr['total']} contra {contra}): " + ('achou.' if rr['passou'] else 'não achou nada de novo.')] + L + confere(E, pid)


# ---------- o relógio do inimigo: o que cada passo faz (os verbos da frente do fio; frentes._efeitos os chama) ----------
def verbo(E, fid, f, qual, rs, ja=()):
    """(efeitos, textos) do passo do inimigo. O que ele leva sai de alguém: o metal sai do lugar (ele paga), o aprendiz muda de mestre, a prata dos capangas é dele,
    o amigo é levado, a herança muda de mão. O que não cabe fica de fora (o morto não compra nada)."""
    import mercado, regiao, gente, dons
    pid = f.get('fio'); F = de(E, pid); q = f.get('dono'); g = E['gente'].get(q) or {}; eu = E['gente'].get(pid) or {}
    if not F or g.get('estado') != 'vivo' or eu.get('estado') != 'vivo': return [], []
    lid = eu['lugar']; ef = []; txt = []
    if qual == 'compra':
        est = E['lugares'][lid]['estoque']; n = int(est.get('metal:0', 0) * TF.COMPRA); pr = max(1, mercado.preco(E, lid, 'metal:0'))
        n = min(n, int(g.get('moedas', 0) // pr)); v = int(n * pr)
        if n > 0: ef += [['estoque', lid, 'metal:0', 'soma', -n], ['pessoa', q, 'carga.metal:0', 'soma', n], ['pessoa', q, 'moedas', 'soma', -v], ['estoque', lid, 'prata', 'soma', v]]; txt.append(f"{n} de metal sai {estado.de(E, lid)}")
    elif qual == 'aprendiz':
        aps = sorted(k for k, x in E['gente'].items() if isinstance(x, dict) and x.get('estado') == 'vivo' and x.get('papel') == 'aprendiz' and x.get('lugar') == lid and not x.get('jogador') and k not in (eu.get('lacos') or {}))
        if aps:
            a = rs.choice(aps); ef += [['pessoa', a, 'lugar', 'poe', g['lugar']], ['pessoa', a, f'lacos.{q}', 'poe', 'mestre'], ['pessoa', q, f'lacos.{a}', 'poe', 'aprendiz']]; txt.append(f"{_nm(E, a)} foi embora")
    elif qual == 'preco':
        es = sorted(regiao.estradas(E, lid))
        if es:
            e = es[0][0]; b = E['lugares'][e].get('bando', 0); n = min(TF.PRECO_BANDO, R.BANDO_TETO - b); v = int(min(TF.PRECO_PRATA, g.get('moedas', 0)))
            if n > 0: ef.append(['lugar', e, 'bando', 'soma', n])
            if v > 0: ef += [['pessoa', q, 'moedas', 'soma', -v], ['estoque', e, 'prata', 'soma', v]]
    elif qual == 'amigo':
        cands = [(gente.afeto(E, k, pid)[0], k) for k, x in E['gente'].items() if isinstance(x, dict) and x.get('estado') == 'vivo' and not x.get('jogador') and k != q and k not in F['inimigos']
                 and gente.afeto(E, k, pid)[0] >= 40 and x.get('lugar') != g['lugar']]
        if cands:
            a = max(cands)[1]; ef += [['pessoa', a, 'lugar', 'poe', g['lugar']]] + gente.lembra(E, a, q, 'me levou à força', -4); txt.append(f"{_nm(E, a)} sumiu")
    elif qual == 'toma':
        h = F['heranca']; it = E['itens']['itens'].get(h.get('item')) if h.get('item') else None
        if it is not None and it.get('dono') != pid: ef.append(['item', h['item'], 'dono', 'poe', q]); ef.append(['item', h['item'], 'historia', 'junta', f"Dia {E['relogio']['dia']}: tomada por {g['nome']}"])
        elif it is None and not F.get('fim'): ef.append(['mundo', 'oculto', chave(pid), 'poe', dict(F, tomada=E['relogio']['dia'])])
    elif qual == 'fecha':
        ef += dons.fama(E, q, TF.DESFECHO_FAMA)
        G = next((x[4] for x in ja if list(x[:3]) == ['mundo', 'oculto', chave(pid)]), F); ef.append(['mundo', 'oculto', chave(pid), 'poe', dict(G, perdido=E['relogio']['dia'])])
    return ef, txt


def inimigo_caiu(E, fid):
    """o dono da frente do fio caiu: a camada seguinte do inimigo (a frente nova, que começa dois passos atrás de onde a outra estava), ou o erro desfeito"""
    import frentes
    f = frentes.todas(E).get(fid) or {}; pid = f.get('fio'); F = de(E, pid)
    if not F or F.get('frente') != fid: return
    vivos = [i for i in range(F['ativo'] + 1, len(F['inimigos'])) if (E['gente'].get(F['inimigos'][i]) or {}).get('estado') == 'vivo']
    if vivos:
        i = vivos[0]; q = F['inimigos'][i]; r = estado.sorte(E, f'fio|{pid}|camada|{i}')
        nf, ef = frentes.registro(E, 'fio', q, E['gente'][q]['lugar'], alvo=q, cat=2, forca=r.randint(*TF.FORCA) + i, mais=dict(fio=pid))
        reg = ef[1][4]; reg['passo'] = max(0, f.get('passo', 0) - 2)
        ef.append(['mundo', 'oculto', chave(pid), 'poe', dict(F, ativo=i, frente=nf)])
        estado.aplica(E, 'fio', ef, onde=E['gente'][q]['lugar'], texto=f"o herdeiro do erro caiu; atrás dele, outro (a camada {i + 1} do inimigo: segredo do Mestre)")
    else:
        estado.aplica(E, 'fio', [['mundo', 'oculto', chave(pid), 'poe', dict(F, desfeito=E['relogio']['dia'])]], texto='o último herdeiro do erro caiu: o erro está desfeito (segredo do Mestre)')
    if pid in E['gente'] and E['gente'][pid].get('estado') == 'vivo': confere(E, pid)


# ---------- os ganchos do mundo ----------
def virada(E):
    if not tem(E) or not vale(E): return
    eu = estado.eu(E); F = de(E, eu) if eu else None
    if not F: return
    f = (E['mundo'].get('frentes') or {}).get(F['frente']) or {}
    if not F.get('fim') and not F.get('desfeito') and f.get('fim') == 'desfecho' and (E['gente'].get(inimigo(E, F)) or {}).get('estado') != 'vivo':
        inimigo_caiu(E, F['frente'])                        # o dono morto depois do desfecho (a frente já não barra): a camada seguinte, ou o erro desfeito
    if E['gente'][eu]['estado'] == 'vivo' and de(E, eu): confere(E, eu)


def voce(E):
    """(no Você da MESA) o fio, até onde o personagem sabe: as camadas abertas e a pista da próxima. Nada do relógio, nada do nome do inimigo antes da terceira."""
    eu = estado.eu(E); F = de(E, eu) if eu and tem(E) else None
    if not F or E['gente'][eu]['estado'] != 'vivo': return []
    return [f"**O fio** (`fio.py ver`): {F['abertas']} de {TF.CAMADAS} camadas · {pista(E, F)}" + (f".{x}" if (x := aqui(E, eu, F)) else '')]


def so_mestre(E):
    eu = estado.eu(E); F = de(E, eu) if eu and tem(E) else None
    if not F: return []
    f = ((E['mundo'].get('frentes') or {}).get(F['frente']) or {}); q = inimigo(E, F); c = F['camadas'][min(F['abertas'], TF.CAMADAS - 1)]
    return [f"o fio: {F['antepassado']['diz']} · erro {F['erro']['k']} · o inimigo {_nm(E, q)} ({F['ativo'] + 1}/{len(F['inimigos'])}), relógio {f.get('passo', '?')}/6"
            + (f" · a próxima chave: {c['k']}" if not F.get('fim') else f" · fechado ({F['fim']})") + (' · PERDIDO' if F.get('perdido') else '')]


def onde_pista(E, F):
    """(o jogador de guerra) o lugar para onde a pista aponta (None se ela não é de um lugar)"""
    if F.get('fim') or F['abertas'] >= len(F['camadas']): return None
    c = F['camadas'][F['abertas']]; g = E['gente'].get(c.get('quem')) or {}
    return (g.get('lugar') if g.get('estado') == 'vivo' else c.get('onde')) if c['k'] == 'lembra' else c.get('onde') if c['k'] == 'investiga' else onde_heranca(E, F)[0] if c['k'] == 'lugar' else None


def aqui(E, pid, F):
    """(o jogador de ofício) quem já está no lugar que a pista diz lê a ordem que abre a camada, o preço e a chance (o mesmo número do dado); ou, se quem lembra está ali, a conversa. Fora do lugar, nada"""
    if not F or F.get('fim') or F['abertas'] >= len(F['camadas']): return ''
    c = F['camadas'][F['abertas']]; p = E['gente'][pid]; lid = onde_pista(E, F)
    if c['k'] not in ('lembra', 'investiga', 'lugar') or not lid: return ''
    g = E['gente'].get(c.get('quem')) or {}
    if c['k'] == 'lembra' and g.get('estado') == 'vivo': return f" {g['nome']} está aqui: `fio.py investigar` (1 bloco de conversa)." if estado.onde(E, pid) == g['lugar'] else ''
    if not _no_lugar(E, pid, lid): return ''
    import atributos, corpo
    a = p['atributos']['Percepção']; contra = T.cd(c.get('contra', TF.LUGAR_CONTRA) if c['k'] == 'lugar' else c.get('contra', TF.INVESTIGA_CONTRA) if c['k'] == 'investiga' else TF.INVESTIGA_CONTRA)
    x = T.chance_teste(contra - T.bonus(a) - corpo.pena(p, estado.agora(E)) - atributos.por_cima(E, p, 'Inteligência'), a)
    return f" Você está no lugar: `fio.py investigar` (1 bloco; Percepção contra {contra}: {x:.0%}; quem falha tenta de novo noutro bloco)."


def ver(E, pid):
    F = de(E, pid)
    if not F: return 'não há fio (a entrada do peso: `python3 peso.py entrada`).'
    L = [f"O FIO DE {E['gente'][pid]['nome'].upper()}: {F['abertas']} de {TF.CAMADAS} camadas abertas."]
    for i in range(F['abertas']): L.append(f"  {i + 1}. {TF.DA[i]}" + (f": {F['antepassado']['diz']}; o erro: {F['erro']['diz']}" if i == 0 else
                                          f": {F['heranca']['nome']}, {estado.em(E, onde_heranca(E, F)[0]) if onde_heranca(E, F)[0] in E['lugares'] else 'perdida'}" if i == 1 else
                                          f": {_nm(E, inimigo(E, F))}" if i == 2 else ''))
    r = __import__('viagem').rota(E, estado.onde(E, pid), onde_pista(E, F)); L.append(f"A pista: {pista(E, F)}." + (f" Vai-se {r}." if r else '') + aqui(E, pid, F))
    return '\n'.join(L)


def mestre(E, pid):
    F = de(E, pid)
    if not F: return 'não há fio.'
    a = F['antepassado']; lo, quem = onde_heranca(E, F); f = ((E['mundo'].get('frentes') or {}).get(F['frente']) or {})
    L = [f"SÓ O MESTRE — O FIO DE {E['gente'][pid]['nome'].upper()} (tirado no Dia {F['dia']}; o berço: {F.get('berco') or '?'}; o tipo: {TF.TIPO_DIZ[F['tipo']]})",
         f"O ANTEPASSADO: {a['diz']} (ano {a['ano']}, {_lug(E, a['onde'])})" + (f"; fez {a['peca']}" if a.get('peca') else '') + (f"; o feito: {a['feito']}" if a.get('feito') else '')
         + (f"; É O MESTRE DO LEGATÁRIO ({a['classe']}): a quinta camada fecha a chave do legado" if a.get('classe') else ''),
         f"A HERANÇA: {F['heranca']['nome']} ({F['heranca']['tipo']}) · hoje: " + (f"com {_nm(E, quem)} [{quem}], " if quem else '') + (_lug(E, lo) if lo else 'perdida') + (' · TOMADA pelo inimigo' if F.get('tomada') else ''),
         f"O ERRO: {F['erro']['k']}: {F['erro']['diz']}",
         'AS CAMADAS DO INIMIGO: ' + ' → '.join(f"{i + 1}. {_nm(E, q)} [{q}] ({F['titulos'][i] if i < len(F.get('titulos') or []) else ''}; nível {(E['gente'].get(q) or {}).get('nivel', '?')}, "
                                                f"{(E['gente'].get(q) or {}).get('estado', '?')}, {_lug(E, (E['gente'].get(q) or {}).get('lugar'))})" + (' ← agora' if i == F['ativo'] else '') for i, q in enumerate(F['inimigos'])),
         f"O RELÓGIO: a frente {F['frente']}, passo {f.get('passo', '?')} de 6, força {f.get('forca', '?')}" + (f" · a raiz do erro: a frente {F['raiz']} ({(E['mundo']['frentes'].get(F['raiz']) or {}).get('nome')})" if F.get('raiz') else '')
         + (f" · PERDIDO no Dia {F['perdido']} (só o erro desfeito, ou a herança tirada do inimigo, fecha a quinta)" if F.get('perdido') else '') + (f" · DESFEITO no Dia {F['desfeito']}" if F.get('desfeito') else ''),
         'AS CINCO CAMADAS (a chave · o que dá):']
    for i, c in enumerate(F['camadas']):
        ch = {'lembra': lambda: f"{_nm(E, c.get('quem'))} [{c.get('quem')}] conta, se a opinião sobre o personagem for {TF.LEMBRA_OPINIAO} ou mais (onde mora: `fio.py investigar`)",
              'investiga': lambda: f"investigar {estado.em(E, c['onde'])}: Percepção contra {c.get('contra')}",
              'feito': lambda: f"forjar uma peça {['Comum', 'Incomum', 'Rara', 'Épica'][c['cat']]} ou melhor depois da segunda camada",
              'limpa': lambda: 'limpar uma masmorra depois da segunda camada',
              'lugar': lambda: f"investigar onde a herança está: Percepção contra {c.get('contra')}",
              'heranca': lambda: 'a herança na mão' + (' (a masmorra limpa, com ele nela)' if not F['heranca'].get('item') else '') + ', ou o erro desfeito (as camadas do inimigo mortas)'}[c['k']]()
        L.append(f"  {'[aberta, Dia ' + str(F['dias'][i]) + '] ' if i < F['abertas'] else ''}{i + 1}. {ch} · dá: {TF.DA[i]}")
    L.append(f"A PISTA QUE ELE VÊ: {pista(E, F)}")
    return '\n'.join(L)


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'investigar', 'mestre'): print(__doc__); sys.exit()
    a = __import__('sombra').palavras('fio', a, {})      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    E = estado.carrega(); eu = estado.eu(E) or sys.exit('não há personagem')
    if a[0] == 'ver': L = confere(E, eu); print('\n'.join(L + [ver(E, eu)])); estado.grava(E) if L else None
    elif a[0] == 'investigar': print('\n'.join(investigar(E, eu))); estado.grava(E)
    else: print(mestre(E, eu))
