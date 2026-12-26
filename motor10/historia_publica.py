#!/usr/bin/env python3
"""historia_publica.py — A HISTÓRIA DE BELOGAR que a gente do reino sabe: o livro do jogador, tirado da crônica do mundo.

  python3 historia_publica.py          escreve mundo/HISTORIA.md (ou a pasta do MOTOR10_MUNDO) e diz o caminho

O que entra: os reinos, as casas nobres (a linhagem e as guerras de cada uma), as guerras, as pestes e as fomes, as lendas (o feito e onde morreram),
as lendas vivas, os lugares (o que cada um lembra), e a casa e o nascimento do personagem.
O que NÃO entra (é do Mestre, ou se descobre jogando): a origem das masmorras (a crônica marca 'ruína'), as histórias dos mestres ferreiros e das
peças de nome ('peça': quem forjou, por onde andou, onde está, quem tem), o primeiro de cada feito ('feito'), e a peça que ficou com o corpo da lenda.
Dois blocos são do Mestre e sobrevivem quando o livro é escrito de novo: a história contada (MESTRE:contada) e o que o personagem já ouviu
(MESTRE:ouviu). O resto se refaz da crônica a cada vez."""
import os, re, sys
import estado
import ganchos as G      # (variedade)

FORA = {'ruína', 'feito', 'peça'}
POVOS = {'dos anões': 'anão', 'dos elfos': 'elfo', 'dos pequeninos': 'pequenino', 'dos gnomos': 'gnomo', 'dos meio-orcs': 'meio-orc'}
MORTE_DIZ = {'de velho, na cama': 'de velhice, na cama', 'afogado na travessia': 'afogou-se na travessia', 'na guerra': 'na guerra'}
POVOADOS = ('capital', 'cidade', 'vila', 'aldeia', 'posto')
TIPO_DIZ = dict(capital='a capital', cidade='cidade', vila='vila', aldeia='aldeia', posto='posto', ermo='ermo')
BLOCOS = ('contada', 'ouviu')
VAZIO = {'contada': '*(o Mestre conta aqui a história por inteiro)*', 'ouviu': '*(o que o personagem já ouviu, dito por quem e quando)*'}


def limpa(t):
    """o texto da crônica, com a gramática do gerador consertada e sem a peça que ficou com o corpo"""
    t = t.replace('à a ', 'à ').replace('à o ', 'ao ')
    t = t.replace('segurou sozinho a ponte', 'segurou sem ajuda a ponte')      # (o jogador de magia) "Genoveva segurou sozinho": o gerador não sabe quem é ele ou ela
    t = re.sub(r'; (As|Os) (.+?) é saquead[oa]\.', lambda m: f"; {m.group(1).lower()} {m.group(2)} são saquead{'as' if m.group(1) == 'As' else 'os'}.", t)
    t = re.sub(r'; (O|A) (.+?) é saquead', lambda m: f"; {m.group(1).lower()} {m.group(2)} é saquead", t)
    t = t.replace('Ponte da Cruz é saqueado', 'Ponte da Cruz é saqueada')
    t = re.sub(r'; (?:o|a|os|as) [^;]+? fica com o corpo\.$', '.', t)
    return t


def publica(E):
    """as linhas da crônica que o reino sabe (sem ruína, sem peça, sem feito), já limpas"""
    return [dict(e, texto=limpa(e['texto'])) for e in E['mundo']['cronica'] if not (set(e.get('tags') or []) & FORA)]


def guerras(cr):
    G = {}
    for e in cr:
        m = re.match(r'Começa a (guerra .+?): os (\S+) contra os (\S+); (.+?) (?:é|são) saquead', e['texto'])
        if m: G[m.group(1)] = dict(nome=m.group(1), ini=e['ano'], a=m.group(2), b=m.group(3), onde=m.group(4), lugar=e.get('onde'), fim=None, venceu=None)
        m = re.match(r'Acaba a (guerra .+?): vencem os (\S+)\.', e['texto'])
        if m and m.group(1) in G: G[m.group(1)].update(fim=e['ano'], venceu=m.group(2))
    return sorted(G.values(), key=lambda g: (g['ini'], g['nome']))


