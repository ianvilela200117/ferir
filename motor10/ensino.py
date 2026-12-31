#!/usr/bin/env python3
"""ensino.py — A LIÇÃO DE MAGIA: quem ensina, e por quanto (a equipe, frente MAGIA; o espião, 13 e 21).

Feitiço se aprende de quem o sabe, e a lição custa o salário dele por bloco (magia_mundo.estudar). Duas portas abrem a lição sem pagar tudo:
  A CASA. Quem criou o personagem (o laço de mestre, de pai ou de mãe, que vem do berço) ensina sem cobrar os truques da casa e o PRIMEIRO feitiço, à escolha dele. A escolha é uma só: fica em
    marca.licao_casa no primeiro bloco. O resto sai pelo preço de sempre: a casa ensina a andar, não sustenta.
  O PEDIDO GANHO NA FALA. O tamanho do pedido é o do feitiço (tabelas_feiticos.ENSINO: o truque e o grau 1, médio; o grau 2, grande; o 3 e o 4, absurdo). Ganhou por 6 ou mais: de graça. Ganhou
    COM UM PREÇO: ele escolhe pela letra, e a letra já vale (em serviço: um bloco de trabalho por lição; um prazo; metade da prata; ou desiste). O "não" vale por uma semana. O combinado nasce
    do próprio dado (marca.ensina, por feitiço) e dura até ele aprender: antes, um 53 contra 30 se perdia, porque nada no motor o lia. A técnica pedida assim e ganha por 6 ou mais também
    vale (marca.ensino_aceito, que o habilidade.ensina já lia, e que o Mestre tinha de escrever à mão).

Uso:
  python3 fala.py conta QUEM ensina=FEITIÇO [jeito=manso|firme|duro]        a chance de ele ensinar sem cobrar, sem rolar
  python3 fala.py pede QUEM ensina=FEITIÇO ["o quê"] [jeito=]               o pedido: o dado, uma vez
  python3 ensino.py combina FEITIÇO com=QUEM graca|servico|metade|prazo     SÓ O MESTRE: o que se combinou na cena, sem dado (uma troca, uma dívida, um presente)
Quem ensina aqui, e o que ele tem combinado, a MESA diz ("A magia daqui"; e no "Você" de quem não segue tradição)."""
import sys
import estado, tabelas as T, tabelas_mundo as M, tabelas_habilidades as H, tabelas_magia as TM, tabelas_feiticos as TF

N = TF.ENSINO
CRIA = ('mestre', 'pai', 'mãe')
_nf = T.nome_feitico
def _cap(x): return x[:1].upper() + x[1:]
def _m(p, k): v = (p.get('marca') or {}).get(k); return v if isinstance(v, dict) else {}
def cheio(E, mestre): return M.SALARIO[E['gente'][mestre].get('grau_oficio', 'diarista')]
def criou(E, pid, mestre): return bool(E['gente'][pid].get('jogador')) and (E['gente'][pid].get('lacos') or {}).get(mestre) in CRIA
def combinado(p, mestre, f): c = _m(p, 'ensina').get(f); return c if c and c['com'] == mestre and c['como'] != 'nao' else None


# ---------- o preço da lição ----------
def conta(E, pid, mestre, f):
    """o que a lição deste feitiço custa com esta pessoa, hoje: dict(prata: por bloco, servico: blocos de trabalho por lição, diz: a razão ('' no preço de sempre))"""
    p = E['gente'][pid]; c = combinado(p, mestre, f); ch = cheio(E, mestre); r = lambda prata, diz='', servico=0: dict(prata=prata, servico=servico, diz=diz)
    if c:
        if c['como'] == 'prazo' and E['relogio']['dia'] < c['dia']: return r(ch, f"de graça só do Dia {c['dia']} em diante")
        if c['como'] == 'metade': return r(max(1, int(ch * N['metade'])), 'o combinado: metade da prata')
        if c['como'] == 'servico': return r(0, 'o combinado: em serviço', N['servico'])
        return r(0, 'o combinado: sem cobrar')
    if criou(E, pid, mestre):
        if T.FEITICOS[f]['grau'] == 0: return r(0, 'quem criou você não cobra truque')
        if (p.get('marca') or {}).get('licao_casa') in (None, f): return r(0, 'quem criou você não cobra o primeiro feitiço')
    return r(ch)


