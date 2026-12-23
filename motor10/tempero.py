"""tempero.py — O FEITIÇO DO SEU JEITO: quem tem mão de Treinado pega um feitiço que já sabe, dá a ele UM GANHO e UMA PERDA, e põe um nome. O feitiço novo entra no catálogo do mundo:
lança-se, ensina-se, escreve-se e grava-se como os outros.

  python3 tempero.py ver [quem=ID]                                    o que dá para temperar, os ganhos e as perdas, o preço e a chance
  python3 tempero.py faz BASE GANHO PERDA "o nome" [blocos=N] [quem=ID]   estuda (os blocos de aprender um do mesmo grau) e, no fim, o dado: 2d20 + a Conjuração contra 28 + 6 por grau

Guardado no mundo (mundo.oculto["feitiço/CHAVE"]); o estado.carrega registra cada um nas duas tabelas, e o motor inteiro os lê pela chave, como os de sempre."""
import re, sys
import tabelas as T, tabelas_magia as TM, tabelas_feiticos as TF


def linhas(base, ganho, perda, nome, autor=None):
    """as duas linhas do feitiço novo, a partir da base"""
    a, b = dict(T.FEITICOS[base]), dict(TM.FEITICOS[base]); g = a['grau']
    for m in (TF.GANHOS[ganho]['muda'], TF.PERDAS[perda]['muda']):
        for k, v in m.items():
            if k == 'mana': a['mana'] = max(1, a['mana'] + (2 if v > 0 and g >= 3 else v))
            elif k == 'vezes': b['vezes'] = b.get('vezes', 1) * v
            elif k in ('alc', 'dur'): b[k] = max(1, b[k] + v)
            else: b[k] = v
    return dict(a, base=base, nome=nome, autor=autor), b


def registra(E):
    """(estado.carrega) põe no catálogo os feitiços que o mundo inventou, ao lado da base na ordem de quem lança sozinho"""
    velhos = [k for k, d in T.FEITICOS.items() if d.get('base')]
    if velhos:                                              # os de outro mundo saem (a prova abre muitos mundos no mesmo processo)
        import agora, magia
        for k in velhos: T.FEITICOS.pop(k); TM.FEITICOS.pop(k, None); agora.FEITICO_FAZ.pop(k, None)
        for nm in ('ORDEM_ROBO', 'DANO_ROBO'): setattr(magia, nm, tuple(k for k in getattr(magia, nm) if k not in velhos))
    for k, r in (((E.get('mundo') or {}).get('oculto')) or {}).items():
        if not k.startswith('feitiço/') or not isinstance(r, dict) or r.get('base') not in T.FEITICOS: continue
        ch = k[8:]; T.FEITICOS[ch], TM.FEITICOS[ch] = linhas(r['base'], r['ganho'], r['perda'], r['nome'], r.get('autor'))
        import agora, magia
        if r['base'] in agora.FEITICO_FAZ: agora.FEITICO_FAZ[ch] = agora.FEITICO_FAZ[r['base']] + f" ({TF.GANHOS[r['ganho']]['diz']}; {TF.PERDAS[r['perda']]['diz']})"
        for nm in ('ORDEM_ROBO', 'DANO_ROBO'):
            L = getattr(magia, nm)
            if r['base'] in L and ch not in L: i = L.index(r['base']); setattr(magia, nm, L[:i] + (ch,) + L[i:])


def pode(E, pid):
    """[(base, ganhos que cabem, perdas que cabem)] dos feitiços que a mão da pessoa já tempera"""
    import magia_mundo as MM
    p = E['gente'][pid]; out = []
    for f in p.get('feiticos') or []:
        d = T.FEITICOS[f]; t = TM.FEITICOS[f]
        if d.get('base') or d['grau'] not in TF.TEMPERO['mao'] or t['tipo'] == 'rito' or MM.mao(p, MM.trad_de(p, f)) < TF.TEMPERO['mao'][d['grau']]: continue
        out.append((f, [k for k, x in TF.GANHOS.items() if x['cabe'](t, d['mana'])], [k for k, x in TF.PERDAS.items() if x['cabe'](t, d['mana'])]))
    return out