def lendas(cr, E=None):
    L = {}
    for e in cr:
        tg = e.get('tags') or []
        if 'lenda' not in tg: continue
        t = e['texto']; nome = t.split()[0].rstrip(',')
        x = L.setdefault(nome, dict(nome=nome, povo='humano', feito=None, ano=None, morte=None, ano_m=None, onde_m=None, viva='viva' in tg))
        if 'morte' in tg:
            x['morte'] = re.sub(r'^\S+ morre ', '', t).rstrip('.'); x['ano_m'] = e['ano']; x['onde_m'] = e.get('onde'); continue
        m = re.match(r'(\S+?)(?:, (dos [\w-]+),)? (.+?)\.$', t)
        if m:
            if m.group(2): x['povo'] = POVOS.get(m.group(2), 'humano')
            x['feito'] = m.group(3).replace(': todo o reino sabe o nome', ''); x['ano'] = e['ano']; x['viva'] = x['viva'] or 'viva' in tg
    if E:                                               # a lenda viva que morreu no jogo: a notícia que correu o reino diz onde e quando
        ano0 = (E['mundo'].get('meta') or {}).get('ano0')
        for x in L.values():
            if not x['viva']: continue
            g = next((g for g in E['gente'].values() if isinstance(g, dict) and g.get('nome') == x['nome'] and 'lenda' in (g.get('sobre') or '')), None)
            if g and g.get('estado') == 'morto':
                n = next((n for n in (E['mundo'].get('noticias') or {}).values() if n['texto'].startswith(f"{x['nome']}, a Lenda") and 'morreu' in n['texto']), None)
                x['viva'] = False; x['ano_m'] = ano0; x['onde_m'] = (n or {}).get('onde')
                x['morte'] = ((re.sub(r'^.*?morreu ', '', n['texto']).split(' (')[0] if n else 'neste ano') + (f", no Dia {n['dia']} deste ano" if n else ''))
    return sorted(L.values(), key=lambda x: (x['ano'] or 0, x['nome']))


def este_ano(E):
    """o que o reino inteiro soube neste ano (a notícia que chegou a toda parte: a janela do mundo e a morte de uma Lenda)"""
    out = []
    for n in sorted((E['mundo'].get('noticias') or {}).values(), key=lambda n: n['dia']):
        tg = n.get('tags') or []
        largo = len([k for k in n.get('chegou') or {} if (E['lugares'].get(k) or {}).get('reino') in (None, 'r_hoje')]) >= 10                # a notícia que correu o reino (não a da vila)      # (variedade) os lugares de fora não contam
        if not ('janela' in tg or ('morte' in tg and 'a Lenda' in n['texto']) or ('alcunha' in tg and largo)): continue
        t = n['texto']; m = re.match(r'^(.+?) acabou: o dono dela caiu\.$', t)
        if m and m.group(1).startswith('O dragão '): t = f"{m.group(1)} caiu."
        elif m: t = f"Fim de «{m.group(1)[:1].lower() + m.group(1)[1:]}»: quem estava por trás caiu."
        t = re.sub(r' \(na missão m\d+\)', ', numa missão', t).replace(', a Liga', ', da Liga')
        out.append((n['dia'], t if t.endswith('.') else t + '.'))
    return out


def _art(n): return n[:1].lower() + n[1:] if n.split()[0] in ('O', 'A', 'Os', 'As') else n


def _sq(nome):
    """saqueado, saqueada, saqueados ou saqueadas, pelo artigo do nome (ou pela primeira palavra, no nome sem artigo)"""
    w = nome.split()[0].lower()
    if w in ('os', 'as'): return 'saqueados' if w == 'os' else 'saqueadas'
    if w in ('o', 'a'): return 'saqueado' if w == 'o' else 'saqueada'
    return 'saqueado' if w in ('castro', 'vale', 'coval', 'souto', 'pinhal', 'bosque', 'brejo', 'posto') else 'saqueada'


def _blocos(arq):
    if not os.path.exists(arq): return {}
    t = open(arq, encoding='utf-8').read(); out = {}
    for b in BLOCOS:
        m = re.search(rf'<!-- MESTRE:{b} -->\n(.*?)\n<!-- /MESTRE:{b} -->', t, re.S)
        if m: out[b] = m.group(1)
    return out


