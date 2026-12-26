#!/usr/bin/env python3
"""pecas.py — MOTOR 10, A PARTE 2, FASE 5a: AS PEÇAS DO MUNDO (o contrato: projeto/etapa_efeitos/DESENHO.md, 4.6 e 4.7; os números: tabelas_pecas.py; a regra: o
capítulo 35, rascunho em projeto/etapa_pecas/regras_pecas.md; o banco: provas_pecas.py, MU1 a MU5).

AS PEÇAS DA HISTÓRIA ganham efeitos PELA SEMENTE (função pura da semente e do nome: efeitos_da_semente): tantos quanto o teto de efeitos da categoria, o primeiro do TEMA DO
NOME, os outros entre os que cabem; da Lendária para cima, também o PODER DE LENDA do tema (fora do teto: é o apelão de regra da peça). Nunca cheio, nunca efeito com preço.
No mundo de verdade, SÓ PELA ENTRADA (uma vez por save; a segunda recusa): o marco no mundo.oculto, os efeitos das peças da história e o tesouro que já jaz nas masmorras e
nos covis (a chance da categoria, rolagem oculta), num evento só ("entrada"). A saída inteira vai a saidas/entrada_pecas.txt (SÓ O MESTRE). O mundo que passou pela entrada
vive pela regra: o tesouro novo nasce com efeito, o rival que forja e o ferreiro do mundo rolam a Lei do Valor com a faixa e escolhem sozinhos, a loja escolhe ao comprar.
O mundo gerado (gera.py) e os bancos velhos não mudam sem a entrada.

  python3 pecas.py entrada            (o Mestre, uma vez) a entrada das peças do mundo neste save
  python3 pecas.py ver                SÓ O MESTRE: as peças da história com o que cada uma tem (ou teria, antes da entrada)
  python3 pecas.py semente ITEM       SÓ O MESTRE: o que a semente dá a uma peça da história (só olha; não grava)
"""
import hashlib, os, random, sys
import tabelas as T
import tabelas_efeitos as TE
import tabelas_oficio as TO
import tabelas_pecas as TP
import estado


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(TP.MARCO) is not None


# ---------- o tema do nome ----------
def tema(nome):
    """o tema da peça pelo nome ("Martelo da Aurora" → 'aurora'), ou None"""
    if not isinstance(nome, str): return None
    n = nome.strip().lower()
    for t, x in TP.TEMAS.items():
        if any(n.endswith(' ' + w.lower()) for w in x['nomes']): return t
    return None


def da_historia(it):
    """a peça alta da história: Épica ou melhor, de luta, com o nome de um tema e a história em anos (a crônica: "Ano 1060: ..."); a peça forjada hoje (o sinete, o Dia) não é"""
    return (isinstance(it, dict) and it.get('tipo') in TE.PECAS_LUTA and isinstance(it.get('cat'), int) and it['cat'] >= TP.HISTORIA_DESDE and tema(it.get('nome')) is not None
            and any(str(h).startswith('Ano ') for h in it.get('historia') or []))


def _rng(semente, *chave):
    h = hashlib.sha256('|'.join(['pecas', str(semente)] + [str(x) for x in chave]).encode()).digest()
    return random.Random(int.from_bytes(h[:8], 'big'))


def _cabe(k, it):
    """o efeito cabe na peça pela porta da categoria dela (sem degrau, sem cheio), não é defeito, não é dos de antes, não é apelão de regra"""
    return k in TE.EFEITOS and not TE.escolhe_nao(k) and not TE.apelao_de_regra(k) and TE.cabe(k, it['tipo'], it['cat'], it.get('familia'), material=it.get('material')) is None


