#!/usr/bin/env python3
"""atributos.py — MOTOR 10, A ETAPA DOS ATRIBUTOS: OS DOZE, O USO E A ENTRADA (o contrato: projeto/etapa_atributos/DESENHO.md; os números: tabelas_atributos.py).

OS DOZE, em quatro grupos: CORPO (Força, Agilidade, Vigor) · MENTE (Inteligência, Sabedoria, Percepção) · PRESENÇA (Carisma, Astúcia, Empatia) · ESPÍRITO (Vontade, Sorte, Afinidade).
  Os seis de antes fazem o que sempre fizeram; os seis novos não entram na luta: entram pelas PORTAS NOVAS, e "somam por cima" ((atributo − 50) ÷ 5).
  Na obra da forja e do couro (a Lei do Valor em quatro partes, o Dia 310) nove dos doze entram, pela régua dela (tabelas_oficio.bonus_parte): só o Carisma, a Astúcia e a Empatia ficam de fora.
O USO: quem faz, treina. Cada atributo tem um treino (treino_at.X); o ponto vem quando o treino chega ao custo do valor de agora (dobra a cada 10), no evento do ato que treinou.
  O uso mora em marca.uso, e conta em tudo o que lê o atributo. Ganha uso quem age bloco a bloco pelo gravador; o querer da semana e a conta rápida dos rivais, não.
A ENTRADA (uma vez por save): a gente de antes ganha os seis novos pelo dado do mundo (em volta de 45, com o papel puxando, e os pontos do nível pelo molde); o personagem, pelo
  berço e com o uso retroativo dos dias vividos (lido do registro de eventos). O ponto do nível que espera passa do par ao trio. A saída inteira vai a saidas/entrada_atributos.txt.

Uso:
  python3 atributos.py ver [quem=ID]       os doze nos quatro grupos, com o bônus, o treino e o custo de cada um, o uso e a subida (o personagem, ou quem=)
  python3 atributos.py entrada             (o Mestre, uma vez) a entrada dos atributos neste save; recusa a segunda vez
"""
import json, math, os, re, sys
import tabelas as T
import tabelas_atributos as TA
import estado

ATRS = T.ATRIBUTOS


# ---------- ler ----------
def doze(E): return estado.doze(E)
def tem_doze(p): return isinstance(p, dict) and isinstance(p.get('atributos'), dict) and all(a in p['atributos'] for a in ATRS)


def le(E, p, a):
    """o valor do atributo como a regra o lê: os seis de antes, sempre o da ficha; os novos, o da ficha no mundo dos doze (sem ele, 50), e 50 no save de antes da entrada"""
    at = p.get('atributos') or {}
    if a in TA.ANTIGOS: return at[a]
    return at.get(a, TA.PADRAO) if doze(E) else TA.PADRAO


def por_cima(E, p, a): return TA.por_cima(le(E, p, a))       # o termo que o atributo novo soma por cima (0 com 50, e 0 no save de antes)


def _m(p): return p.get('marca') if isinstance(p.get('marca'), dict) else {}
def uso(p): d = _m(p).get('uso'); return {k: v for k, v in d.items() if k in ATRS and isinstance(v, int)} if isinstance(d, dict) else {}
def treino(p): d = p.get('treino_at'); return {k: v for k, v in d.items() if k in ATRS and isinstance(v, int)} if isinstance(d, dict) else {}


def ganha(E, pid, forca=False):
    """esta pessoa ganha uso agora? (o mundo dos doze, viva, com os doze) — `forca`: a entrada, que põe o marco no mesmo evento"""
    p = E['gente'].get(pid)
    return (forca or doze(E)) and isinstance(p, dict) and p.get('estado') == 'vivo'