def comeca(E, pid, mestre, f):
    """(magia_mundo.estudar, no bloco da lição) a escolha do primeiro feitiço da casa: uma só, e fica escrita quando a lição começa"""
    p = E['gente'][pid]
    return [['pessoa', pid, 'marca.licao_casa', 'poe', f]] if mestre and T.FEITICOS[f]['grau'] and criou(E, pid, mestre) and not combinado(p, mestre, f) and not (p.get('marca') or {}).get('licao_casa') else []


def acaba(E, pid, f):
    """(magia_mundo.estudar, ao aprender) o combinado cumprido sai da ficha"""
    m = _m(E['gente'][pid], 'ensina'); return [['pessoa', pid, 'marca.ensina', 'poe', {k: v for k, v in m.items() if k != f} or None]] if f in m else []


def caminho(E, pid, mestre, f):
    """na recusa de quem não tem a prata: por onde se aprende sem ela"""
    c = _m(E['gente'][pid], 'ensina').get(f) or {}
    if c.get('com') == mestre and c['como'] == 'nao' and E['relogio']['dia'] < c['dia']: return f" (já disse não a ensinar por menos: ouve de novo no Dia {c['dia']})"
    return f" (dá para pedir que ensine por menos: `fala.py conta {mestre} ensina={f}` mostra a chance)"


# ---------- o pedido, na fala ----------
def _so(txt): return ' ' + ' '.join(''.join(c if c.isalnum() else ' ' for c in T.chave_nome(txt or '')).split()) + ' '


def do_texto(E, pid, ouvinte, txt):
    """o feitiço (ou a técnica) que este pedido quer aprender, lido nas palavras dele: tem de falar em ensinar e dizer o nome de um que quem ouve sabe e ele não. (tipo, chave) ou None"""
    t = _so(txt); p, o = E['gente'][pid], E['gente'].get(ouvinte) or {}
    if ' ensin' not in t: return None
    fs = [f for f in o.get('feiticos') or [] if f not in (p.get('feiticos') or []) and T.FEITICOS[f]['grau'] <= 4 and _so(_nf(f)) in t and (f != 'ler' or ' feitic' in t or ' rito ' in t)]      # "ler" é também o que se faz com letras
    if fs: return 'feitico', max(fs, key=len)
    hs = [k for k in o.get('habilidades') or {} if k in H.HABILIDADES and k not in (p.get('habilidades') or {}) and (_so(H.HABILIDADES[k]['nome'].split(' ', 1)[-1]) in t or _so(k) in t)]
    return ('tecnica', max(hs, key=len)) if hs else None


def degrau(x): return N['degrau'][T.FEITICOS[x[1]]['grau']] if x[0] == 'feitico' else 'medio'
def _nome(x): return _nf(x[1]) if x[0] == 'feitico' else H.HABILIDADES[x[1]]['nome']


def _acha(E, pid, ouvinte, dito):
    """`ensina=`: o feitiço ou a técnica pelo nome, conferidos: quem ouve sabe, ele não, e pode aprender. Recusa antes de qualquer dado"""
    p, o = E['gente'][pid], E['gente'][ouvinte]; f = T.acha_feitico(str(dito).replace('_', ' ').split(), o.get('feiticos') or ())[0]; f = None if f and T.FEITICOS[f].get('var') and __import__('elementos_var').calado(E, pid, f) and f not in (o.get('feiticos') or ()) else f; k = None if f else H.chave(str(dito).replace('_', ' ')) or H.chave(dito)      # (variedade) o que ninguém contou não tem nome
    if not f and not k: sys.exit(f'não conheço "{dito}"{T.quis_dizer(dito)}. {o["nome"]} sabe: {", ".join(_nf(x) for x in o.get("feiticos") or []) or "nenhum feitiço"}')
    if k:
        if k not in (o.get('habilidades') or {}): sys.exit(f"{o['nome']} não tem {H.HABILIDADES[k]['nome']}: não ensina o que não sabe")
        if k in (p.get('habilidades') or {}): sys.exit(f"{p['nome']} já tem {H.HABILIDADES[k]['nome']}")
        return 'tecnica', k
    d = T.FEITICOS[f]
    if f in (p.get('feiticos') or []): sys.exit(f"{p['nome']} já sabe {_nf(f)}")
    if f not in (o.get('feiticos') or []): sys.exit(f"{o['nome']} não sabe {_nf(f)}: não ensina o que não sabe")
    if d['de'] != 'todas' and d['de'] != (p.get('tradicao') or 'arcano'): import magia_mundo as MM; sys.exit(f"{_nf(f).capitalize()} é d{MM.A_TRAD[d['de']]}: {p['nome']} " + (f"segue {MM.A_TRAD[p['tradicao']]} (uma tradição por pessoa)" if p.get('tradicao') else 'não segue essa tradição'))
    if d['grau'] > 4: sys.exit(f"{_nf(f).capitalize()} é de grau 5: ninguém vivo o ensina")
    return 'feitico', f