# ---------- A HISTÓRIA PELA SEMENTE (4.7): função pura ----------
def efeitos_da_semente(semente, it):
    """os efeitos que a semente dá a esta peça da história: [{chave, contra?}] (o primeiro do tema; os outros na ordem da semente, até o teto de efeitos; da Lendária para
    cima, o poder de lenda por último). Função PURA da semente e do nome (e do tipo, da arma e da categoria que o nome carrega): mesma semente, mesmos efeitos."""
    t = tema(it.get('nome'))
    if t is None or it.get('tipo') not in TE.PECAS_LUTA or not isinstance(it.get('cat'), int) or it['cat'] < TP.HISTORIA_DESDE: return []
    r = _rng(semente, it['nome']); n = TO.efeitos_max(it['cat']); out = []
    primeiro = next((k for k in TP.TEMAS[t]['efeitos'] if _cabe(k, it)), None)
    if primeiro: out.append(primeiro)
    resto = sorted(k for k in TE.EFEITOS if _cabe(k, it) and k not in out and not TE.EFEITOS[k].get('var')); r.shuffle(resto)      # (variedade) o que a história já tem não muda
    for k in resto:
        if len(out) >= n: break
        if k == 'critico' and any(isinstance(e, dict) and e.get('chave') == 'critico_19' for e in it.get('efeitos') or []): continue
        out.append(k)
    efs = [dict(chave=k, **({'contra': r.choice(TP.CONTRA_HISTORIA)} if k == 'cacadora' else {})) for k in out]
    if it['cat'] >= TP.LENDA_DESDE: efs.append(dict(chave=TP.lenda_de(t)))
    return efs


# ---------- O TESOURO (4.7): a chance da categoria, rolagem oculta ----------
def tesouro(E, it, chave):
    """a peça do tesouro (masmorra e dragão) que nasce: Rara ou melhor, com a chance da categoria, sai com um efeito (dois da Única para cima), nunca apelão de regra. O dado é
    à parte do dado da masmorra (estado.sorte_fixa: a semente e a chave), para o resto da masmorra ser o mesmo. Devolve a peça (com os efeitos, se ganhou). Sem a entrada: a peça."""
    if not vale(E) or it.get('tipo') not in TE.PECAS_LUTA or it.get('cat', 0) < min(TP.TESOURO_CHANCE) or it.get('efeitos'): return it
    r = estado.sorte_fixa(E, f'tesouro|{chave}')
    if r.random() >= TP.TESOURO_CHANCE.get(it['cat'], 1.0): return it
    cabem = sorted(k for k in TE.EFEITOS if _cabe(k, it)); r.shuffle(cabem)
    efs = [dict(chave=k, **({'contra': r.choice(TP.CONTRA_HISTORIA)} if k == 'cacadora' else {})) for k in cabem[:min(TP.TESOURO_EFEITOS.get(it['cat'], 1), TO.efeitos_max(it['cat']))]]
    it = dict(it, efeitos=list(it.get('efeitos') or []) + efs)
    return it


def tesouro_ja(E, it):
    """o tesouro que já jaz no mundo na hora da entrada (LEITURA): a peça solta, sem dono, numa sala de masmorra ou de covil, Rara ou melhor, sem efeito, que não é da história
    nem ficou com o corpo de um morto"""
    if it.get('dono') or not it.get('onde') or it.get('tipo') not in TE.PECAS_LUTA or it.get('cat', 0) < min(TP.TESOURO_CHANCE) or it.get('efeitos') or da_historia(it): return False
    if estado.de_morto(it): return False
    return (E['lugares'].get(it['onde']) or {}).get('tipo') == 'sala'