# ---------- o uso: os efeitos do treino e do ponto ----------
def _sim(p, pid, ja):
    """os atributos e o treino da pessoa depois dos efeitos já no evento (o que a conta do ponto do uso precisa)"""
    at = dict(p.get('atributos') or {}); tr = treino(p)
    for x in ja:
        if not (isinstance(x, (list, tuple)) and len(x) == 5 and x[0] == 'pessoa' and x[1] == pid and isinstance(x[2], str)): continue
        raiz, _, a = x[2].partition('.')
        if raiz == 'treino_at' and x[3] == 'soma': tr[a] = tr.get(a, 0) + x[4]
        elif raiz == 'atributos' and x[3] == 'poe': at[a] = x[4]
        elif raiz == 'atributos' and x[3] == 'soma': at[a] = at.get(a, 0) + x[4]
        elif raiz == 'atributos' and x[3] == 'uso':
            for _ in range(x[4]): tr[a] = tr.get(a, 0) - TA.custo(at[a]); at[a] += 1
    return at, tr


def treina(E, pid, quanto, ja=(), forca=False):
    """OS EFEITOS DO TREINO: {atributo: n} para esta pessoa, no evento do ato (o treino; e o ponto do uso quando o treino chega ao custo, um a um, até o teto 100; o PV atual sobe 2
    por ponto de Vigor, como na subida). [] fora do mundo dos doze, em quem morreu ou não tem os doze"""
    if not ganha(E, pid, forca): return []
    p = E['gente'][pid]; at, tr = _sim(p, pid, list(ja))
    if not all(a in at for a in ATRS): return []
    ef = []
    for a in ATRS:
        n = int(quanto.get(a, 0) or 0)
        if n <= 0: continue
        ef.append(['pessoa', pid, f'treino_at.{a}', 'soma', n]); t = tr.get(a, 0) + n; v = at[a]; k = 0
        while v < TA.TETO_USO and t >= TA.custo(v): t -= TA.custo(v); v += 1; k += 1
        if k:
            ef.append(['pessoa', pid, f'atributos.{a}', 'uso', k])
            if a == 'Vigor': ef.append(['pessoa', pid, 'pv', 'soma', (T.pv_max(1, 0) - T.pv_max(0, 0)) * k])
        tr[a] = t; at[a] = v
    return ef


def de(attrs, n=1): return {a: n for a in attrs}


def bloco(E, pid, fonte, ja=(), oficio=None):
    """o treino de UM bloco de quem faz: a bancada (os três do ofício), a estrada, a coleta, a caça, o estudo, a prece, o treino de uma arma (os três da luta: `oficio` é a
    família da arma; a manha, os três dela) (a seção 4 do desenho)"""
    import tabelas_talento as TT
    if fonte == 'bancada': attrs = TA.TRIOS.get(oficio or 'forja', TA.TRIOS['forja'])
    elif fonte == 'luta': attrs = TA.trio_luta(TT.caminho_de(oficio) if oficio and oficio != 'punho' else 'luta') if oficio != 'manha' else TA.TRIOS['manha']
    elif fonte in ('estrada', 'coleta', 'caça'): attrs = TA.TRIOS[fonte]
    elif fonte == 'estudo': attrs = TA.ESTUDO
    elif fonte == 'prece': attrs = TA.PRECE
    elif fonte in TA.TRIOS: attrs = TA.TRIOS[fonte]
    else: return []
    return treina(E, pid, de(attrs), ja)


def familia_de(E, f, S=None):
    """a família da arma com que um lutador (o arquivo da luta) lutou: a peça da ficha (o registro, ou o id do Livro de Itens), ou None (sem arma)"""
    w = f.get('arma') if isinstance(f.get('arma'), dict) else {}
    it = w.get('item')
    if isinstance(it, str): it = ((S or {}).get('itens') or {}).get(it) or E['itens']['itens'].get(it)      # (a equipe, acertos) na luta o id é o do registro DELA (p1): sem olhar lá, toda luta treinava Força, Vigor e Vontade, fosse qual fosse a arma
    return it.get('familia') if isinstance(it, dict) else None