def escreve(E, velho=None):
    velho = velho or {}
    M = E['mundo']; meta = M.get('meta') or {}; Lg = G.passa('mapa.lugares', E['lugares'], E); C = M['casas']      # (variedade)
    ano0 = meta.get('ano0'); nome = meta.get('nome', 'o mundo')
    cr = publica(E); gs = guerras(cr); ls = lendas(cr, E)
    nobres = sorted([(k, c) for k, c in C.items() if c.get('tipo') == 'nobre'], key=lambda kv: kv[1].get('fundada') or 0)
    reinos = sorted(M['reinos'].values(), key=lambda r: r['fundado'])
    eu = estado.eu(E); p = E['gente'].get(eu) or {}
    nasce = ano0 - p['idade'] if p.get('idade') is not None else None
    casa_eu = C.get(p.get('casa')) or {}
    pai = next((E['gente'][k]['nome'] for k, v in (p.get('lacos') or {}).items() if v in ('pai', 'mãe') and k in E['gente']), None)
    sede_eu = (Lg.get(casa_eu.get('sede')) or {}).get('nome')
    na_forja = 'na forja da família' in str(p.get('sobre') or '')       # só o berço da forja (o nobre, o caçador e a torre não nascem numa forja)
    extra = []                                                          # o personagem entra na linha do tempo
    if casa_eu.get('fundada') and sede_eu:
        extra.append(dict(ano=casa_eu['fundada'], texto=f"Começa a casa dos {casa_eu['nome'][3:]} em {sede_eu}{', gente de forja' if na_forja else ''}: a família de {p.get('nome')}.", onde=casa_eu.get('sede'), tags=['eu']))
    if nasce and sede_eu:
        extra.append(dict(ano=nasce, texto=f"Nasce {p.get('nome')}, dos {casa_eu.get('nome', '')[3:]}" + (f", filho de {pai}{', na forja da família' if na_forja else ''}" if pai else '') + f", em {sede_eu}.", onde=casa_eu.get('sede'), tags=['eu']))
    linha = sorted([e for e in cr if 'casa' not in (e.get('tags') or []) or 'queda' in e['tags'] or e['texto'].split()[1:2] == ['funda']] + extra, key=lambda e: e['ano'])
    O = []; A = O.append
    A(f'# A história de {nome}')
    A('')
    A(f'*O que o reino guarda dos seus {ano0 - reinos[0]["fundado"]} anos: os livros das casas, os cantadores e a memória dos velhos. Hoje é o ano {ano0}.*')
    A('')
    A(f'- O mundo começa a contar no ano {reinos[0]["fundado"]}, quando nasce {reinos[0]["nome"]}. Desde então caíram {sum(1 for r in reinos if r.get("caiu"))} coroas; '
      f'a de hoje é {reinos[-1]["nome"]}, desde {reinos[-1]["fundado"]}' + (f", nas mãos dos {C[reinos[-1]['casa']]['nome'][3:]}" if reinos[-1].get('casa') in C else '') + '.')
    if nasce: A(f'- {p.get("nome")} nasceu no ano {nasce}' + (f', em {sede_eu}' if sede_eu else '') + f': quando ele chegou, o mundo já tinha {nasce - reinos[0]["fundado"]} anos de história.')
    A(f'- Neste livro: {len(reinos)} reinos, {len(nobres)} casas nobres ({sum(len(c["ramo"]) for _, c in nobres)} senhores, um atrás do outro), {len(gs)} guerras, '
      f'{sum(1 for e in cr if "peste" in e["tags"])} pestes, {sum(1 for e in cr if "fome" in e["tags"])} invernos de fome, {len(ls)} lendas.')
    A('- **O que fica fora** (e se descobre jogando, perguntando ou indo lá): as histórias dos mestres ferreiros e das peças de nome, a origem de cada masmorra, '
      'onde está hoje cada peça, e o que o reino não sabe. O mapa do que se conhece de estrada está em `MAPA.svg` (`python3 mapa.py`).')
    A('')
    A('## A história contada')
    A('')
    A('<!-- MESTRE:contada -->'); A(velho.get('contada', VAZIO['contada'])); A('<!-- /MESTRE:contada -->')
    A('')
    A('## Os reinos')
    A('')
    A('| Reino | De | Até | Anos | Como acabou |')
    A('|---|---|---|---|---|')
    for r in reinos:
        cai = next((e['texto'] for e in cr if 'queda' in e['tags'] and 'reino' in e['tags'] and e['ano'] == r.get('caiu')), '')
        A(f"| {r['nome'][:1].upper() + r['nome'][1:]} | {r['fundado']} | {r.get('caiu') or 'hoje'} | {(r.get('caiu') or ano0) - r['fundado']} | "
          + (re.sub(r'^Cai o .+?: ', '', cai) if cai else (f"reina: a coroa é dos {C[r['casa']]['nome'][3:]}" if r.get('casa') in C else 'reina')) + ' |')
    A('')
    A('## A linha do tempo')
    A('')
    A('*Por reino, ano a ano. A troca de senhor em cada casa está no capítulo das casas; aqui ficam as fundações, as quedas, as guerras, as pestes, as fomes e as lendas.*')
    for r in reinos:
        fim = r.get('caiu') or ano0
        A(''); A(f"### {r['nome'][:1].upper() + r['nome'][1:]} ({r['fundado']} a {r.get('caiu') or 'hoje'})"); A('')
        for e in linha:
            if r['fundado'] <= e['ano'] <= fim and not (e['ano'] == fim and r.get('caiu') and 'reino' in e['tags'] and 'queda' not in e['tags']):
                if e['ano'] == r['fundado'] and 'reino' in e['tags'] and 'queda' in e['tags']: continue
                A(f"- **{e['ano']}** — " + (f"**{e['texto']}**" if 'eu' in e['tags'] or 'reino' in e['tags'] else e['texto']))
    ano_ = este_ano(E)
    if ano_:
        A(''); A(f'### Este ano, {ano0} (o que o reino inteiro soube)'); A('')
        for d, t in ano_: A(f'- **Dia {d}** — {t}')
    A('')
    A('## As guerras')
    A('')
    A('| Guerra | Anos | Quem contra quem | O lugar saqueado | Quem venceu |')
    A('|---|---|---|---|---|')
    for g in gs:
        A(f"| {g['nome'][:1].upper() + g['nome'][1:]} | {g['ini']} a {g['fim'] or '?'} | os {g['a']} contra os {g['b']} | {_art(g['onde'])} | os {g['venceu'] or '?'} |")
    A('')
    A('## As casas nobres')
    for k, c in nobres:
        sede = (Lg.get(c['sede']) or {}).get('nome', c['sede']); n = c['nome'][3:]
        coroa = any(r.get('casa') == k for r in reinos if not r.get('caiu'))
        A(''); A(f"### Os {n} — {sede}, desde {c['fundada']}" + (f" (caiu em {c['caiu']})" if not c.get('viva') else '') + (' · a casa da coroa' if coroa else ''))
        A('')
        vivo = c['ramo'][-1] if c.get('viva') and not c['ramo'][-1].get('morre') else None
        if vivo: A(f"- **Hoje:** {vivo['nome']}, senhor desde {vivo['assume']}.")
        else:
            q = next((e['texto'] for e in cr if 'queda' in e['tags'] and k in e['tags']), None)
            A(f"- **A queda:** {q or 'a casa acabou'}")
        ws = [g for g in gs if n in (g['a'], g['b'])]
        if ws:
            A(f"- **As guerras:** {sum(1 for g in ws if g['venceu'] == n)} vencidas, {sum(1 for g in ws if g['venceu'] and g['venceu'] != n)} perdidas: "
              + '; '.join(f"{g['nome']} ({g['ini']}, contra os {g['b'] if g['a'] == n else g['a']}: {'venceu' if g['venceu'] == n else 'perdeu'})" for g in ws) + '.')
        def _um(x):
            if x.get('morre'): return f"{x['nome']} ({x['assume']}–{x['morre']}, {MORTE_DIZ.get(x['como'], x['como'])})"
            if not c.get('viva'): return f"{x['nome']} ({x['assume']}–{c['caiu']}, o último: a casa caiu com ele)"
            return f"{x['nome']} (desde {x['assume']})"
        A(f"- **A linhagem** ({len(c['ramo'])} senhores): " + ' · '.join(_um(x) for x in c['ramo']) + '.')
    A('')
    A('## As lendas')
    A('')
    A('*Os nomes que os cantadores sabem. O que a lenda deixou de peça é das histórias das peças de nome (fora deste livro).*')
    A('')
    A('| Quem | Povo | O feito | Ano | O fim |')
    A('|---|---|---|---|---|')
    for x in ls:
        if x['viva'] or x['ano_m'] == ano0: continue
        A(f"| {x['nome']} | {x['povo']} | {x['feito'] or '?'} | {x['ano'] or '?'} | " + (f"morreu {x['morte']}" + ('' if x['ano_m'] == ano0 else f", em {x['ano_m']}") if x['morte'] else '?') + ' |')
    vv = [x for x in ls if x['viva']]
    mortas_ano = [x for x in ls if x['ano_m'] == ano0]
    if vv or mortas_ano:
        A(''); A('### As lendas vivas'); A('')
        for x in vv: A(f"- **{x['nome']}** ({x['povo']}): {x['feito']} (ano {x['ano']}). Todo o reino sabe o nome.")
        for x in mortas_ano: A(f"- ~~{x['nome']}~~ ({x['povo']}): {x['feito']} (ano {x['ano']}). Morreu {x['morte']}.")
    A('')
    A('## As pestes e as fomes')
    A('')
    for e in cr:
        if 'peste' in e['tags'] or 'fome' in e['tags']: A(f"- **{e['ano']}** — {e['texto']}")
    A('')
    A('## Os lugares: o que cada um lembra')
    A('')
    A('| Lugar | Tipo | O que a história lembra |')
    A('|---|---|---|')
    ordem = {t: i for i, t in enumerate(POVOADOS + ('ermo',))}
    for k, l in sorted(Lg.items(), key=lambda kv: (ordem.get(kv[1].get('tipo'), 9), kv[1].get('nome', ''))):
        if l.get('tipo') not in POVOADOS + ('ermo',): continue
        coisas = []
        casa = next((c for _, c in nobres if c['sede'] == k), None)
        if casa: coisas.append(f"a sede dos {casa['nome'][3:]}" + (f" (caídos em {casa['caiu']})" if not casa.get('viva') else ''))
        if casa_eu.get('sede') == k: coisas.append(f"a casa dos {casa_eu['nome'][3:]}, a família de {p.get('nome')}")
        sq = [g['ini'] for g in gs if g.get('lugar') == k]
        if sq: coisas.append(_sq(l['nome']) + ' em ' + ', '.join(map(str, sq)))
        for e in cr:
            if e.get('onde') != k: continue
            if 'peste' in e['tags']: coisas.append(f"a peste de {e['ano']}")
            elif 'fome' in e['tags']: coisas.append(f"a fome de {e['ano']}")
        for x in ls:
            if x['feito'] and l['nome'] in x['feito']: coisas.append(f"{x['nome']} {x['feito']} ({x['ano']})")
            if x['onde_m'] == k: coisas.append(f"{x['nome']} morreu aqui ({x['ano_m']})")
        if not coisas: coisas = ['nada que se conte']
        tipo = TIPO_DIZ.get(l['tipo'], l['tipo']) + (f" de {l.get('habitat')}" if l['tipo'] == 'ermo' and l.get('habitat') else '')
        A(f"| {l['nome'][:1].upper() + l['nome'][1:]} | {tipo} | {'; '.join(coisas)} |")
    A('')
    for x in G.junta('historia.secao', E): A(x)      # (variedade)
    A(f"## O que {p.get('nome', 'o personagem')} já ouviu")
    A('')
    A('<!-- MESTRE:ouviu -->'); A(velho.get('ouviu', VAZIO['ouviu'])); A('<!-- /MESTRE:ouviu -->')
    A('')
    return '\n'.join(O)


if __name__ == '__main__':
    E = estado.carrega()
    arq = os.path.join(estado.pasta(), 'HISTORIA.md')
    txt = escreve(E, _blocos(arq))
    open(arq, 'w', encoding='utf-8').write(txt)
    print(f'a história: {arq} ({txt.count(chr(10)) + 1} linhas)')