def meus(E, pid): return [k[8:] for k, r in (((E.get('mundo') or {}).get('oculto')) or {}).items() if k.startswith('feitiço/') and isinstance(r, dict) and r.get('autor') == pid]
def cabem(p, t): import magia_mundo as MM; m = MM.mao(p, t); return max([0] + [n for k, n in TF.TEMPERO['por_mao'].items() if k <= m])


def _pede(E, pid, base):
    import magia_mundo as MM, talento, tabelas_magia_mundo as W
    p = E['gente'][pid]; t = MM.trad_de(p, base); return talento.blocos(p, t, W.ESTUDO[T.FEITICOS[base]['grau']]), TF.TEMPERO['contra'] + TF.TEMPERO['por_grau'] * T.FEITICOS[base]['grau']


def ver(E, pid):
    import magia_mundo as MM
    p = E['gente'][pid]; P = pode(E, pid); n = len(meus(E, pid)); L = [f"{p['nome']}, OS FEITIÇOS DO SEU JEITO: {n or 'nenhum'} feito{'s' if n > 1 else ''}, cabem {cabem(p, p.get('tradicao') or 'arcano')} (a mão de {T.MAESTRIAS[TF.TEMPERO['mao'][1]]} abre a porta; sobe com ela)."]
    if not P: return L[0] + f" Hoje, nenhum: pede a mão de {T.MAESTRIAS[4]} na tradição (graus 1 e 2), {T.MAESTRIAS[6]} (grau 3) ou {T.MAESTRIAS[8]} (grau 4)."
    for f, g, q in P: b, c = _pede(E, pid, f); L.append(f"- {T.nome_feitico(f)} (grau {T.FEITICOS[f]['grau']}): {b} blocos de estudo, e o dado contra {c} · ganho: {', '.join(g)} · perda: {', '.join(q)}")
    L += ['Os ganhos: ' + ' · '.join(f"{k}: {x['diz']}" for k, x in TF.GANHOS.items()), 'As perdas: ' + ' · '.join(f"{k}: {x['diz']}" + (f" ({x['quanto']})" if x.get('quanto') else '') for k, x in TF.PERDAS.items()), '`tempero.py faz FEITIÇO GANHO PERDA "o nome que você der"`']
    return '\n'.join(L)