def luta(E, pid, familia, rodadas, ja=(), magia=(None, 0)):
    """o treino da luta (ou do treino de uma arma): os três da luta (o par da mão da arma e a Vontade), 1 por rodada, no máximo 6 por luta. (a equipe, acertos) `magia`: (a tradição, as rodadas em que
    ele lançou): essas treinam os três da tradição no lugar dos da arma (a mesma conta por rodada: quem luta de feitiço treinava o braço)"""
    import tabelas_talento as TT
    c = TT.caminho_de(familia) if familia and familia != 'punho' else 'luta'
    n = min(TA.LUTA_MAX, max(0, int(rodadas))); t, k = magia; k = min(n, round(n * k / max(1, int(rodadas)))) if t in TA.TRIOS else 0
    soma = de(TA.trio_luta(c), n - k) if n > k else {}
    for a in TA.TRIOS[t] if k else (): soma[a] = soma.get(a, 0) + k
    return treina(E, pid, soma, ja)


def dos_testes(E, pend, ja):
    """o treino dos testes rolados (o teste.rola guardou quem e com que atributo): 1 por teste, no evento do ato que veio logo depois"""
    soma = {}
    for pid, a in pend: soma.setdefault(pid, {}); soma[pid][a] = soma[pid].get(a, 0) + 1
    ef = []
    morre = {x[1] for x in ja if len(x) == 5 and x[0] == 'pessoa' and list(x[2:]) == ['estado', 'poe', 'morto']}      # (a etapa 310) quem morre neste mesmo evento (a armadilha que ele não escapou) não treina: o evento era recusado inteiro
    for pid in sorted(soma): ef += treina(E, pid, soma[pid], list(ja) + ef) if pid not in morre else []
    return ef


def estudo(E, pid, n, mestre=None):
    """(a porta da Inteligência) os blocos que o estudo pede: caem 2% por ponto de Inteligência acima de 50; com um mestre que ensina, a Empatia de quem aprende soma por
    cima (mais 2% por ponto acima de 50); juntos, até 40%. Arredondado para cima, nunca menos que 1. Fora do mundo dos doze, os blocos de sempre"""
    if not doze(E) or pid not in E['gente']: return n
    p = E['gente'][pid]; f = TA.estudo(le(E, p, 'Inteligência')) + (TA.estudo(le(E, p, 'Empatia')) if mestre else 0)
    f = min(TA.ESTUDO_MAX, f)
    return max(1, math.ceil(n * (1 - f))) if f > 0 else n


def achado(E, pid, chave):
    """(a porta da Sorte) O ACHADO: com a chance (Sorte − 40) ÷ 400, pelo dado do mundo (chave por pessoa e por ato), a coleta que passa rende 1 a mais; o despojo, 1 de matéria a mais.
    Só no mundo dos doze (com a Sorte 50, 2,5%). Nunca na luta. Devolve True se achou"""
    p = E['gente'].get(pid)
    if not doze(E) or not isinstance(p, dict) or p.get('estado') != 'vivo': return False
    return estado.sorte(E, f'achado|{pid}|{chave}').random() < TA.achado(le(E, p, 'Sorte'))


def achou(E, pid, ja=()):
    """o achado que aconteceu treina a Sorte (1): a Sorte só sobe assim, pela missão e pelo cânone"""
    return treina(E, pid, {'Sorte': 1}, ja)


# ---------- o caminho largo (o nivel.py chama) ----------
def trio(caminho):
    """os três do caminho (a missão e o cânone: None, qualquer um dos doze)"""
    import tabelas_dons as TD
    return None if caminho in TD.QUALQUER else TA.TRIOS.get(caminho, TA.TRIOS['luta'])


# ---------- o nascer: os seis novos ----------
def papel_de(p):
    """o papel que puxa dois atributos novos: o da ficha; o do personagem, pelo berço (o 'sobre' de quem nasceu num berço do mundo novo)"""
    if p.get('papel') in TA.PAPEL: return p['papel']
    try: import tabelas_regiao as R
    except ModuleNotFoundError: return None
    s = p.get('sobre') or ''
    return next((b[0] for b in R.BERCOS.values() if b[2] and s.startswith(b[2][:30])), None)      # (a etapa 310) pelo começo, como o fio.berco: a build troca o fim da frase (a mão, os feitiços)