def le(E, pid, pos, op):
    """(fala.py, a linha de comando) `ensina=FEITIÇO`: o tamanho do pedido e as palavras saem do feitiço, iguais nos dois passos (o `conta`, sem rolar, e o `pede`)"""
    if not op.get('ensina') or not pos or pos[0] not in ('conta', 'pede') or len(pos) < 2: return pos
    if pos[1] not in E['gente']: sys.exit(f'não há a pessoa "{pos[1]}"')
    x = _acha(E, pid, pos[1], op['ensina']); d = degrau(x); resto = [y for i, y in enumerate(pos[2:]) if i or T.chave_nome(y) not in H.FALA_DEGRAUS]; pedido(E, pid, pos[1], d, f'ensinar {_nome(x)}')
    if pos[0] == 'pede': return ['pede', pos[1], d, (f'{resto[0]}: ' if resto else '') + f'ensinar {_nome(x)} sem cobrar']
    c = conta(E, pid, pos[1], x[1]) if x[0] == 'feitico' else None
    print(f"Que {E['gente'][pos[1]]['nome']} ensine {_nome(x)} sem cobrar" + (f" (hoje a lição custa {c['prata']} de prata por bloco)" if c else '') + f". Rolar: `fala.py pede {pos[1]} ensina={x[1]}`" + (f". Um \"não\" vale por {N['nao']} dias." if c else '.'))
    return ['conta', pos[1], d]


def pedido(E, pid, ouvinte, deg, txt):
    """(fala.pede, antes do dado) este pedido é de ensino? (tipo, chave) ou None. Recusa, sem rolar, o que já é de graça, o "não" de dias atrás e o pedido dito menor do que é"""
    x = do_texto(E, pid, ouvinte, txt)
    if not x: return None
    p, o = E['gente'][pid], E['gente'][ouvinte]; d = degrau(x)
    if x[0] == 'tecnica' and (e := __import__('evolui').nao_se_ensina(p, x[1])): sys.exit(f'{e}. Nada rolou.')      # (a equipe, evolui) a que já virou trança, e a que ninguém ensina: antes do dado, e não depois
    if x[0] == 'feitico':
        c = _m(p, 'ensina').get(x[1]) or {}; k = conta(E, pid, ouvinte, x[1])
        if not k['prata']: sys.exit(f"{o['nome']} já ensina {_nome(x)} a {p['nome']} sem prata ({k['diz']}): `magia_mundo.py estudar {x[1]} com={ouvinte}`. Nada rolou.")
        if c.get('com') == ouvinte and c['como'] == 'nao' and E['relogio']['dia'] < c['dia']: sys.exit(f"{o['nome']} já disse não a ensinar {_nome(x)} sem cobrar: ouve esse pedido de novo no Dia {c['dia']}. Nada rolou.")
        q = next((q for q in E['turno'].get('perguntas') or [] if (q.get('ensina') or {}).get('f') == x[1] and q['ensina']['com'] == ouvinte), None)
        if q: sys.exit(f"{o['nome']} já aceitou ensinar {_nome(x)}, com um preço: falta escolher qual (a pergunta {q['n']}). Nada rolou.")
        if c.get('com') == ouvinte and c['como'] in ('metade', 'prazo'): sys.exit(f"isso já está combinado com {o['nome']} ({_como(c)}). Nada rolou.")
    if H.FALA_ORDEM.index(deg) < H.FALA_ORDEM.index(d): sys.exit(f"ensinar {_nome(x)} sem cobrar é pedido {H.FALA_DIZ[d]}, não {H.FALA_DIZ[deg]}: mostre a chance certa antes, `fala.py conta {ouvinte} ensina={x[1]}`. Nada rolou.")
    return x


def _poe(p, pid, f, reg): return ['pessoa', pid, 'marca.ensina', 'poe', dict(_m(p, 'ensina'), **{f: reg})]