def faz(E, pid, base, ganho, perda, nome, blocos=None):
    import ato, estado, magia_cena, magia_mundo as MM, noticias, talento, teste, tabelas_magia_mundo as W
    p = estado.presente(E, pid, 'estudar aqui'); P = {f: (g, q) for f, g, q in pode(E, pid)}; t = MM.trad_de(p, base) if base in T.FEITICOS else None
    if base not in P: sys.exit(f"{p['nome']} não tempera {T.nome_feitico(base)}: tem de saber o feitiço (de luta, dos graus 1 a 4) e ter a mão que o grau pede (`tempero.py ver`)")
    if ganho not in P[base][0]: sys.exit(f"o ganho em {T.nome_feitico(base)} é um de: {', '.join(P[base][0])}")
    if perda not in P[base][1]: sys.exit(f"a perda em {T.nome_feitico(base)} é uma de: {', '.join(P[base][1])}")
    if TF.PERDAS[perda].get('contra') == ganho: sys.exit(f"{ganho} e {perda} se desfazem: escolha outra perda")
    nome = ' '.join((nome or '').split()); ch = re.sub(r'[^\w-]', '', nome.lower().replace(' ', '-'))
    if not 3 <= len(nome) <= 30 or not ch: sys.exit('dê um nome ao feitiço, de 3 a 30 letras: "Agulha da Névoa"')
    if any(T.chave_nome(nome) in (T.chave_nome(k), T.chave_nome(T.nome_feitico(k))) for k in T.FEITICOS): sys.exit(f'já há um feitiço com o nome "{nome}": dê outro')      # (a equipe, MAGIA) sem acento e sem hífen também: a ordem lê o nome assim
    if len(meus(E, pid)) >= cabem(p, t): sys.exit(f"a mão de {T.MAESTRIAS[MM.mao(p, t)]} guarda {cabem(p, t)} feitiços próprios, e {p['nome']} já tem {len(meus(E, pid))}")
    m = (p.get('marca') or {}).get('tempero'); m = m if isinstance(m, dict) and m.get('chave') == ch and m.get('base') == base else dict(chave=ch, base=base, feitos=0)
    quer, contra = _pede(E, pid, base); feitos = 0; pq = None; alvo = None if blocos is None else int(blocos)
    while m['feitos'] < quer and (alvo is None or feitos < alvo):
        m = dict(m, feitos=m['feitos'] + 1)
        n, pq = ato.passa(E, pid, 1, 'estudar', esforco=W.ESTUDO_ESFORCO, mais=lambda i: [['pessoa', pid, 'treino.' + t, 'soma', 1], ['pessoa', pid, 'marca.tempero', 'poe', m]], texto=f"{p['nome']} trabalha num feitiço próprio", uso='estudo')
        feitos += n
        if not n or pq: break
    p = E['gente'][pid]; txt = f"{p['nome']} trabalha em {nome} {estado.tantos(feitos, 'bloco')} ({m['feitos']} de {quer})"
    if m['feitos'] < quer or p['estado'] != 'vivo': return txt + (f'. PAROU: {pq}' if pq else '.')
    r = magia_cena._rola(E, pid, base, f'o feitiço próprio ({nome})', contra); ef = talento.mostra(E, pid) if talento.decidiu(r) else []
    if not r['passou']:
        estado.aplica(E, 'estudar', ef + [['pessoa', pid, 'marca.tempero', 'poe', dict(m, feitos=int(quer * (1 - TF.TEMPERO['perde'])))], ['ferida', pid, 'abre', 'braços', False]], onde=p['lugar'], quem=[pid], texto=f"o feitiço de {p['nome']} estoura na mão")
        return txt + '\n' + teste.diz(E, r) + f"\nO feitiço ESTOURA na mão (uma ferida leve no braço): metade do estudo se perde. Falta de novo {quer - int(quer * (1 - TF.TEMPERO['perde']))}."
    reg = dict(base=base, ganho=ganho, perda=perda, nome=nome, autor=pid, dia=E['relogio']['dia'])
    estado.aplica(E, 'estudar', ef + [['mundo', 'oculto', 'feitiço/' + ch, 'poe', reg], ['pessoa', pid, 'marca.tempero', 'poe', None]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} faz um feitiço que não existia: {nome}")
    registra(E); a, b = T.FEITICOS[ch], TM.FEITICOS[ch]
    estado.aplica(E, 'estudar', [['pessoa', pid, 'feitico', 'aprende', ch]] + noticias.nova(E, p['lugar'], f"{p['nome']} lançou um feitiço que ninguém conhecia: {nome}", 1, ('magia',)), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} aprende {nome}")
    return txt + '\n' + teste.diz(E, r) + f"\nNASCE {nome.upper()} (de {T.nome_feitico(base)}): {TF.GANHOS[ganho]['diz']}; {TF.PERDAS[perda]['diz']}. {a['mana']} de Mana" + (f", {b['alc']} casas" if b.get('alc') else '') + '. É seu: ninguém mais o sabe, até você ensinar.'


def voce(E, pid):
    """a linha do "Você" da MESA: quantos cabem, ou o que está a meio"""
    p = E['gente'][pid]; m = (p.get('marca') or {}).get('tempero')
    if isinstance(m, dict): return [f"O feitiço próprio, a meio: {m['chave'].replace('-', ' ')} ({m['feitos']} de {_pede(E, pid, m['base'])[0]} blocos)."]
    n = cabem(p, p['tradicao']) - len(meus(E, pid)) if p.get('tradicao') else 0
    return [f"Você já pode fazer um feitiço do seu jeito (cabem mais {n}: `tempero.py ver`)."] if n > 0 and pode(E, pid) else []


def main(a=None):
    import ato, estado
    a = sys.argv[1:] if a is None else list(a); op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos or pos[0] not in ('ver', 'faz'): print(__doc__); return
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(f'não há a pessoa "{pid}"')
    if pos[0] == 'ver': print(ver(E, pid)); return
    pos = T.feitico_dito(pos, 1, E['gente'][pid].get('feiticos') or ())      # (a equipe, MAGIA) "lança de fogo", em três palavras
    if len(pos) < 5: sys.exit('`tempero.py faz FEITIÇO GANHO PERDA "o nome"`')
    out = faz(E, pid, *pos[1:5], blocos=op.get('blocos')); estado.grava(E); print(out); print(ato.ultima_linha(E, pid))


if __name__ == '__main__': main()