def novos(E, pid, p, papel=None, nivel_conta=True):
    """os seis novos de quem nasce (ou de quem os ganha na entrada): 34 + 2d10 pelo dado do mundo (chave por pessoa), +10 nos dois do papel, e os pontos do nível pelo molde
    dos novos (o personagem não: os níveis dele já foram aos seis de antes), mais os do povo (tabelas_povos: `mods_novos`). Devolve ({atributo: valor}, {atributo: (dado, papel, nível, povo)})"""
    r = estado.sorte(E, f'atributos|{pid}'); papel = papel if papel is not None else papel_de(p); sobe = TA.PAPEL.get(papel, ())
    nv = p.get('nivel') if isinstance(p.get('nivel'), int) else 1; out = {}; conta = {}
    import tabelas_povos as TP; pv = (TP.POVOS.get(p.get('povo')) or {}).get('mods_novos') or {}      # (o Dia 310) o que o povo mexe nos seis novos (o Carisma do meio-orc, a Sorte do pequenino)
    for a in TA.NOVOS:
        d = TA.NASCE_BASE + sum(r.randint(1, TA.NASCE_DADOS[1]) for _ in range(TA.NASCE_DADOS[0]))
        pa = TA.PAPEL_SOBE if a in sobe else 0; nvl = int(nv * TA.PTS_NOVOS[a]) if nivel_conta and not p.get('jogador') else 0
        out[a] = max(TP.ATRIBUTO_MIN, min(TA.TETO, d + pa + nvl + pv.get(a, 0))); conta[a] = (d, pa, nvl, pv.get(a, 0))
    return out, conta


def nasce(E, pid, reg, papel=None):
    """o registro de quem nasce no mundo dos doze, com os seis novos pelo dado do mundo (o talento.nasce chama; o cria.nasce passa o papel do berço). Fora dele, como veio"""
    if not doze(E): return reg
    r = dict(reg); at = {a: v for a, v in dict(r['atributos']).items() if a in TA.ANTIGOS}
    nv, _ = novos(E, pid, r, papel); at.update(nv); r['atributos'] = at
    return r


# ---------- o uso retroativo do personagem (a entrada) ----------
def _eventos(E):
    """o registro de eventos inteiro: o do arquivo do save e os ainda não gravados"""
    arq = os.path.join(estado.pasta(), 'eventos.jsonl')
    if os.path.exists(arq):
        with open(arq, encoding='utf-8') as f:
            for linha in f:
                if linha.strip(): yield json.loads(linha)
    yield from list(E.get('_novos') or [])