# ---------- A ENTRADA ----------
def entrada(E):
    """o evento de entrada das peças do mundo: o marco, os efeitos das peças da história pela semente e o tesouro que já jaz. Devolve (evento, linhas da saída inteira)"""
    W = (E.get('mundo') or {}).get('oculto') or {}
    if not (E.get('mundo') or {}).get('meta'): sys.exit('este mundo não tem região: a fase 5a é do mundo novo')
    if W.get(TP.MARCO) is not None: sys.exit(f"a entrada das peças do mundo já rodou neste save (Dia {W[TP.MARCO]}): não roda duas vezes")
    dia = E['relogio']['dia']; sem = E['relogio']['semente']; L = E['itens']['itens']
    ef = [['mundo', 'oculto', TP.MARCO, 'poe', dia]]; hist = []; tes = []
    for iid in sorted(L):
        it = L[iid]
        if da_historia(it):
            if it.get('efeitos'): hist.append((iid, None)); continue      # a peça que já tem efeito (a mão do Mestre) fica como está (LEITURA)
            efs = efeitos_da_semente(sem, it); hist.append((iid, efs))
            for e in efs: ef.append(['item', iid, 'efeito', 'junta', e])
            if efs: ef.append(['item', iid, 'historia', 'junta', f"Dia {dia}: o que a crônica conta desta peça é verdade (os efeitos dela)"])
        elif tesouro_ja(E, it):
            novo = tesouro(dict(E, mundo=dict(E['mundo'], oculto=dict(W, **{TP.MARCO: dia}))), it, f'ja|{iid}')
            tes.append((iid, novo.get('efeitos') or []))
            for e in novo.get('efeitos') or []: ef.append(['item', iid, 'efeito', 'junta', e])
    nh = sum(1 for _, e in hist if e); nt = sum(1 for _, e in tes if e)
    ev = estado.aplica(E, 'entrada', ef, texto=f"a entrada das peças do mundo: as peças da história ganham os efeitos que a crônica conta ({nh}); o tesouro que jaz, pela chance da categoria (segredo do Mestre)")
    O = ['A ENTRADA DAS PEÇAS DO MUNDO (SÓ O MESTRE: o jogador sabe que as peças da história ganharam efeitos; o que cada uma tem, ele descobre ao ver a peça ou por boato)',
         f"Dia {dia}, evento {ev['id'] if ev else '?'}. O marco: mundo.oculto['{TP.MARCO}'].", '',
         f"AS PEÇAS DA HISTÓRIA: {nh} ganharam efeitos (de {len(hist)}; {sum(1 for _, e in hist if e is None)} já tinham efeito e ficaram como estavam)."]
    for iid, efs in hist:
        O.append('  ' + linha(E, iid) + ('' if efs is not None else ' (já tinha efeito: ficou)'))
    O += ['', f"O PODER DE LENDA (da Lendária para cima): {sum(1 for _, e in hist if e and any(x['chave'].startswith('lenda_') for x in e))}."]
    for iid, efs in hist:
        for x in efs or []:
            if x['chave'].startswith('lenda_'):
                lz = TP.LENDAS[x['chave']]; O.append(f"  {L[iid]['nome']} ({T.CATS[L[iid]['cat']]}): {lz['nome']} — \"{lz['dito']}\": " + __import__('itens').frase_efeito(x, L[iid]['cat'], nome=False))
    O += ['', f"O TESOURO QUE JÁ JAZ (Rara ou melhor, sem dono, nas salas): {len(tes)} peças; {nt} saíram com efeito (rolagem oculta, a chance da categoria)."]
    for iid, efs in tes:
        if efs: O.append('  ' + linha(E, iid))
    return ev, O


def linha(E, iid):
    """a peça com o que ela tem, em poucas palavras (SÓ O MESTRE)"""
    import itens
    it = E['itens']['itens'][iid]; onde = E['gente'][it['dono']]['nome'] if it.get('dono') in E['gente'] else estado.em(E, it['onde']) if it.get('onde') in E['lugares'] else '?'
    efs = ', '.join(itens.curta_efeito(e, it['cat']) for e in it.get('efeitos') or [] if isinstance(e, dict)) or 'sem efeito'
    return f"{iid} {it['nome']} ({T.CATS[it['cat']]}; {onde}): {efs}"


