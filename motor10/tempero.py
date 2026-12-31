"""tempero.py — O FEITIÇO DO SEU JEITO: quem tem mão de Treinado pega um feitiço que já sabe, dá a ele UM GANHO e UMA PERDA, e põe um nome. O feitiço novo entra no catálogo do mundo:
lança-se, ensina-se, escreve-se e grava-se como os outros.

  python3 tempero.py ver [quem=ID]                                    o que dá para temperar, os ganhos e as perdas, o preço e a chance
  python3 tempero.py faz BASE GANHO PERDA "o nome" [blocos=N] [quem=ID]   estuda (os blocos de aprender um do mesmo grau) e, no fim, o dado: 2d20 + a Conjuração contra 28 + 6 por grau
  python3 tempero.py segue [blocos=N]                                 continua o que ficou a meio (a MESA diz qual); começar um de outro feitiço antes de acabar pede `larga=sim`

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
    return dict(a, base=base, nome=nome, autor=autor, perda=perda), b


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
        if r['base'] in agora.FEITICO_FAZ: agora.FEITICO_FAZ[ch] = agora.FEITICO_FAZ[r['base']] + f"; {TF.GANHOS[r['ganho']]['diz']}; {TF.PERDAS[r['perda']]['diz']}"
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


def chance(E, pid, base):
    """(a equipe, MAGIA) a chance do dado que fecha o estudo, com a mão, o foco e o corpo de hoje: a conta do magia_cena._rola, sem rolar. O dom que ele ainda não viu fica de fora (a mesa não o entrega)"""
    import corpo, estado, math, magia_mundo as MM
    p = E['gente'][pid]; t = MM.trad_de(p, base)
    return T.chance_teste(math.ceil(_pede(E, pid, base)[1] - int(MM.conjuracao(E, pid, t, visivel=True)) - corpo.pena(p, estado.agora(E))), n=T.dados_meia(p['atributos'][T.TRADICOES[t]]))


def a_meio(p): m = (p.get('marca') or {}).get('tempero'); return m if isinstance(m, dict) else None
def _qual(m): return m.get('nome') or m['chave'].replace('-', ' ')


def ver(E, pid):
    import magia_mundo as MM
    p = E['gente'][pid]; P = pode(E, pid); n = len(meus(E, pid)); L = [f"{p['nome']}, OS FEITIÇOS DO SEU JEITO: {n or 'nenhum'} feito{'s' if n > 1 else ''}, cabem {cabem(p, p.get('tradicao') or 'arcano')} (a mão de {T.MAESTRIAS[TF.TEMPERO['mao'][1]]} abre a porta; sobe com ela)."]
    if not P: return L[0] + f" Hoje, nenhum: pede a mão de {T.MAESTRIAS[4]} na tradição (graus 1 e 2), {T.MAESTRIAS[6]} (grau 3) ou {T.MAESTRIAS[8]} (grau 4)."
    for k in meus(E, pid):                                  # (a conferência) a lista dizia "1 feito" e não dizia qual nem o que ele faz
        x = T.FEITICOS.get(k) or {}; r = E['mundo']['oculto']['feitiço/' + k]; L.append(f"- FEITO: {T.nome_feitico(k)} (de {T.nome_feitico(r['base'])}): {TF.GANHOS[r['ganho']]['diz']}; {TF.PERDAS[r['perda']]['diz']}. {x.get('mana')} de Mana" + (f", {TM.FEITICOS[k]['alc']} casas" if TM.FEITICOS[k].get('alc') else ''))
    if a_meio(p): m = a_meio(p); L.append(f"A MEIO: {_qual(m)}, de {T.nome_feitico(m['base'])} ({m['feitos']} de {_pede(E, pid, m['base'])[0]} blocos): `tempero.py segue`.")
    for f, g, q in P: b, c = _pede(E, pid, f); L.append(f"- {T.nome_feitico(f)} (grau {T.FEITICOS[f]['grau']}): {b} blocos de estudo, e o dado contra {c}: passa {round(100 * chance(E, pid, f))}%, hoje · ganho: {', '.join(g)} · perda: {', '.join(q)}")
    L.append('O dado rola uma vez, no fim do estudo. Se falha, o feitiço estoura na mão: uma ferida leve no braço, e metade do estudo se perde.')
    L += ['Os ganhos: ' + ' · '.join(f"{k}: {x['diz']}" for k, x in TF.GANHOS.items()), 'As perdas: ' + ' · '.join(f"{k}: {x['diz']}" + (f" ({x['quanto']})" if x.get('quanto') else '') for k, x in TF.PERDAS.items()), '`tempero.py faz FEITIÇO GANHO PERDA "o nome que você der"`']
    return '\n'.join(L)


def faz(E, pid, base, ganho, perda, nome, blocos=None, larga=False):
    import ato, estado, magia_cena, magia_mundo as MM, noticias, talento, teste, tabelas_magia_mundo as W
    p = estado.presente(E, pid, 'estudar aqui'); P = {f: (g, q) for f, g, q in pode(E, pid)}; t = MM.trad_de(p, base) if base in T.FEITICOS else None
    if base not in P: sys.exit(f"{p['nome']} não tempera {T.nome_feitico(base)}: tem de saber o feitiço (de luta, dos graus 1 a 4) e ter a mão que o grau pede (`tempero.py ver`)")
    if ganho not in P[base][0]: sys.exit(f"o ganho em {T.nome_feitico(base)} é um de: {', '.join(P[base][0])}")
    if perda not in P[base][1]: sys.exit(f"a perda em {T.nome_feitico(base)} é uma de: {', '.join(P[base][1])}")
    if TF.PERDAS[perda].get('contra') == ganho: sys.exit(f"{ganho} e {perda} se desfazem: escolha outra perda")
    nome = ' '.join((nome or '').split()); ch = re.sub(r'[^\w-]', '', nome.lower().replace(' ', '-'))
    if not re.fullmatch(r"[^\W_][\w' ’-]{1,28}[\w]", nome): sys.exit('dê um nome ao feitiço, de 3 a 30 letras (só letras, números, espaço, hífen e apóstrofo: é por ele que a ordem o acha): "Agulha da Névoa"')
    if any(T.chave_nome(nome) in (T.chave_nome(k), T.chave_nome(T.nome_feitico(k))) for k in T.FEITICOS): sys.exit(f'já há um feitiço com o nome "{nome}": dê outro' if not (T.FEITICOS.get(ch) or {}).get('var') else f'"{nome}" não soa como feitiço seu: dê outro nome')      # (a equipe, MAGIA) sem acento e sem hífen também: a ordem lê o nome assim (variedade)
    if ch in T.FEITICOS: sys.exit(f'o nome "{nome}" se confunde com {T.nome_feitico(ch)}: dê outro')      # (a conferência) "Olho d'Água" escrevia por cima de "Olho dÁgua"
    pal = nome.split(); k, n = next(((k, n) for n in range(len(pal) - 1, 0, -1) for k in [T.acha_feitico(pal[:n])[0]] if k and T.acha_feitico(pal[:n])[1] == n), (None, 0))
    if k and T.chave_nome(pal[n]) in TF.PALAVRA_DA_ORDEM: sys.exit(f'"{nome}" é como se manda {T.nome_feitico(k)} na luta ("{pal[n]}" é palavra da ordem): dê outro nome')      # (a conferência) "Seta Cheia" roubava a ordem da seta cheia
    if len(meus(E, pid)) >= cabem(p, t): sys.exit(f"a mão de {T.MAESTRIAS[MM.mao(p, t)]} guarda {cabem(p, t)} feitiços próprios, e {p['nome']} já tem {len(meus(E, pid))}")
    m = a_meio(p)
    if m and m['base'] != base and m['feitos'] and not larga: sys.exit(f"{_qual(m)} está a meio ({m['feitos']} de {_pede(E, pid, m['base'])[0]} blocos): `tempero.py segue` continua; para o largar e começar {nome}, a mesma ordem com `larga=sim`. Nada mudou.")      # (a equipe, MAGIA) o estudo de um não se perdia calado
    m = dict(chave=ch, base=base, ganho=ganho, perda=perda, nome=nome, feitos=m['feitos'] if m and m['base'] == base else 0)      # o ganho, a perda e o nome ficam escritos (a sessão que continua não os sabia); no mesmo feitiço, trocam-se até o dado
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
        return txt + '\n' + teste.diz(E, r) + f"\nO feitiço ESTOURA na mão (uma ferida leve no braço): metade do estudo se perde. Falta de novo {quer - int(quer * (1 - TF.TEMPERO['perde']))}: `tempero.py segue`."
    reg = dict(base=base, ganho=ganho, perda=perda, nome=nome, autor=pid, dia=E['relogio']['dia'])
    estado.aplica(E, 'estudar', ef + [['mundo', 'oculto', 'feitiço/' + ch, 'poe', reg], ['pessoa', pid, 'marca.tempero', 'poe', None]], onde=p['lugar'], quem=[pid], texto=f"{p['nome']} faz um feitiço que não existia: {nome}")
    registra(E); a, b = T.FEITICOS[ch], TM.FEITICOS[ch]
    estado.aplica(E, 'estudar', [['pessoa', pid, 'feitico', 'aprende', ch]] + noticias.nova(E, p['lugar'], f"{p['nome']} lançou um feitiço que ninguém conhecia: {nome}", 1, ('magia',)), onde=p['lugar'], quem=[pid], texto=f"{p['nome']} aprende {nome}")
    return txt + '\n' + teste.diz(E, r) + f"\nNASCE {nome.upper()} (de {T.nome_feitico(base)}): {TF.GANHOS[ganho]['diz']}; {TF.PERDAS[perda]['diz']}. {a['mana']} de Mana" + (f", {b['alc']} casas" if b.get('alc') else '') + f". É seu: ninguém mais o sabe, até você ensinar (`magia_mundo.py estudar {ch} com={pid} quem=ID`: quem aprende paga o seu salário por bloco)."


def voce(E, pid):
    """a linha do "Você" da MESA: quantos cabem, ou o que está a meio"""
    p = E['gente'][pid]; m = a_meio(p)
    if m: return [f"O feitiço próprio, a meio: {_qual(m)}, de {T.nome_feitico(m['base'])} ({m['feitos']} de {_pede(E, pid, m['base'])[0]} blocos; `tempero.py segue`)."]
    n = cabem(p, p['tradicao']) - len(meus(E, pid)) if p.get('tradicao') else 0
    return [f"Você já pode fazer um feitiço do seu jeito (cabem mais {n}: `tempero.py ver`)."] if n > 0 and pode(E, pid) else []


def main(a=None):
    import ato, estado
    a = sys.argv[1:] if a is None else list(a); op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if not pos or pos[0] not in ('ver', 'faz', 'segue'): print(__doc__); return
    E = estado.carrega(); pid = op.get('quem') or estado.eu(E)
    if pid not in E['gente']: sys.exit(estado.falta_pessoa(pid))
    if pos[0] == 'ver': __import__('sombra').palavras('tempero', pos, op); print(ver(E, pid)); return
    if pos[0] == 'segue':
        m = a_meio(E['gente'][pid]) or sys.exit('nenhum feitiço próprio a meio: `tempero.py ver` diz o que dá para fazer'); pos = ['faz'] + [m[k] for k in ('base', 'ganho', 'perda', 'nome')]
    pos = T.feitico_dito(pos, 1, E['gente'][pid].get('feiticos') or ())      # (a equipe, MAGIA) "lança de fogo", em três palavras
    pos = __import__('sombra').palavras('tempero', pos, op)      # (o que sobra) a palavra e a opção que o comando não conhece recusam aqui: tabelas_palavras.py
    if len(pos) < 5: sys.exit('`tempero.py faz FEITIÇO GANHO PERDA "o nome"`')
    out = faz(E, pid, *pos[1:5], blocos=op.get('blocos'), larga=op.get('larga') == 'sim'); estado.grava(E); print(out); print(ato.ultima_linha(E, pid))


if __name__ == '__main__': main()