def retro(E, pid, eventos=None):
    """O USO RETROATIVO (a entrada, só o personagem): o treino que os dias vividos lhe deram, lido do registro de eventos desde que nasceu: a bancada, a coleta e a caça e o
    treino de arma (pelos treinos do ofício e da arma que o evento somou), o negócio (um por dia), a estrada (o bloco de viagem e a ida e a volta do ermo), a escolha e a receita,
    o estudo e o ensino, a prece, a luta (as rodadas do texto, até 6), e os testes que o ato sempre rola (o registro não guarda o dado). Devolve ({atributo: treino}, {fonte: {atributo: n}})"""
    import tabelas_talento as TT
    p = E['gente'][pid]; nome = p['nome']; fontes = {}
    evs = list(eventos if eventos is not None else _eventos(E))
    nasceu = not any(any(isinstance(x, list) and len(x) == 4 and x[:3] == ['pessoa', 'nasce', pid] for x in e.get('efeitos') or []) for e in evs)      # sem o nascer no registro: desde o começo
    def soma(fonte, attrs, n=1):
        d = fontes.setdefault(fonte, {})
        for a in attrs: d[a] = d.get(a, 0) + n
    for e in evs:
        ef = e.get('efeitos') or []; quem = e.get('quem') or []; tx = e.get('texto') or ''; tp = e['tipo']
        if not nasceu:
            nasceu = any(isinstance(x, list) and len(x) == 4 and x[:3] == ['pessoa', 'nasce', pid] for x in ef)
            continue
        if tp in ('gera', 'mestre', 'entrada') or pid not in quem: continue
        meu = quem[:1] == [pid]; bl = any(isinstance(x, list) and x[:1] == ['relogio'] for x in ef) or any(isinstance(x, list) and len(x) == 5 and x[:2] == ['pessoa', pid] and x[2] in ('fome', 'sono', 'cansaco') for x in ef)
        treinou = False
        for x in ef:
            if not (isinstance(x, list) and len(x) == 5 and x[:2] == ['pessoa', pid] and str(x[2]).startswith('treino.') and x[3] == 'soma' and isinstance(x[4], (int, float))): continue
            c = x[2].split('.', 1)[1]; n = int(x[4]); treinou = True
            if c in ('forja', 'couro'): soma('bancada', TA.TRIOS[c], n)
            elif c in ('coleta', 'caça'): soma(c, TA.TRIOS[c], n)
            elif c == 'comércio': soma('negocio', TA.NEGOCIO, 1)
            elif c in T.FAMILIAS: soma('treino', TA.trio_luta(TT.caminho_de(c)), n)
            elif tp == 'estudar': soma('estudo', TA.ESTUDO, n)
            elif tp in ('rito', 'cura', 'lancar'): soma('prece', TA.PRECE, n)
            elif c in TA.TRIOS: soma('bancada' if c in ('alquimia', 'encanto') else 'treino', TA.TRIOS[c], n)
        if tp == 'luta':
            m = re.search(r'em (\d+) rodadas?', tx); rd = min(TA.LUTA_MAX, int(m.group(1))) if m else TA.RETRO_RODADAS
            fam = next((E['itens']['itens'][x[1]].get('familia') for x in ef if isinstance(x, list) and len(x) == 5 and x[0] == 'item' and x[2] == 'dur' and x[1] in E['itens']['itens']
                        and E['itens']['itens'][x[1]].get('tipo') == 'arma'), None)
            soma('luta', TA.trio_luta(TT.caminho_de(fam) if fam else 'luta'), rd); continue
        if bl and ((tp == 'viagem' and ' anda ' in tx) or (tp == 'dormir' and 'estrada' in tx) or (tp in ('coletar', 'cacar', 'masmorra') and any(k in tx for k in ('vai ao ermo', 'volta do ermo', ' vai à', ' vai ao', ' volta d')))):
            soma('estrada', TA.TRIOS['estrada'])
        if not meu: continue
        if any(k in tx for k in TA.RETRO_ESCOLHA): soma('escolha', ('Inteligência',), TA.ESCOLHA)
        if bl and not treinou and (tp == 'estudar' or (tp == 'habilidade' and ' ensina ' in tx)): soma('estudo', TA.ESTUDO)
        if bl and not treinou and tp in ('rito', 'cura'): soma('prece', TA.PRECE)
        for k, a in TA.RETRO_TESTE.items():
            if tx.startswith(f'{nome} {k}') and (bl or k in ('forja ', 'curte ', 'pede a ')): soma('teste', (a,)); break
    total = {}
    for d in fontes.values():
        for a, n in d.items(): total[a] = total.get(a, 0) + n
    return total, fontes