def caiu(E, pid, ouvinte, x, fx, diz):
    """(fala.pede, depois do dado) o que a faixa vale para o ensino: de graça, já combinado; o "não", por uma semana. Com um preço, quem decide é a letra (respondeu). Devolve os efeitos"""
    p, o = E['gente'][pid], E['gente'][ouvinte]; dia = E['relogio']['dia']
    if x[0] == 'tecnica':
        if fx != 'bem': return []
        diz.append(f"COMBINADO: {o['nome']} ensina {_nome(x)} sem cobrar (`habilidade.py ensina {ouvinte} {x[1]}`)"); return [['pessoa', pid, 'marca.ensino_aceito', 'poe', dict(mestre=ouvinte, chave=x[1], dia=dia)]]
    if fx == 'bem': diz.append(f"COMBINADO: {o['nome']} ensina {_nome(x)} sem cobrar (`magia_mundo.py estudar {x[1]} com={ouvinte}`)"); return [_poe(p, pid, x[1], dict(com=ouvinte, como='graca', dia=dia))]
    if fx in ('nao', 'ofende'): diz.append(f"não ouve esse pedido de ensino de novo antes do Dia {dia + N['nao']}"); return [_poe(p, pid, x[1], dict(com=ouvinte, como='nao', dia=dia + N['nao']))]
    return []


def opcoes(E, ouvinte, x):
    """(fala.pede, a pergunta do "ganha com um preço") as três trocas do ensino de um feitiço, com os números, e desistir"""
    if not x or x[0] != 'feitico': return None
    ch = cheio(E, ouvinte)
    return [f"a=em serviço: sem prata, e cada bloco de lição custa mais {estado.tantos(N['servico'], 'bloco', 'blocos')} de trabalho na casa de quem ensina", f"b=um prazo: de graça, do Dia {E['relogio']['dia'] + N['prazo']} em diante",
            f"c=metade da prata: {max(1, int(ch * N['metade']))} por bloco, e não {ch}", 'd=desisto do pedido']


def guarda(E, ouvinte, x):
    """a pergunta que acabou de se abrir guarda de que ensino fala: a letra a aplica"""
    if x and x[0] == 'feitico': E['turno']['perguntas'][-1]['ensina'] = dict(com=ouvinte, f=x[1], dia=E['relogio']['dia'] + N['prazo'])


def respondeu(E, pares, abertas):
    """(leva_magia.respondeu, que o turno.responde chama) a letra da troca vira o combinado, na hora"""
    out = []; pid = estado.eu(E)
    for n, letra in pares:
        q = abertas[n]; x = q.get('ensina'); como = dict(a='servico', b='prazo', c='metade').get(letra)
        if not isinstance(x, dict) or x['com'] not in E['gente'] or letra is None: continue
        if como: out.append(combina(E, pid, x['f'], x['com'], como, dia=x['dia']))
        r = next(r for r in reversed(E['turno']['respondidas']) if r.get('n') == n); r['opcao'] += ' (feito: combinado)' if como else ' (feito: nada fica combinado)'
    return out


def _como(c): return {'graca': 'sem cobrar', 'servico': 'em serviço, sem prata', 'metade': 'pela metade da prata', 'prazo': f"sem cobrar, do Dia {c['dia']} em diante"}[c['como']]


def combina(E, pid, f, mestre, como, dia=None, porque=''):
    """põe o combinado do ensino na ficha (a letra da pergunta, ou o Mestre)"""
    p, o = E['gente'][pid], E['gente'][mestre]; reg = dict(com=mestre, como=como, dia=dia or E['relogio']['dia'] + (N['prazo'] if como == 'prazo' else 0))
    estado.aplica(E, 'fala', [_poe(p, pid, f, reg)], onde=estado.onde(E, pid), quem=[pid, mestre], texto=f"{o['nome']} combina ensinar {_nf(f)} a {p['nome']} ({_como(reg)})" + (f': {porque}' if porque else ''))
    return f"Combinado: {o['nome']} ensina {_nf(f)} a {p['nome']} {_como(reg)} (`magia_mundo.py estudar {f} com={mestre}`)."