# ---------- na luta que volta ao estado (ato.luta_fecha) ----------
def volta(E, S, f, pid):
    """os efeitos que a luta deixa no estado, das peças do mundo: o vidro partido (o efeito sai da peça; a durabilidade 0 a luta_fecha já leva) e a Sede que acordou (a
    maldição dela anda um passo, e o dia em que acordou). Sem vidro e sem Sede: []"""
    ef = []
    for k in f.get('vidros_partidos') or []:
        it = S['itens'].get(k) or {}; iid = it.get('id')
        if not iid or iid not in E['itens']['itens']: continue
        for e in E['itens']['itens'][iid].get('efeitos') or []:
            if isinstance(e, dict) and e.get('vidro'): ef.append(['item', iid, 'efeito', 'tira', e['chave']])
        ef.append(['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: partiu-se quando {E['gente'][pid]['nome']} caiu; o que ela tinha de vidro se foi"])
    if f.get('sede_acesa') and pid in E['gente']:
        p = E['gente'][pid]; arma = next((x for x in E['itens']['itens'].values() if x.get('dono') == pid and x.get('uso') in ('arma', 'arma2') and any(isinstance(e, dict) and e.get('chave') == 'sede' for e in x.get('efeitos') or [])), None)
        m = next((m for m in p.get('maldicoes') or [] if isinstance(m, dict) and m.get('anda') == 'uso' and (arma is None or m.get('fonte') == arma.get('id'))), None)
        if m:
            ef += [['maldicao', pid, m['id'], 'passo', 1], ['maldicao', pid, m['id'], 'usada', E['relogio']['dia']]]
    return ef


def jurados(E, pid):
    """(o voto que segura) quem o dono jurou: os nomeados por quem ele guarda rancor (o afeto do peso: mágoa ou mais), e o rancor das obras dele (a Sede). Só para quem veste
    a peça do Juramento com o poder acordado; senão, []"""
    if not any(isinstance(e, dict) and e.get('chave') == TP.lenda_de('juramento') for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('uso') for e in it.get('efeitos') or []): return []
    import tabelas_lacos as TL
    p = E['gente'][pid]; out = [k for k, r in sorted((p.get('afeto') or {}).items()) if isinstance(r, dict) and r.get('r', 0) >= TL.MAGOA]
    out += [o['rancor'] for o in (E['itens'].get('obras') or {}).values() if o.get('quem') == pid and o.get('rancor')]
    out += [it['obra_rancor'] for it in E['itens']['itens'].values() if it.get('dono') == pid and it.get('obra_rancor')]
    return sorted(set(out))


# ---------- A OBRA DO MUNDO PELA LEI (4.7: o rival que forja, o ferreiro do mundo) ----------
def _d20x(r):
    """um d20 do dado do mundo que rola de novo no 20 e soma: a cadeia rolada"""
    fs = [r.randint(1, 20)]
    while fs[-1] == 20 and len(fs) < 5: fs.append(r.randint(1, 20))
    return fs


def oficina_do_mundo(E, pid, lid):
    """(fase 5a; a decisão do Mestre sobre a D1) as ferramentas e o preparo da oficina do ferreiro do mundo (quem não é o jogador), pela mão dele e pelo nível da oficina do
    lugar (tabelas_pecas.OFICINA_MUNDO): {cat: a categoria do martelo e da tenaz, martelo, tenaz: o que somam (VALOR_MARTELO, VALOR_TENAZ), preparo: o que soma}, ou None
    (lugar sem oficina, mão de Leigo). Só conta: não cria item nem prata no save. O jogador usa as ferramentas dele de verdade."""
    import oficio
    nv = oficio.oficina(E, lid); m = oficio.mao(E['gente'][pid], 'forja')
    g = max((k for k in TP.OFICINA_MUNDO if k <= m), default=None)
    if nv is None or g is None: return None
    x = TP.OFICINA_MUNDO[g]; tc = max(0, min(nv + x['ferramenta'], len(TO.VALOR_MARTELO) - 1))
    return dict(cat=tc, martelo=TO.VALOR_MARTELO[tc], tenaz=TO.VALOR_TENAZ[tc], preparo=min(TO.PREPARO_MAX, TO.PREPARO_CADA * x['preparos']), mao=T.MAESTRIAS.get(g, g))


def obra(E, ferr, cat, lid, r, teto=None, peca=None):
    """a obra de quem não é o jogador, pela LEI DO VALOR com a faixa (o mesmo _resolve e a mesma conta_efeitos da forja): a soma de quem forja (oficio.valor, na bancada do lugar,
    com a matéria e o núcleo da obra), os mesmos QUATRO dados, do dado do mundo (r), com o acaso e sem capricho; o teto pela mão dele. `peca`: o que se forja (o anão só soma no metal). Devolve {cat: a categoria que sai (None: perde), livres, cheios, teto, soma, como}"""
    import oficio
    if ferr in E['gente']:                                  # a conta da Lei do Valor de quem forja (oficio.valor: a mão, a bancada do lugar, a matéria e o núcleo, as ferramentas; o teto pela mão)
        c = oficio.valor(E, ferr, cat, 'forja', lid, peca=peca); soma = c['soma']; fc = c.get('ferramenta_cat'); fc = -1 if fc is None else fc; tt = c['teto']
        if not E['gente'][ferr].get('jogador'):             # O FERREIRO DO MUNDO TRABALHA COM A OFICINA DELE (o que a ferramenta e o preparo dele dariam pela tabela; o melhor dos dois)
            o = oficina_do_mundo(E, ferr, lid)
            if o:
                soma += max(0, o['martelo'] - c['martelo']) + max(0, o['tenaz'] - c['tenaz']) + (max(0, o['preparo'] - c['preparo']) if o['cat'] >= cat else 0)
                fc = max(fc, o['cat']); tt = TO.teto(cat, c['maestria'], fc)
    else:                                                   # ninguém com nome forja ali: gente de 50 em tudo, sem mão nem ferramenta, a matéria e o núcleo
        soma = TP.SEM_FERREIRO + TO.VALOR_MATERIA[min(cat, len(TO.VALOR_MATERIA) - 1)] + TO.VALOR_NUCLEO.get(cat, 0); fc = -1; tt = cat
    import unica_oficio; soma += unica_oficio.do_mundo(E, ferr, 'obra') if ferr in E['gente'] else 0      # (a etapa 310, a parte 10) a única do ferreiro do mundo, na conta rápida
    ds = [(q, _d20x(r)) for q in TO.PARTES + (TO.QUARTOS[0],)]; total = soma + sum(sum(d) for _, d in ds)
    uns, vintes, _, n20 = oficio.le_dados(ds)
    x = oficio._resolve(total, uns, vintes, tt if teto is None else min(teto, tt), fc)
    ce = oficio.conta_efeitos(x, n20)
    return dict(cat=x['cat'], livres=ce['livres'], cheios=min(ce['cheios'], ce['livres']), teto=ce['teto'], soma=total, como=x['como'], tosca=x['tosca'])


# ---------- olhar ----------
def ver(E):
    L = E['itens']['itens']; sem = E['relogio']['semente']; out = [f"AS PEÇAS DA HISTÓRIA (SÓ O MESTRE; a entrada {'rodou no Dia ' + str(E['mundo']['oculto'][TP.MARCO]) if vale(E) else 'ainda não rodou'}):"]
    for iid in sorted(L):
        if da_historia(L[iid]):
            out.append('  ' + linha(E, iid) + ('' if vale(E) else '  · a semente daria: ' + ', '.join(__import__('itens').curta_efeito(e, L[iid]['cat']) for e in efeitos_da_semente(sem, L[iid]))))
    return '\n'.join(out)


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if not a or a[0] not in ('entrada', 'ver', 'semente'): print(__doc__); return
    E = estado.carrega()
    if a[0] == 'entrada':
        ev, O = entrada(E); estado.grava(E)
        os.makedirs(os.path.join(estado.pasta(), 'saidas'), exist_ok=True)
        arq = os.path.join(estado.pasta(), 'saidas', 'entrada_pecas.txt'); open(arq, 'w', encoding='utf-8').write('\n'.join(O) + '\n')
        print(f"a entrada das peças do mundo: feita (evento {ev['id'] if ev else '?'}). A saída inteira (SÓ O MESTRE): {arq}")
    elif a[0] == 'ver': print(ver(E))
    else:
        if len(a) < 2 or a[1] not in E['itens']['itens']: sys.exit('use: python3 pecas.py semente ITEM')
        it = E['itens']['itens'][a[1]]; import itens
        efs = efeitos_da_semente(E['relogio']['semente'], it)
        print(f"{a[1]} {it['nome']} ({T.CATS[it['cat']]}): " + ('; '.join(itens.frase_efeito(e, it['cat']) for e in efs) if efs else 'a semente não dá nada (não é peça da história)'))


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