# ---------- a entrada ----------
def _par_para_trio(E, pid, par):
    """o ponto que espera com o par de antes: o trio do caminho que fechou o nível (pelo tipo do último evento que pôs o par; o par que só um caminho tem, direto); sem dizer, os
    trios de todos os caminhos daquele par juntos"""
    import tabelas_dons as TD
    if par == ['*']: return ['*']
    cs = [c for c, x in TD.PARES.items() if list(x) == list(par)]
    if len(cs) == 1: return list(TA.TRIOS[cs[0]])
    tp = None
    for e in _eventos(E):
        if any(isinstance(x, list) and len(x) == 5 and x[:3] == ['pessoa', pid, 'marca.par'] for x in e.get('efeitos') or []): tp = e['tipo']
    pelo_tipo = {'forjar': ('forja', 'couro'), 'trabalhar': ('forja', 'couro'), 'consertar': ('forja', 'couro'), 'ajustar': ('forja', 'couro'), 'luta': ('haste', 'peso', 'luta', 'fio', 'tiro'),
                 'viagem': ('estrada',), 'treinar': ('haste', 'peso', 'fio', 'tiro', 'manha')}.get(tp, ())
    so = [c for c in cs if c in pelo_tipo]
    if len(so) >= 1: return list(TA.TRIOS[so[0]])
    junto = []
    for c in cs:
        for a in TA.TRIOS[c]:
            if a not in junto: junto.append(a)
    return junto


def entrada(E):
    """A ENTRADA DOS ATRIBUTOS (uma vez por save): os seis novos a todos (a gente do mundo pelo dado, pelo papel e pelo molde; o personagem pelo dado, pelo berço e com o uso
    retroativo), o ponto que espera do par ao trio, e o marco. Um evento "entrada". Devolve (evento, linhas da saída inteira)"""
    W = (E.get('mundo') or {}).get('oculto') or {}
    if W.get(TA.MARCO) is not None: sys.exit(f"a entrada dos atributos já rodou neste save (Dia {W[TA.MARCO]}): não roda duas vezes")
    dia = E['relogio']['dia']; ef = [['mundo', 'oculto', TA.MARCO, 'poe', dia]]; L = [f"A ENTRADA DOS ATRIBUTOS · Dia {dia} · semente {E['relogio']['semente']}", '']
    eu = estado.eu(E); ganharam = 0; conta_eu = {}
    for pid, p in sorted(E['gente'].items()):
        if not isinstance(p, dict) or tem_doze(p): continue
        nv, conta = novos(E, pid, p)
        for a in TA.NOVOS: ef.append(['pessoa', pid, f'atributos.{a}', 'poe', nv[a]])
        ganharam += 1
        if pid == eu: conta_eu = (nv, conta)
        pr = [list(x) for x in _m(p).get('par') or [] if isinstance(x, (list, tuple))]
        if pr and p.get('estado') == 'vivo':
            novo = [_par_para_trio(E, pid, x) for x in pr]
            if novo != pr: ef.append(['pessoa', pid, 'marca.par', 'poe', novo])
    L.append(f"A gente: {ganharam} pessoas ganharam os seis novos (34 + 2d10 pelo dado do mundo, chave por pessoa; +{TA.PAPEL_SOBE} nos dois do papel; os pontos do nível pelo molde dos novos). "
             'Os seis de antes não mudaram em ninguém (o personagem só ganha o uso, abaixo).')
    if eu and E['gente'][eu].get('estado') == 'vivo':
        p = E['gente'][eu]; tot, fontes = retro(E, eu); papel = papel_de(p)
        uso_ef = treina(E, eu, tot, ef, forca=True); ef += uso_ef
        L += ['', f"O PERSONAGEM: {p['nome']} (o berço: {papel or 'nenhum'}" + (f", que puxa {' e '.join(TA.PAPEL[papel])}" if papel in TA.PAPEL else '') + ')']
        if conta_eu:
            nv, conta = conta_eu
            L.append('Os seis novos ao nascer: ' + ' · '.join(f"{a} {nv[a]} (dado {conta[a][0]}" + (f", berço +{conta[a][1]}" if conta[a][1] else '') + (f", povo {conta[a][3]:+d}" if conta[a][3] else '') + ')' for a in TA.NOVOS))
        L += ['', 'O USO RETROATIVO (o que os dias vividos deram, lido do registro de eventos; a mesma régua de custo):']
        for f, d in sorted(fontes.items()): L.append(f"  {TA.FONTES.get(f, f)}: " + ', '.join(f"{a} {n}" for a, n in sorted(d.items(), key=lambda x: ATRS.index(x[0]))))
        at, tr = _sim(p, eu, ef[:len(ef) - len(uso_ef)])
        L += ['', 'Atributo por atributo (de onde veio cada ponto):']
        for a in ATRS:
            t = tot.get(a, 0); v0 = at[a]; v = v0; custos = []; resto = t
            while v < TA.TETO_USO and resto >= TA.custo(v): custos.append(TA.custo(v)); resto -= TA.custo(v); v += 1
            de_onde = ', '.join(f"{n} {TA.FONTES.get(f, f)}" for f, d in sorted(fontes.items()) for x, n in d.items() if x == a)
            L.append(f"  {a} {v0} → {v}: treino {t}" + (f" ({de_onde})" if de_onde else '') + (f"; os pontos custaram {', '.join(map(str, custos))}" if custos else '; nenhum ponto')
                     + f"; sobra {resto} de {TA.custo(v)} para o próximo")
    ev = estado.aplica(E, 'entrada', ef, texto='a entrada dos atributos: os doze (os seis novos a todos; o personagem com o uso dos dias vividos), o ponto que espera do par ao trio')
    L += ['', f"O evento: #{ev['id'] if ev else '?'} ({len(ef)} efeitos). O estado: " + ('; '.join(estado.valida(E)) or 'inteiro.')]
    return ev, L