# ---------- a MESA ----------
def a_voce(E, pid, k):
    """(magia_mundo.mesa) o que esta pessoa ensina a ELE por menos do que cobra dos outros: ' · a você, ...' ou ''"""
    p, q = E['gente'][pid], E['gente'][k]; sabe = p.get('feiticos') or []; L = [f"{_nf(f)} {_como(c)}" for f, c in _m(p, 'ensina').items() if combinado(p, k, f) and f not in sabe and f in (q.get('feiticos') or [])]
    if criou(E, pid, k):
        c = (p.get('marca') or {}).get('licao_casa'); pode = [f for f in q.get('feiticos') or [] if f not in sabe and T.FEITICOS[f]['grau'] in (1, 2, 3, 4) and T.FEITICOS[f]['de'] in ('todas', p.get('tradicao') or 'arcano')]
        m = (p.get('maestria') or {}).get(p.get('tradicao') or 'arcano', 0) if isinstance(p.get('maestria'), dict) else 0; ja = lambda f: TM.MAO[T.FEITICOS[f]['grau']] <= max(m, 2)      # (o exemplo: o de grau mais alto que a mão dele já lança direito; à escolha continua sendo qualquer um)
        if c is None and pode: L.insert(0, f"o primeiro feitiço sem cobrar, à sua escolha (`magia_mundo.py estudar {max(pode, key=lambda f: (ja(f), T.FEITICOS[f]['grau'] * (1 if ja(f) else -1)))} com={k}`)")
        elif c in pode and not combinado(p, k, c): L.insert(0, f"{_nf(c)} sem cobrar")
    return f" · A VOCÊ, {'; '.join(L)}" if L else ''


def voce(E, pid, x):
    """(magia_mundo.voce) a linha da magia no "Você". Quem segue tradição: a de sempre (`x`, a do magia_mundo.diz). Quem não segue: a Mana que todo mundo tem, o que sabe, e quem ensina aqui o
    arcano, que é a tradição em que se entra só estudando"""
    import magia_mundo as MM
    p = E['gente'][pid]; s = x.split(': ', 1)[1] if x else f'Mana {MM.diz_mana(p)}'
    if p.get('tradicao'): return [f'Magia: {s}'] if x else []
    aqui = []
    for k, q in E['gente'].items():
        if k == pid or not isinstance(q, dict) or q.get('estado') != 'vivo' or q.get('lugar') != p.get('lugar') or estado.fora(E, k): continue
        L = sorted((f for f in q.get('feiticos') or [] if 1 <= T.FEITICOS[f]['grau'] <= 4 and T.FEITICOS[f]['de'] in ('arcano', 'todas') and f not in (p.get('feiticos') or [])), key=lambda f: (T.FEITICOS[f]['de'] == 'todas', T.FEITICOS[f]['grau']))
        if L: aqui.append((conta(E, pid, k, L[0])['prata'], -len(L), k, L))
    fe = '' if estado.fora(E, pid) or E['lugares'][p['lugar']].get('santuario') is None else ' A fé se abre pelo voto, no santuário daqui (`magia_mundo.py voto` diz os três).'      # (o jogador de magia) o criado no santuário só lia quem ensina o arcano
    if not aqui or estado.fora(E, pid): return [f'Magia: {s} · sem tradição' + ('' if estado.fora(E, pid) else ' (aqui ninguém ensina o arcano)' + ('.' + fe if fe else ''))]
    aqui.sort(); n = N['mesa']; um = lambda pr, k, L: f"{E['gente'][k]['nome']} ({', '.join(_nf(f) for f in L[:n['quantos']])}{f' e mais {len(L) - n['quantos']}' if len(L) > n['quantos'] else ''}; {f'{pr} de prata o bloco' if pr else 'a você, sem cobrar'})"
    return [f"Magia: {s} · sem tradição. Ensinam aqui: {' · '.join(um(pr, k, L) for pr, _, k, L in aqui[:n['quem']])}{f' · e mais {len(aqui) - n['quem']}' if len(aqui) > n['quem'] else ''} (`magia_mundo.py estudar {aqui[0][3][0]} com={aqui[0][2]}`). "
            'A primeira lição do arcano escolhe a tradição, uma só na vida.' + fe]


if __name__ == '__main__':
    a = sys.argv[1:]; op = dict(x.split('=', 1) for x in a if '=' in x); pos = [x for x in a if '=' not in x]
    if pos[:1] != ['combina'] or not op.get('com'): print(__doc__); sys.exit()
    E = estado.carrega(); pid = estado.eu(E); pos = T.feitico_dito(pos, 1)
    if op['com'] not in E['gente']: sys.exit(f'não há a pessoa "{op["com"]}"')
    x = _acha(E, pid, op['com'], pos[1] if len(pos) > 1 else '')
    if x[0] != 'feitico' or len(pos) < 3 or pos[2] not in ('graca', 'servico', 'metade', 'prazo'): sys.exit('diga o feitiço, com quem e como: `python3 ensino.py combina seta com=tomasia graca|servico|metade|prazo`')
    out = combina(E, pid, x[1], op['com'], pos[2], porque=' '.join(pos[3:])); estado.grava(E); print(out)