# ---------- a ficha, o ver e a MESA ----------
def grupos(E, p):
    """os doze nos quatro grupos, uma linha por grupo, com o que cada um põe no teste de fora da luta e da obra: o bônus e os dados (tabelas.bonus, tabelas.dados_diz)"""
    diz = lambda v: f"{v} ({T.bonus(v):+d}".replace('-', '−') + (f", {T.dados_diz(v)}" if T.dados_diz(v) else '') + ')'
    return [f"{g}: " + ', '.join(f"{a} {diz(le(E, p, a))}" for a in xs) for g, xs in TA.GRUPOS]


def ver(E, pid):
    import nivel
    p = E['gente'][pid]
    if not doze(E): return (f"{p['nome']}: " + ', '.join(f"{a} {p['atributos'][a]}" for a in TA.ANTIGOS) + '.\nOs seis novos e o uso valem depois da entrada dos atributos (`python3 atributos.py entrada`).')
    tr = treino(p); u = uso(p); po = nivel.postos(p)
    L = [f"OS DOZE de {p['nome']} (no teste fora da luta e da obra: 2d20 + o bônus e os dados do atributo; na luta e na obra, a conta delas):"] + ['  ' + x for x in grupos(E, p)]
    L.append('O treino de cada um (o que já tem, contra o custo do próximo ponto): ' + ' · '.join(f"{a} {tr.get(a, 0)}/{TA.custo(p['atributos'][a])}" for a in ATRS))
    if u: L.append('Pelo uso: ' + ', '.join(f"{a} +{n}" for a, n in u.items() if n))
    if po: L.append('Pela subida: ' + ', '.join(f"{a} +{n}" for a, n in po.items() if n))
    import tabelas_oficio as TO
    L.append('Na obra da forja e do couro, cada um soma 5 com 50 e mais 1 a cada 5 pontos: ' + ' · '.join(
        f"{TO.PARTE_NOME[q]} " + (f"{a} em dobro {2 * TO.bonus_parte(le(E, p, a)):+d}" if a == b else f"{a} {TO.bonus_parte(le(E, p, a)):+d} e {b} {TO.bonus_parte(le(E, p, b)):+d}")
        for q in TO.PARTES + TO.QUARTOS for a, b in [TO.atributos_da_parte(q)]).replace(' -', ' −') + ' (com núcleo, o processo é Afinidade e Sabedoria; a técnica do couro, a Agilidade em dobro)')
    return '\n'.join(L)


FONTE_DO_EVENTO = dict(forjar='bancada', consertar='bancada', ajustar='bancada', trabalhar='bancada', viagem='estrada', dormir='estrada', coletar='coleta', cacar='caça', luta='luta',
                       treinar='treino', estudar='estudo', habilidade='estudo', rito='prece', cura='prece', lancar='prece', venda='negocio', compra='negocio', fala='conversa', entrada='retro')


def _eventos_do_turno(E):
    """os eventos deste turno (os do arquivo depois do evento0 do turno, lidos de trás para a frente, e os ainda não gravados)"""
    e0 = E['turno'].get('evento0') or 0; arq = os.path.join(estado.pasta(), 'eventos.jsonl'); out = []
    if e0 and os.path.exists(arq):
        with open(arq, 'rb') as f:
            f.seek(0, 2); fim = f.tell(); buf = b''; pos = fim
            while pos > 0:
                k = min(1 << 16, pos); pos -= k; f.seek(pos); buf = f.read(k) + buf
                linhas = buf.split(b'\n'); buf = linhas[0] if pos > 0 else b''
                ok = linhas[1:] if pos > 0 else linhas; para = False
                for x in reversed(ok):
                    if not x.strip(): continue
                    e = json.loads(x)
                    if e['id'] <= e0: para = True; break
                    out.append(e)
                if para: break
    return list(reversed(out)) + [e for e in E.get('_novos') or [] if e.get('id', 0) > e0]


def subidas_do_turno(E, pid):
    """os pontos do uso deste turno: [(atributo, de, para, fonte)]"""
    out = []
    for e in _eventos_do_turno(E):
        for x in e.get('efeitos') or []:
            if isinstance(x, list) and len(x) == 5 and x[:2] == ['pessoa', pid] and str(x[2]).startswith('atributos.') and x[3] == 'uso':
                out.append((x[2].split('.', 1)[1], x[4], TA.FONTES.get(FONTE_DO_EVENTO.get(e['tipo'], ''), 'o uso')))
    p = E['gente'][pid]; agora = dict(p['atributos']); L = []
    for a, k, f in reversed(out): L.append((a, agora[a] - k, agora[a], f)); agora[a] -= k
    junto = {}                                              # o mesmo atributo pela mesma fonte, num passo só (46 → 48)
    for a, x, y, f in reversed(L):
        if (a, f) in junto: junto[(a, f)][1] = y
        else: junto[(a, f)] = [x, y]
    return [(a, x, y, f) for (a, f), (x, y) in junto.items()]


def voce(E):
    """(a MESA, em "Você") os doze nos quatro grupos, e a linha do ponto que o uso deu neste turno"""
    pid = estado.eu(E)
    if not pid or not doze(E) or E['gente'][pid].get('estado') != 'vivo': return []
    p = E['gente'][pid]; L = grupos(E, p)
    s = subidas_do_turno(E, pid)
    if s:
        por = {}
        for a, x, y, f in s: por.setdefault(f, []).append(f"{a} {x} → {y}")
        L.append('Pelo uso: ' + ' · '.join(f"{', '.join(v)} ({f})" for f, v in por.items()))
    return L


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    a = sys.argv[1:]
    if not a or a[0] not in ('ver', 'entrada'): print(__doc__); sys.exit()
    op = dict(x.split('=', 1) for x in a if '=' in x)
    E = estado.carrega()
    if a[0] == 'ver':
        pid = op.get('quem') or estado.eu(E)
        if pid not in E['gente']: sys.exit(f'não há a pessoa "{pid}"')
        print(ver(E, pid)); sys.exit()
    ev, L = entrada(E)
    estado.grava(E)
    os.makedirs(os.path.join(estado.pasta(), 'saidas'), exist_ok=True)
    arq = os.path.join(estado.pasta(), 'saidas', 'entrada_atributos.txt'); open(arq, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L)); print(f"\n(a saída inteira: {arq})")
