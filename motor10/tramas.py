#!/usr/bin/env python3
"""tramas.py — MOTOR 10, A ETAPA DA VARIEDADE, ÁREA 15: TRAMAS (o módulo principal). As missões com motivo, o pedido de confiança que não se repete, e a porta das outras duas partes:
  quedas.py  o cativeiro, a cela, a dívida, a sequela, a oficina perdida, o degredo.        casos.py  os mistérios, a marca, quem paga.
Este módulo os importa (se existem), repassa a eles a virada, a mesa e os comandos, e devolve o que é deles por `tramas.NOME` (prende, atras, marca_vista...). Sem o marco, nada fala e nada muda.

Uso (o jogador):
  python3 tramas.py ver [MID]              as missões com escolha em aberto, ou uma: o que já se sabe e os fins, com o preço de cada um
  python3 tramas.py pergunta MID           pergunta a quem pediu por que pede (uma vez, sem gastar bloco). `pergunta MID cara [conta]`: pergunta na cara, quando há duas leituras
  python3 tramas.py rua MID                1 bloco ouvindo o que a rua sabe de quem pediu
  python3 tramas.py clausula MID K         antes de tomar, uma por missão: vivo | abrir | parar | dizer | testemunha
  python3 tramas.py passo MID LETRA        responde à complicação da missão (ou da cena); com `conta`, só mostra a chance do pedido. `passo PESSOA a`: conta que quebrou o que prometeu
  python3 missoes.py fim MID LETRA         fecha a missão pelo fim escolhido (`missoes.py entrega MID` é o fim a)
Do Mestre (SÓ O MESTRE lê a saída):
  python3 tramas.py mestre [MID]           a verdade das missões perto dele, e as contas que vêm. `mestre cena K`: abre uma das quatro cenas; `mestre favor PESSOA`: ela põe em papel um favor, com motivo certo

O QUE AS OUTRAS ÁREAS CHAMAM: quem(m) quem pede · trama(E, reg) · favor(E, PID, paga) uma missão com motivo certo · cena(E, K, ...) uma das quatro cenas · conta_ef(E, k, dias, chance, ...) uma conta a pagar ·
  agenda(E, tipo) o que o arquivo do Mestre marcou para uma data · mod('quedas'|'casos')"""
if __name__ == '__main__':                                  # a linha de comando corre no módulo importado: assim os pontos se penduram uma vez só
    import signal, sys, importlib; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    importlib.import_module('tramas').main(sys.argv[1:]); sys.exit(0)
import importlib, math, re, sys
import tabelas_tramas as T
import tabelas_mundo as M
import estado
import caderno
import ganchos as G

if 'caso' not in dict(caderno.CAPITULOS): caderno.CAPITULOS.append(('caso', 'OS CASOS'))


# ---------- o miúdo ----------
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def _hoje(E): return E['relogio']['dia']
def _eu(E): k = estado.eu(E); return k if k and _vivo(E, k) else None
def _p(E, k): return (E['gente'].get(k) if isinstance(k, str) else None) or {}
def _vivo(E, k): return _p(E, k).get('estado') == 'vivo'
def _nome(E, k, falta='um viajante'): return _p(E, k).get('nome') or (E['lugares'].get(k) or {}).get('nome') or falta
def _poe(chave, v): return ['mundo', 'oculto', chave, 'poe', v]
def _mis(mid, campo, v): return ['mundo', 'missoes', mid, campo, 'poe', v]
def _todas(E): return (E.get('mundo') or {}).get('missoes') or {}
def _sm(): return getattr(__import__('tabelas_segredo'), 'TRAMAS', None) or {}
def _nao(t): sys.exit(t + ' Nada mudou.')
def _tx(t): import tabelas_bichos as TB; return TB.contrai(t)
def _mai(t): return t[:1].upper() + t[1:]
def _lembra(E, q, pid, t, v): import gente; return gente.lembra(E, q, pid, t, v) if v and q in E['gente'] else []
def _bolsa(E, q): import missoes; return missoes._bolsa(E, q)
def _do_bolso(E, q, n): return ['pessoa', q, 'moedas', 'soma', -n] if q in E['gente'] else ['estoque', q, 'prata', 'soma', -n]
def _lugar(E, pid):
    """o lugar de povo onde a coisa se passa (de quem está no mato ou na estrada, o de onde saiu)"""
    import noticias
    return noticias.origem(E, estado.onde(E, pid)) or _p(E, pid)['lugar']
def _prata_de(E, lid, n): return max(0, min(int(n), int((E['lugares'][lid].get('estoque') or {}).get('prata', 0))))
def _ap(E, ef, texto, tipo='missao', onde=None, quem=()):
    if ef: estado.aplica(E, tipo, ef, onde=onde, quem=[q for q in quem if q in E['gente'] and _vivo(E, q)], texto=texto)
def _ap_s(E, ef, texto): _ap(E, ef, '(segredo do Mestre) ' + texto, tipo='mestre')


_FALTAM = set()
def mod(nome):
    """quedas ou casos, se já existe; senão None"""
    if nome in _FALTAM: return None
    if nome in sys.modules: return sys.modules[nome]
    try: return importlib.import_module(nome)
    except ModuleNotFoundError as e:
        if e.name not in (nome, 'tabelas_' + nome): raise
        _FALTAM.add(nome); return None
def _deles(f, *a):
    """o que as outras duas partes respondem a esta função, na ordem delas"""
    for n in ('quedas', 'casos'):
        g = getattr(mod(n), f, None)
        if g: yield g(*a)
def __getattr__(nome):
    if nome.startswith('__'): raise AttributeError(nome)
    for n in ('quedas', 'casos'):
        if n in sys.modules and hasattr(sys.modules[n], nome): return getattr(sys.modules[n], nome)
    raise AttributeError(f"module 'tramas' has no attribute '{nome}'")


# ---------- quem é quem numa missão ----------
def quem(m): return m.get('com') or m['de']                 # quem pede: no que se leva, `de` é quem recebe e paga, e a história é de quem confiou a coisa
def _tipo(m): return 'leva' if m.get('leva') else 'colhe' if m['tipo'] == 'entrega' else m['tipo']
def _alma(E, k): import alma; return alma.de(E, k) if k in E['gente'] else {}
def _crianca(E, k): import alma; return alma.crianca(_p(E, k))


def _la(E, m):
    """o lugar de que a missão trata: o mato, a masmorra, a toca, o lugar da frente, a porta de quem recebe"""
    import missoes
    if m.get('leva'): return _p(E, m['de']).get('lugar')
    if m['tipo'] == 'escolta': return m.get('alvo')
    if (tc := missoes.toca(E, m)): return tc[1]
    if m.get('ermo') in E['lugares']: return m['ermo']
    if m.get('alvo') in E['lugares']: return m['alvo']
    f = ((E['mundo'].get('frentes') or {}).get(m.get('frente')) or {}); return f['ermo'] if f.get('ermo') in E['lugares'] else f['onde'] if f.get('onde') in E['lugares'] else m['onde']


def _dono_da_frente(E, m): d = ((E['mundo'].get('frentes') or {}).get(m.get('frente')) or {}).get('dono'); return d if _vivo(E, d) else None


def _vizinhos_de(E, q, mal=False):
    """gente do mesmo lugar: com laço, ou de mal com ela. Nunca criança, nem o personagem"""
    import gente, alma
    p = _p(E, q); lac = p.get('lacos') or {}; L = [k for k, x in sorted(E['gente'].items()) if isinstance(x, dict) and k != q and x.get('estado') == 'vivo' and x.get('lugar') == p.get('lugar') and not x.get('jogador') and x.get('papel') and not alma.crianca(x)]
    if not mal: return [k for k in L if k in lac]
    return [k for k in L if gente.opiniao(E, k, q)[0] < 0] or [k for k in L if alma.choque(E, k, q)]      # a mágoa que já existe; senão, quem quer o contrário do que ela quer


def _serve(reg, k):
    """a coisa do papel combina com o motivo? (`serve` da tabela: quem prometeu prata não manda um pote de mel; de aranha não se come a carne)"""
    if reg.get('troca') and k in T.SO_PRATA: return False
    L = (T.MOTIVOS[k].get('serve') or {}).get(_tipo(reg)); return L is None or str(reg.get('alvo')).split(':')[0] in L


def _rastro(E, reg):
    """o alvo deixa rastro e sangue? A caça, sempre; no `matar`, só bicho ou gente (nunca uma casa, um lugar ou um ajuntamento)"""
    d = ((E['mundo'].get('frentes') or {}).get(reg.get('frente')) or {}).get('dono'); return reg.get('tipo') != 'matar' or d in E['gente'] or str(d).startswith('chefe:') or bool(estado.especie(reg.get('alvo')))


def _raro(reg, k):
    """o motivo que só cabe em papel com pessoa no alvo ou a levar, ou numa coisa só: entra na escolha mesmo sem a alma o chamar"""
    return T.MOTIVOS[k]['q'] in T.RAROS or len((T.MOTIVOS[k].get('serve') or {}).get(_tipo(reg)) or '12') == 1


def _do_meio(E, reg, k):
    """(serve?, a pessoa do meio): None é um viajante sem ficha, ou a rua"""
    m = T.MOTIVOS[k]; q = quem(reg); rs = estado.sorte_fixa(E, f"tramas|meio|{reg['onde']}|{q}|{k}|{reg['desde']}"); w = m['q']
    if w == 'recebe' and reg.get('leva'): return (reg['de'] != q and not _crianca(E, reg['de'])), reg['de']
    if w == 'vai' and reg.get('quem_vai') == q: L = [x for x in _vizinhos_de(E, q) if _p(E, x).get('papel') not in T.SENHORES and not estado.fora(E, x)]; return bool(L), rs.choice(L) if L else None      # quem pede ia ele mesmo; no papel com história, manda alguém da casa
    if w == 'vai': v = reg.get('quem_vai'); return bool(v and v != q and _vivo(E, v) and not _p(E, v).get('jogador') and not _crianca(E, v)), v
    if w == 'alvo': v = _dono_da_frente(E, reg); return bool(v and v != q and not _p(E, v).get('bicho')), v      # o alvo é gente: bicho não é filho de ninguém
    if w in ('rua', 'antes'): return True, None
    if w == 'de': return True, q
    L = _vizinhos_de(E, q, mal=w == 'magoa'); return bool(L), rs.choice(L) if L else None


def _do_reino(E, q):
    """os motivos que a mesa dos reinos dá a quem manda num lugar"""
    if _p(E, q).get('papel') not in T.SENHORES: return set()
    import reinos
    x = reinos.parte('mesa')
    if not x: return set()
    r = reinos.reino_de(E, _p(E, q)['lugar']); return {T.DO_REINO[k] for o in reinos.TODOS if o != r for k in x.motivos(E, r, o) if k in T.DO_REINO}


def _batem(E, q, k):
    """quantas chaves da alma de q chamam este motivo"""
    d = _alma(E, q)
    if not d: return 0
    tem = {d.get('quer'), d.get('teme'), d.get('nunca'), (d.get('segredo') or {}).get('k'), (d.get('deve') or {}).get('k')} - {None}; return len(tem & set(T.MOTIVOS[k]['a']))


def _perto_dele(E, lid):
    import regiao
    eu = _eu(E); return bool(eu) and regiao.saltos(E, _lugar(E, eu), so_abertas=False).get(lid, 99) <= T.PERTO


def _nascidas(E):
    """[(nº da missão, dia, motivo ou None, perto dele)] em ordem: as de gente que o quadro ainda tem e a virada não anotou"""
    a = (_oc(E).get('tramas/ult') or {}).get('n', -1); viu = {}; L = []
    for mid, m in _todas(E).items():
        k = (m.get('trama') or {}).get('m'); n = int(''.join(c for c in mid if c.isdigit()) or 0)
        if n > a and quem(m) in E['gente']: viu.setdefault(m['onde'], None); L.append((n, m['desde'], k, m['onde']))
    for o in viu: viu[o] = _perto_dele(E, o)
    return [(n, d, k, viu[o]) for n, d, k, o in sorted(L)]


def _ult(E):
    """a conta do descanso com o que nasceu hoje: `ate` {motivo: até que dia descansa, visto por ele}, `fila` os últimos motivos, `com` 0 ou 1 por missão das últimas, `n` a última missão contada"""
    u = _oc(E).get('tramas/ult') or {}; ate = {k: d for k, d in (u.get('ate') or {}).items() if d > _hoje(E)}; fila = list(u.get('fila') or []); com = list(u.get('com') or []); n = u.get('n', -1)
    for n, d, k, perto in _nascidas(E):
        com.append(int(bool(k)))
        if not k: continue
        fila.append(k)
        if perto and d + T.DESCANSA > _hoje(E): ate[k] = max(ate.get(k, -999), d + T.DESCANSA)
    return dict(ate=ate, fila=fila[-T.ULTIMOS:], com=com[-T.JANELA:], n=n)


def _cabe_mais(E): return sum(_ult(E)['com']) < T.COM


def _usados(E):
    """os motivos que descansam hoje"""
    u = _ult(E); return set(u['ate']) | set(u['fila'])


@G.em('missao.trama', ordem=60)
def trama(E, reg, certo=False):
    """os pares (chave, valor) do registro da missão que nasce: o motivo, a complicação, a pessoa do meio, a leitura. Só devolve; quem grava é a missão. `certo`: sem chance nem freio (o favor)"""
    q = quem(reg)
    if not G.vale(E) or not _vivo(E, q) or _p(E, q).get('jogador') or not _alma(E, q): return []
    rs = estado.sorte(E, f"tramas|{reg['onde']}|{reg['tipo']}|{reg['alvo']}|{reg['desde']}"); t = _tipo(reg); hoje = _hoje(E); eu = _eu(E); b, c = rs.random(), rs.random(); perto = _perto_dele(E, reg['onde']); k = None
    if certo or _cabe_mais(E):
        import regiao
        if perto and not certo:
            s = regiao.saltos(E, _lugar(E, eu), so_abertas=False); ali = [m for m in _todas(E).values() if (m.get('trama') or {}).get('m') and s.get(m['onde'], 99) <= T.PERTO]
            if sum(m['estado'] in ('aberta', 'tomada') for m in ali) >= T.ABERTAS or any(hoje - m['desde'] < T.CADA for m in ali): return _so(E, reg, t, b, rs)
        u = _usados(E); rei = _do_reino(E, q); L = []; solto = []; import diretor
        for x, r in T.MOTIVOS.items():
            if t not in r['t'] or (r.get('frente') and not reg.get('frente')) or (x in u and not certo) or (perto and diretor.caiu(E, eu) and not r.get('alivio')): continue
            if _serve(reg, x) and (x not in T.TEM_RASTRO or _rastro(E, reg)) and _do_meio(E, reg, x)[0]: n = _batem(E, q, x) + (x in rei); (L if n or _raro(reg, x) else solto).append((x, 1 + T.PESO * n))
        if not certo: L = L or solto      # nenhum dos motivos da alma dela cabe hoje: a história é da casa, ou do lugar
        if L: k = rs.choices([x for x, _ in L], [w for _, w in L])[0]
    if not k: return _so(E, reg, t, b, rs)
    r = T.MOTIVOS[k]; comp = [x for x, y in T.COMPLICA.items() if t in y['t'] and _cabe(E, reg, x, k)] if b < T.COMPLICA_COM else []
    meio = _do_meio(E, reg, k)[1]
    return [('trama', dict(m=k, c=rs.choice(comp) if comp else None, q=meio, v=int(bool(r.get('ou')) and c < .5)))] + ([('quem_vai', meio)] if r['q'] == 'vai' and meio != reg.get('quem_vai') else [])


def _so(E, reg, t, b, rs):
    """a missão que é o que diz ser: uma em oito traz uma complicação"""
    L = [x for x, y in T.COMPLICA.items() if y.get('so') and t in y['t'] and _cabe(E, reg, x, None)] if b < T.COMPLICA_SEM else []
    return [('trama', dict(m=None, c=rs.choice(L), q=None, v=0))] if L else []


def _cabe(E, reg, c, k):
    if c == 'porta_de_luto': return k == 'ultimo_gosto'
    if c == 'embrulho_mexe': return reg.get('alvo') not in T.INTEIRO
    if c == 'o_alvo_fala': return bool(_dono_da_frente(E, reg))
    if c == 'hora_marcada': return reg['prazo'] - reg['desde'] >= 6
    if c == 'ja_ferido': return _rastro(E, reg)
    if reg.get('troca') and c in ('bolsa_vazia', 'outro_pedido', 'dobro_na_estrada'): return False      # quem paga em cama ou em ensino não tem prata para faltar, igualar nem dobrar
    return True


# ---------- o texto de um motivo ----------
def _mo(mid, m):
    """a linha do motivo, com as frases do tipo deste papel, e o que o arquivo do Mestre troca nas missões que já estavam abertas"""
    x = m.get('trama') or {}; r = T.MOTIVOS.get(x.get('m'))
    if not r: return None
    if (y := (r.get('fala') or {}).get(_tipo(m))): r = {**r, **y}
    pr = (_sm().get('TEXTO_PROPRIO') or {}).get(mid) if x.get('p') else None
    if not pr: return r
    return {**r, **{k: v for k, v in pr.items() if k != 'x'}, 'x': {**r['x'], **{f: {**(r['x'].get(f) or {}), **y} for f, y in (pr.get('x') or {}).items()}}}


def _of(E, m, c, s):
    """a prata que a complicação põe na mesa, contada na bolsa de quem a dá: de outro_pedido, a paga do papel, até metade da bolsa do segundo; na estrada, o dobro, se o lugar o tem; na aposta, 10, ou o que o rival tem. Depois de dita, vale a que se disse"""
    eu = _eu(E); x = {'outro_pedido': (m['paga'], _p(E, s).get('moedas', 0) // 2), 'dobro_na_estrada': (2 * m['paga'], _prata_de(E, _lugar(E, eu), 10 ** 6) if eu else 0), 'saiu_na_frente': (10, _p(E, s).get('moedas', 0))}.get(c)
    return max(0, min(*x, (m.get('cp') or {}).get('n', 10 ** 6))) if x else None


def _pratas(E, m, t):
    """os números de prata de uma frase da complicação: os mesmos que entram na bolsa"""
    if '{of}' in t or '{meia' in t: n = _of(E, m, (m.get('trama') or {}).get('c'), m.get('seg')) or 0; t = t.replace('{of}', str(n)).replace('{meia_seg}', str(int(n * .5))).replace('{meia}', str(_paga(E, m, .5)[0]))
    return t.replace('{toda}', str(_paga(E, m, 1)[0])) if '{toda}' in t else t


def _fmt(E, m, t):
    t = _pratas(E, m, t); q = (m.get('trama') or {}).get('q'); s = m.get('seg'); return _tx(t.replace('{de}', _nome(E, quem(m))).replace('{suj}', _nome(E, q)).replace('{seg}', _nome(E, s, 'alguém')))


def _verdade(E, mid, m, certa=False):
    """o que o personagem lê quando junta duas pistas: a verdade, ou as duas leituras"""
    r = _mo(mid, m); v = r['ou'] if m['trama'].get('v') and r.get('ou') else r['v']
    if m['trama'].get('m') == 'noiva_que_foge' and (_p(E, m['trama'].get('q')).get('idade') or 0) < T.ADULTO: v = '{suj} vai servir em casa alheia por acordo dos outros, e nunca disse sim'
    if r.get('ou') and not certa: a, b = sorted((r['v'], r['ou'])); return _fmt(E, m, f'ou {a}; ou {b}')
    return _fmt(E, m, v)


def sei(m): return list(m.get('sei') or [])
def sabe(m): return len(sei(m)) >= 2


def _pista_ef(E, pid, mid, qual, m=None):
    """(os efeitos, as linhas) de uma pista: a segunda escreve a verdade no caderno; a terceira escolhe entre as duas leituras"""
    m = m or _todas(E)[mid]; r = _mo(mid, m); L = sei(m)
    if not r or qual in L: return [], []
    ef = [_mis(mid, 'sei', L + [qual])]; t = {'voz': _nome(E, quem(m)) + ' diz: ' + _fmt(E, m, r['diz']) + ' E não é o que os olhos dizem', 'rua': 'a rua conta: ' + _fmt(E, m, r['rua']), 'mao': 'você repara: ' + _fmt(E, m, r['mao'])}[qual]; out = [_mai(t) + '.']
    if len(L) == 1: v = _verdade(E, mid, m); ef += caderno.aprende(E, pid, 'seg/' + mid, v); out.append(f"**Agora faz sentido:** {v}. `tramas.py ver {mid}` mostra o que se pode fazer.")
    if len(L) == 2 and r.get('ou'): v = _verdade(E, mid, m, True); ef += caderno.aprende(E, pid, f'seg/{mid}@certo', v); out.append(f'**Das duas, uma:** {v}.')
    return ef, out


def _da_pista(E, pid, mid, qual, texto='uma pista'):
    ef, L = _pista_ef(E, pid, mid, qual); _ap(E, ef, f"{_nome(E, pid)}: {texto} da missão {mid}", quem=(pid,), onde=_todas(E)[mid]['onde']); return L


def _falta_pista(m): return next((x for x in ('mao', 'rua', 'voz') if x not in sei(m)), None)


# ---------- as contas (o que volta) ----------
def _contas(E): return {k: x for k, x in _oc(E).items() if k.startswith('tramas/conta/') and isinstance(x, dict)}


def conta_ef(E, k, dias, ch, mid=None, de=None, q=None, ja=(), **mais):
    """uma conta que pode voltar: o dado é o de agora, e só fica escrita a que vem. Até seis esperando"""
    n = (_oc(E).get('tramas/n') or 0) + 1 + sum(1 for f in ja if list(f[:3]) == ['mundo', 'oculto', 'tramas/n']); novas = sum(1 for f in ja if str(f[2] if len(f) > 2 else '').startswith('tramas/conta/'))
    if not G.vale(E) or not _eu(E) or len(_contas(E)) + novas >= T.CONTAS_MAX or estado.sorte(E, f'tramas|conta|{mid}|{k}|{n}').random() >= ch: return []
    return [_poe('tramas/n', n), _poe(f'tramas/conta/{n}', dict(k=k, dia=_hoje(E) + int(dias), mid=mid, de=de, q=q, ch=round(ch, 2), onde=_lugar(E, _eu(E)), **mais))]


def chance_falso(p): b, x, piso = T.FALSO; return max(piso, b - x * ((p.get('maestria') or {}).get('forja') or 0))


# ---------- os efeitos de um fim ----------
SEM_CASTIGO = lambda m, f: m.get('cl') in T.CLAUSULAS and f in T.CLAUSULAS[m['cl']][1]
MEM = dict(de=('fez pelo meu papel mais do que estava escrito', 'não fez o que eu pus no papel'), suj=('pensou em mim quando ninguém pensava', 'levou até o fim uma coisa contra mim'), seg=('esteve do meu lado', 'passou por cima do que eu pedi'),
           rua=('fez o que era certo com a gente daqui', 'mexeu com a gente daqui'), recebe=('cuidou do que me trazia', 'abriu o que era para mim'))


def fins_de(mid, m):
    """[(letra, fim, efeitos)]: os fins desta missão, o do papel primeiro"""
    r = _mo(mid, m)
    if not r: return [('a', 'feito', dict(T.FINS['feito']['ef'], pede={}))]
    out = [('a', 'feito', {**T.FINS['feito']['ef'], **r['feito'], 'pede': {}})]
    for i, (f, x) in enumerate(r['x'].items()): B = T.FINS[f]; out.append(('bcdefgh'[i], f, {**B['ef'], 'pede': B['pede'], **(x or {})}))
    return out


def _metal(d): return d['metal'] if 'metal' in d else (d.get('pede') or {}).get('metal', 0)
def _forja(f, d): return f in ('falso', 'oficio') and _metal(d) > 0
def _nome_fim(f, d): return d.get('n') or T.FINS[f]['nome']


def _rua(E, lid, menos, rs): import alma; L = [k for k in alma.gente_viva(E, lid) if k not in menos and not _crianca(E, k) and not _p(E, k).get('rival')]; return rs.sample(L, min(3, len(L)))


def efeitos(E, mid, pid, d, m=None, ja=(), f=None):
    """os efeitos da língua (o topo da tabela) que não são o estado nem a paga: a memória, a farpa, o bolso, a matéria, quem fica sabendo, a conta. A farpa já leva a memória: não se soma outra"""
    import alma
    m = m or _todas(E)[mid]; q = quem(m); suj = (m.get('trama') or {}).get('q'); ja = list(ja); ef = []; eu = pid == _eu(E); rs = estado.sorte(E, f'tramas|rua|{mid}'); peso = {k: d.get(k) or 0 for k in ('de', 'suj', 'seg', 'rua', 'recebe')}; alvo = dict(de=q, suj=suj, seg=m.get('seg'), recebe=m['de'])
    leve = f and SEM_CASTIGO(m, f); fp = d.get('farpa')
    if leve: peso['de'] = max(0, peso['de']); fp = None if fp and fp[1] == 'de' else fp
    if fp:
        w = alvo.get(fp[1]); p = max(3, -peso[fp[1]]); x = alma.farpa_ef(E, w, fp[0], p, quem=suj if fp[0] == 'sangue' and suj != w else None, ja=ja + ef) if eu else []
        ef += x or _lembra(E, w, pid, MEM[fp[1]][1], -p); peso[fp[1]] = 0
    for k in ('de', 'suj', 'seg', 'recebe'):
        if peso[k] and _vivo(E, alvo[k]) and alvo[k] != pid: ef += _lembra(E, alvo[k], pid, MEM[k][peso[k] < 0], peso[k])
    if peso['rua']:
        for k in _rua(E, m['onde'] if m['onde'] in E['lugares'] else _lugar(E, pid), (q, suj, pid), rs): ef += _lembra(E, k, pid, MEM['rua'][peso['rua'] < 0], peso['rua'])
    n = int(d.get('bolso') or 0) + int(d.get('prata') or 0)
    if n: ef += [['pessoa', pid, 'moedas', 'soma', -n], ['pessoa', suj, 'moedas', 'soma', n] if f != 'falso' and _vivo(E, suj) and not d.get('prata') else ['estoque', _lugar(E, pid), 'prata', 'soma', n]]
    if d.get('mat') and eu: ef.append(['pessoa', pid, 'carga.' + d['mat'][0], 'soma', -d['mat'][1]]) if d['mat'][1] else None
    if d.get('rende') and eu: ef.append(['pessoa', pid, 'carga.' + d['rende'][0], 'soma', d['rende'][1]])      # a coisa desfeita na bigorna: a matéria que havia nela
    if d.get('comida') and eu: ef.append(['pessoa', pid, 'carga.comida', 'soma', -d['comida']])
    if d.get('ganha'):
        x = _ganho(E, q, d, sum(f[-1] for f in ja if list(f[:4]) in (['pessoa', q, 'moedas', 'soma'], ['estoque', q, 'prata', 'soma'])))      # sobre o que sobra na bolsa depois do que o mesmo evento já tirou dela
        if x > 0: ef += [_do_bolso(E, q, x), ['pessoa', suj if f == 'dono' and _vivo(E, suj) else pid, 'moedas', 'soma', x]]
    if d.get('favor') and eu: ef += alma.paga_ef(E, q, ja + ef)
    if d.get('sabe'):
        w = suj if d['sabe'] == 'suj' else next((k for x in T.SENHORES for k in sorted(alma.gente_viva(E, m['onde'])) if _p(E, k).get('papel') == x), None)
        if _vivo(E, w) and w != q: ef += alma.sabe_ef(E, q, w, ja + ef)
    if d.get('coisa'): ef.append(_mis(mid, 'coisa', dict(pid=pid, suj=suj, de=q).get(d['coisa'])))
    if d.get('conta') and eu:
        k, dias, ch = d['conta']; bom = k == 'volta' and (m.get('cl') == 'vivo' or (f == 'oficio')); ef += conta_ef(E, k, dias, chance_falso(_p(E, pid)) if ch == 'forja' else ch, mid, q, suj, ja + ef, **({'bom': 1} if bom else {}), **({'bicho': m['alvo']} if m['tipo'] == 'caça' and k == 'volta' else {}))
    if d.get('cansaco') and eu: ef += _cansa(E, pid, d['cansaco'])
    if d.get('ferida') and eu and estado.sorte(E, f'tramas|ferida|{mid}').random() < d['ferida']: ef.append(['ferida', pid, 'abre', 'pernas', False])
    if d.get('devolve'): i = _coisa_dele(E, pid, 'osso-de-alba'); ef += [i] if i else []
    return ef


def _ganho(E, q, d, saiu=0):
    """o que se ganha da bolsa de quem pediu (`ganha`): a parte do que sobra nela (`saiu` é o que já saiu, negativo)"""
    return int(max(0, _bolsa(E, q) + saiu) * d['ganha'])


def _cansa(E, pid, n): c = _p(E, pid)['corpo']['cansaco']; x = max(0, min(10, c + n)) - c; return [['pessoa', pid, 'cansaco', 'soma', x]] if x else []
def _coisa_dele(E, pid, nome): L = [b for b in (_p(E, pid).get('carga') or {}) if b.partition(':')[0] == nome]; return ['pessoa', pid, 'carga.' + L[0], 'soma', -1] if L else None


def _passa(E, pid, n, texto):
    """os blocos que uma escolha custa: ou passam todos, ou a escolha não se faz"""
    if n <= 0: return
    import ato
    feito, pq = ato.passa(E, pid, int(n), 'esperar', esforco='leve', texto=texto, para=False)
    if feito < n: sys.exit(f'não deu tempo: {pq}')


def _teste(E, eu, ouvinte, grau, o_que, como, so=False, jeito='firme'):
    """o pedido na fala, em dois passos quando há com quem falar; senão, o dado da Empatia ou da Vontade. (passou ou None se só mostrou, o texto)"""
    import fala, teste
    if _vivo(E, ouvinte) and estado.onde(E, ouvinte) == estado.onde(E, eu):
        if so: return None, fala.conta_pedido(E, eu, ouvinte, grau, jeito) + f'\n  (rolar: `{como}`)'
        r, t = fala.pede(E, eu, ouvinte, grau, o_que, jeito, como=como + ' conta'); return bool(r['ganhou']), t
    at, cd, ch = _dado(E, eu, grau)
    if so: return None, f'O dado é o da {at}, contra {cd} ({ch} de passar): `{como}`.'
    r = teste.rola(E, o_que, at, cd, quem=eu); return r['passou'], teste.diz(E, r)


def _dado(E, eu, grau):
    """o pedido sem ninguém com ficha para o ouvir: (o atributo, o número, a chance em %)"""
    import tabelas, corpo, fala
    p = _p(E, eu); a = p['atributos']; at = max(('Vontade', 'Empatia'), key=lambda x: a.get(x, 0)); cd = {'pequeno': 22, 'medio': 26, 'grande': 32}[grau]
    return at, cd, fala._pct(tabelas.chance_teste(cd - tabelas.bonus(a[at]) - corpo.pena(p, estado.agora(E)), a[at]))


def _dado_diz(E, eu, ouvinte, grau):
    """o dado de uma letra, escrito nela: a quem se pede, de que tamanho, e a chance de passar"""
    import fala
    g = dict(pequeno='pequeno', medio='médio', grande='grande')[grau]
    if not _vivo(E, ouvinte) or estado.onde(E, ouvinte) != estado.onde(E, eu): at, cd, ch = _dado(E, eu, grau); return f'pede um dado: {at} contra {cd}, {ch} de passar'
    c = fala.conta(E, eu, ouvinte, grau); return f'é um pedido {g} a {_nome(E, ouvinte)}, que não ouve você' if c['surdo'] else f"é um pedido {g} a {_nome(E, ouvinte)}, {fala._pct(c['passa'])} de passar; antes de rolar, a conta: a letra com `conta`"


# ---------- pode? ----------
def _aqui(E, pid): return estado.onde(E, pid)
def _na_cena(E, pid, m): x = _la(E, m); o = _aqui(E, pid); return bool(m.get('la')) or o == x or (E['lugares'].get(o) or {}).get('masmorra') == x


def _porque_nao(E, pid, mid, m, f, d):
    """(o porquê de este fim não caber agora, ou None; é por falta de saber?)"""
    import missoes, oficio
    pd = d.get('pede') or {}; p = _p(E, pid); suj = m['trama'].get('q') if m.get('trama') else None
    if len(sei(m)) < pd.get('pistas', 0): return 'falta saber por quê', True
    if m['estado'] != 'tomada' or m.get('quem') != pid: return 'a missão não está na sua mão', False
    if (m.get('cp') or {}).get('l') == '?': return f'antes, a escolha que está na mesa: `tramas.py passo {mid} LETRA`', False
    if f == 'aperta': return ('já subiu uma vez', False) if m.get('ap') else (f'é com {_nome(E, quem(m))}, em pessoa', False) if estado.onde(E, quem(m)) != _aqui(E, pid) else (None, False)
    if _forja(f, d) and not m.get('obra'):
        if ((p.get('maestria') or {}).get('forja') or 0) < pd.get('forja', 0): return f"pede mão de forja {pd['forja']}", False
        if (p.get('carga') or {}).get('metal:0', 0) < _metal(d): return f"pede {_metal(d)} de metal", False
        if m.get('of') == f: return 'a peça já saiu errada uma vez', False
        if oficio.banca_dele(E, pid, _aqui(E, pid)) is None: return 'pede uma oficina: faça a peça antes de ir', False
        return None, False
    if d.get('mat') and (p.get('carga') or {}).get(d['mat'][0], 0) < d['mat'][1]: return f"pede {d['mat'][1]} de {estado.nome_bem(d['mat'][0])}", False
    if p.get('moedas', 0) < (d.get('bolso') or 0): return f"pede {d['bolso']} de prata", False
    if pd.get('cena') and not _na_cena(E, pid, m): return 'é lá que se decide', False
    if f == 'leva' and suj and (_p(E, suj).get('papel') in T.SENHORES or not _vivo(E, suj) or suj == quem(m)): return 'essa pessoa não vai com você', False
    if f == 'chama' and not any(_p(E, k).get('papel') in T.SENHORES + ('guarda',) for k in __import__('alma').gente_viva(E, _aqui(E, pid))): return 'aqui não há quem mande', False
    if d.get('est') == 'cumprida':
        if d.get('sem') or (m.get('fl') or {}).get('sem'):
            if not _na_cena(E, pid, m): return 'é lá que se decide', False
        else:
            ok, pq = missoes.confere(E, mid, pid)
            if not ok: return pq, False
        la = _la(E, m) if m.get('leva') else m['onde']
        if missoes.longe_da_paga(E, m, p) or (_aqui(E, pid) != la and d.get('sem')): return f"se entrega {estado.em(E, la)}", False
        if estado.fora(E, pid): return 'só de volta a um lugar de gente', False
    elif f in ('fica', 'dono') and not m.get('leva') and not _na_cena(E, pid, m): return 'é lá que se decide', False
    elif f == 'conta' and suj and estado.onde(E, suj) != _aqui(E, pid): return f'{_nome(E, suj)} não está aqui', False
    elif f == 'conta' and not suj and _aqui(E, pid) != m['onde']: return f"é {estado.em(E, m['onde'])} que isso se diz", False
    return None, False


def _paga(E, m, x):
    """a paga vezes x, como a bolsa aguenta: (o que sai de quem paga a missão, o que passa disso e sai de quem a pediu)"""
    de = m['de']; q = quem(m); n = int(m['paga'] * x)
    if x <= 1: return min(n, _bolsa(E, de)), 0
    if q == de: return min(n, max(min(m['paga'], _bolsa(E, de)), int(_bolsa(E, de) * T.BOLSA_TETO))), 0
    a = min(m['paga'], _bolsa(E, de)); return a, max(0, min(n - m['paga'], int(_bolsa(E, q) * T.BOLSA_TETO)))


def _adianta(E, m, x, a):
    """a paga dita diante de alguém: o que a bolsa já não tem, o lugar adianta"""
    v = int(m['paga'] * min(1, x)); return _prata_de(E, m['onde'], v - a) if m.get('cl') == 'testemunha' and x and a < v else 0


def _quem_fica(E, pid, m, f, d):
    """num fim sem paga, quem fica grato e quem guarda mágoa: é por isso que se escolhe"""
    alvo = dict(de=quem(m), suj=(m.get('trama') or {}).get('q'), seg=m.get('seg'), recebe=m['de']); peso = {k: d.get(k) or 0 for k in (*alvo, 'rua')}; fp = d.get('farpa')
    if SEM_CASTIGO(m, f): peso['de'] = max(0, peso['de']); fp = None if fp and fp[1] == 'de' else fp
    if fp: peso[fp[1]] = -max(3, -peso[fp[1]])
    if not any(peso.values()): return ''
    if not sabe(m): return 'quem fica grato: ?'
    S = {}
    for k, v in peso.items():
        w = 'a gente daqui' if k == 'rua' else alvo[k]
        if v and (k == 'rua' or _vivo(E, w) and w != pid): S[w] = S.get(w, 0) + v
    L = [(t, [_nome(E, w, w) for w, v in S.items() if v * s > 0]) for t, s in (('fica grato', 1), ('guarda mágoa', -1))]
    return '; '.join(f"{t}: {', '.join(n)}" for t, n in L if n)


def preco(E, pid, mid, m, f, d):
    """o preço de um fim, em palavras: a consequência longa, só o tamanho dela"""
    import porta
    L = []; x = d.get('paga', 0) if f != 'aperta' else 0; a, b = _paga(E, m, x); p = _p(E, pid)
    if m.get('troca') and x and f != 'aperta': L.append(porta.paga_diz(E, m))
    elif x != (T.FINS[f]['ef'].get('paga') or 0) and f not in ('feito', 'aperta') and not sabe(m): L.append('a paga: ?')      # o preço que contaria o segredo
    elif f == 'aperta' and _nova_paga(E, m, d) <= m['paga']: L.append('a paga não sobe: quem a paga não tem com que dar mais')
    elif f == 'aperta': L.append(f"a paga vai a {_nova_paga(E, m, d)} de prata, se {_nome(E, quem(m))} ceder a um pedido médio; não cedendo, a paga fica, e fica a mágoa")
    else:
        n = a + b + (_adianta(E, m, x, a) if d.get('est') == 'cumprida' else 0); L.append(f'{n} de prata' if n else 'sem paga')
        if not n and f != 'feito' and (t := _quem_fica(E, pid, m, f, d)): L.append(t)
    if d.get('ganha') and f != 'dono' and (sabe(m) or d.get('n')):      # o nome do fim já diz que há o que ganhar; sem ele, o valor contaria o segredo
        g = _ganho(E, quem(m), d, -(b + (a if m['de'] == quem(m) else 0)))
        if g: L.append(f'e mais {g} de prata da sobra' if d.get('n') else f'e mais {g} de prata')
    if _forja(f, d) and not m.get('obra'): L.append(f"{_metal(d)} de metal e {estado.tantos(d.get('blocos') or 1, 'bloco')}" + (f", {_acerta(E, pid):.0%} de sair" if f == 'oficio' else ''))
    elif d.get('blocos') and f != 'feito': L.append(estado.tantos(d['blocos'], 'bloco'))
    if d.get('bolso'): L.append(f"{d['bolso']} de prata seus")
    if d.get('mat'): L.append(f"{d['mat'][1]} de {estado.nome_bem(d['mat'][0])}")
    if d.get('rende'): L.append(f"ficam {d['rende'][1]} de {estado.nome_bem(d['rende'][0])}")
    if f == 'falso': L.append(f'{1 - chance_falso(p):.0%} de nunca olharem duas vezes')
    if f == 'leva': L.append(f'1 de comida por dia, por {T.LEVA_DIAS} dias')
    if d.get('est') == 'falhou': L.append('o papel não se cumpre')
    if d.get('conta') and sabe(m) and not T.CONTAS[d['conta'][0]].get('bom'): L.append('isso pode voltar')
    return ', '.join(L)


def _nova_paga(E, m, d):
    a, b = _paga(E, m, d.get('paga', 1.5)); return m['paga'] if m.get('troca') else max(m['paga'], min(a + b, _bolsa(E, m['de'])))      # só sobe o que o fim cobra, de quem ele cobra
def _acerta(E, pid): import oficio; return oficio.conta(E, pid, 0, 'forja', _aqui(E, pid) if _aqui(E, pid) in E['lugares'] and E['lugares'][_aqui(E, pid)].get('tipo') in M.POVOADOS else None)['acerta']


def fins(E, mid, pid):
    """as linhas dos fins de uma missão, com o preço; o que ainda não se sabe sai como `?`"""
    m = _todas(E)[mid]; out = []
    for l, f, d in fins_de(mid, m):
        pq, cego = _porque_nao(E, pid, mid, m, f, d)
        out.append(f'  {l}) ? (falta saber por quê)' if cego else f'  {l}) {_nome_fim(f, d)}: {preco(E, pid, mid, m, f, d)}' + (f' [{pq}]' if pq and m['estado'] == 'tomada' else ''))
    return out


# ---------- fechar uma missão ----------
_AGORA = {}          # {mid: (fim, efeitos)}: o fim que o `missoes.cumpre` está gravando agora (o ponto missao.fim o lê)


def _var(E, m, d, pid):
    """o que muda no registro para o `missoes.cumpre`: a paga, a troca, a frente. E a prata que vem de outro bolso"""
    x = d.get('paga', 1); a, b = _paga(E, m, x); v = dict(paga=a); ef = []
    if not x: v['troca'] = None
    if d.get('frente') == 0: v['frente'] = None
    if d.get('sem') or (m.get('fl') or {}).get('sem'): v['sem'] = True
    if b: ef += [_do_bolso(E, quem(m), b), ['pessoa', pid, 'moedas', 'soma', b]]
    if (c := _adianta(E, m, x, a)): ef += [['estoque', m['onde'], 'prata', 'soma', -c], ['pessoa', pid, 'moedas', 'soma', c]]
    return v, ef


@G.em('missao.fim', ordem=60)
def _no_fim(E, mid, pid, ja=()):
    """os efeitos do fim que cumpre a missão, no evento dela. Cumprida por outro caminho, vale o fim do papel"""
    m = _todas(E).get(mid) or {}
    if not m.get('trama'):      # sem história só há a paga e a cláusula `testemunha`: o adiantamento que o lugar prometeu entra aqui, se o fim (`fecha`) já não o traz
        if mid in _AGORA: return list(_AGORA[mid][2])
        if m.get('cl') != 'testemunha': return []
        c = _adianta(E, m, 1, int(min(m['paga'], _bolsa(E, m['de'])))); return [['estoque', m['onde'], 'prata', 'soma', -c], ['pessoa', pid, 'moedas', 'soma', c]] if c else []
    f, d, mais = _AGORA.get(mid) or ('feito', fins_de(mid, m)[0][2], [])
    return list(mais) + efeitos(E, mid, pid, d, m, list(ja or ()) + list(mais), f) + _aposta_ef(E, pid, m, mid)


def _aposta_ef(E, pid, m, mid):
    """a aposta se acerta uma vez: quem fechou até o dia do rival ganha; passado o dia (`_apostas`, na virada), perde"""
    a = m.get('aposta')
    if not a or pid != _eu(E): return []
    n = 0 if not _vivo(E, a['r']) else min(a['n'], _p(E, a['r'])['moedas']) if _hoje(E) <= a['dia'] else -min(a['n'], _p(E, pid)['moedas']); return [_mis(mid, 'aposta', None)] + ([['pessoa', a['r'], 'moedas', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]] if n else [])


def _apostas(E):
    """o rival voltou primeiro: cobra o que se apostou, tenha a missão acabado como for"""
    eu = _eu(E)
    for mid, m in sorted(_todas(E).items()):
        a = m.get('aposta')
        if not a or _hoje(E) <= a['dia']: continue
        n0 = _p(E, eu)['moedas']; _ap(E, _aposta_ef(E, eu, m, mid), f"{_nome(E, a['r'])} voltou primeiro, e cobra a aposta da missão {mid}", quem=(eu, a['r']), onde=_lugar(E, eu))
        if (n := n0 - _p(E, eu)['moedas']): _nota(E, f"{_nome(E, a['r'])} voltou primeiro, e a aposta da missão {mid} lhe custa {n} de prata.")


def encerra(E, mid, pid, ef, texto, tipo='missao'):
    """a missão acaba por outra porta: não se cumpriu, e também não é falta (sem o −1 de fama do largar)"""
    m = _todas(E)[mid]; estado.aplica(E, tipo, [_mis(mid, 'estado', 'falhou'), _mis(mid, 'quem', pid)] + ef, onde=m['onde'], quem=[pid], texto=texto)


def _frente(E, m, n, porque):
    import frentes
    fid = m.get('frente'); f = frentes.todas(E).get(fid)
    if not n or not f or f.get('fim'): return
    frentes.recua(E, fid, porque) if n < 0 else frentes.passo(E, fid, porque)


def _some(E, mid, m, f, d, pid):
    """o que muda no mundo depois do evento: a frente, e a pessoa que veio junto"""
    if d.get('est') == 'falhou': _frente(E, m, d.get('frente') or 0, f'o fim que {_nome(E, pid)} deu à missão {mid}')
    suj = m['trama'].get('q') if m.get('trama') else None
    if f == 'leva':
        lid = _p(E, pid)['lugar']; ef = [_poe(f"tramas/boca/{suj or 'viajante'}", dict(ate=_hoje(E) + T.LEVA_DIAS, mid=mid, veio=_p(E, suj).get('lugar')))]
        if suj and _p(E, suj).get('lugar') != lid: ef.append(['pessoa', suj, 'lugar', 'poe', lid])
        _ap(E, ef, f"{_nome(E, suj)} vai com {_nome(E, pid)}", quem=(pid, suj), onde=lid)
    if f == 'chama':
        q = quem(m); n = _p(E, q).get('moedas', 0) // 2 if _vivo(E, q) else 0
        ef = [['pessoa', q, 'moedas', 'soma', -n], ['estoque', m['onde'], 'prata', 'soma', n]] if n > 0 else []
        for k in _rua(E, m['onde'], (q, pid), estado.sorte(E, f'tramas|chama|{mid}')) if _vivo(E, q) else []: ef += _lembra(E, k, q, 'foi chamado por quem manda, e não soube responder', -3)
        _ap(E, ef, f"quem manda {estado.em(E, m['onde'])} chama {_nome(E, q)}, e fica com parte do que havia na bolsa", onde=m['onde'], quem=(q,))


NOTICIA = dict(conta='{pid} disse em voz alta o que {de} não queria que se soubesse', chama='quem manda {em} chamou {de} por causa de um papel do quadro', poupa='{pid} voltou {em} sem o que tinha ido buscar, e disse que não havia', leva='{pid} voltou {em} com alguém que não era do papel')


def _noticia(E, m, f, pid, ja):
    import noticias
    t = NOTICIA.get(f)
    return noticias.nova(E, m['onde'], t.format(pid=_nome(E, pid), de=_nome(E, quem(m)), em=estado.em(E, m['onde'])), 1, ('missão',), ja=ja, quem=pid) if t else []


def fecha(E, mid, pid, f, d, tipo_ev='missao', grupo=None, diz=None):
    """grava o fim: o que cumpre passa pelo `missoes.cumpre` (a xp, a fama, a frente); o que não cumpre, pelo `encerra`. Devolve a paga recebida"""
    import missoes
    m = _todas(E)[mid]; n0 = _p(E, pid)['moedas']; v, mais = _var(E, m, d, pid)
    if d.get('est') == 'cumprida':
        _AGORA[mid] = (f, d, mais)
        try: missoes.cumpre(E, mid, pid, tipo_ev=tipo_ev, grupo=grupo, diz=diz, var=v)
        finally: _AGORA.pop(mid, None)
    else:
        a, b = _paga(E, m, d.get('paga') or 0); ef = ([_do_bolso(E, m['de'], a)] if a else []) + ([_do_bolso(E, quem(m), b)] if b else []) + ([['pessoa', pid, 'moedas', 'soma', a + b]] if a + b else [])
        for campo, onde in (('paga_seg', m.get('seg')), ('paga_lugar', None)):
            if d.get(campo):
                x = _of(E, m, m['trama']['c'], onde); lid = _lugar(E, pid); x = int(x * d[campo]) if onde else x      # o que se disse na mesa: o dobro já vem contado
                if x > 0: ef += [_do_bolso(E, onde or lid, x), ['pessoa', pid, 'moedas', 'soma', x]]
        ef += efeitos(E, mid, pid, d, m, ef, f); ef += _noticia(E, m, f, pid, ef)
        encerra(E, mid, pid, ef, f"{_nome(E, pid)} fecha a missão {mid} de outro jeito: {_nome_fim(f, d) if f in T.FINS else 'a complicação a levou'}", tipo_ev)
    _some(E, mid, m, f, d, pid); return _p(E, pid)['moedas'] - n0


def _na_bigorna(E, pid, mid, m, f, d):
    """a peça de um fim (`falso`, `oficio`): 1 obra Comum, pela conta da bancada. (saiu?, o texto)"""
    import oficio, teste
    lid = _aqui(E, pid); c = oficio.conta(E, pid, 0, 'forja', lid); n = _metal(d); _passa(E, pid, max(1, int(d.get('blocos') or 1)), f"{_nome(E, pid)} trabalha na bigorna {estado.em(E, lid)}"); m = _todas(E).get(mid) or {}
    ef = [['pessoa', pid, 'carga.metal:0', 'soma', -n]]
    if f == 'falso': r = None; ok = True
    else: r = teste.rola(E, 'a peça da missão', 'Força', c['contra'], mais=c['mais'], bonus=c['afinidade'], quem=pid); ok = r['passou']
    _ap(E, ef + [_mis(mid, 'obra' if ok else 'of', f)], f"{_nome(E, pid)} gasta {n} de metal numa peça", tipo='forjar', quem=(pid,), onde=lid)
    return ok, (teste.diz(E, r) + '\n' if r else '') + (f'A peça está feita ({n} de metal).' if ok else f'A peça saiu errada: foram {n} de metal e o tempo. Resta outro fim.')


def _minha(E, pid, mid):
    m = _todas(E).get(mid) or _nao(f'não há a missão "{mid}".')
    if m['estado'] != 'tomada' or m.get('quem') != pid: _nao(f"{_nome(E, pid)} não tem a missão {mid} tomada.")
    return m


def fim(E, pid, mid, letra):
    """`missoes.py fim MID LETRA`: o fim escolhido, do começo ao fim. Devolve o texto"""
    estado.sem_luta(E)
    if not _vivo(E, pid): _nao('quem morreu não fecha missão.')
    m = _minha(E, pid, mid); L = fins_de(mid, m); x = next((x for x in L if x[0] == letra), None) or _nao(f"a missão {mid} tem os fins {', '.join(y[0] for y in L)}: `tramas.py ver {mid}`."); _, f, d = x
    out = _entrega_antes(E, pid, mid, m, d)
    if out: return out
    m = _todas(E)[mid]; pq, _ = _porque_nao(E, pid, mid, m, f, d)
    if pq: _nao(f'esse fim não cabe agora: {pq}.')
    if f == 'aperta': return _aperta(E, pid, mid, m, d)
    if _forja(f, d) and m.get('obra') != f:
        ok, t = _na_bigorna(E, pid, mid, m, f, d); out = [t]; m = _todas(E)[mid]
        if not ok or m['estado'] != 'tomada': return t
        pq, _ = _porque_nao(E, pid, mid, m, f, d)
        if pq: return f"{t} Falta o resto: {pq}. Depois, de novo `missoes.py fim {mid} {letra}`."
    else: out = []
    if f not in ('feito', 'falso', 'oficio') and d.get('blocos'):
        _passa(E, pid, d['blocos'], f"{_nome(E, pid)}: {_nome_fim(f, d)}"); m = _todas(E)[mid]
        if m['estado'] != 'tomada': return f'O tempo passou, e a missão {mid} passou com ele.'
    import porta
    fm = porta.fama_diz(E, m, pid) if d.get('est') == 'cumprida' else 'sem fama, e sem falta'; tr = porta.paga_diz(E, m) if m.get('troca') and d.get('paga') and d.get('est') == 'cumprida' else None; xp = []; n = fecha(E, mid, pid, f, d, diz=xp)
    out.append(f"Missão {mid}, {_nome_fim(f, d)}: {tr or (f'{n:+d} de prata'.replace('-', '−') if n else 'sem prata')}, {fm}."); out += xp
    if f == 'feito' and d.get('blocos'): out.append(_segurado(E, pid, m, d['blocos']))
    if f == 'feito' and m.get('trama', {}).get('m') and 'mao' not in sei(m) and _mo(mid, m).get('f'): out.append('Já na mão de outro, você repara: ' + _fmt(E, m, _mo(mid, m)['mao']) + '.')
    if d.get('pista'): out += _outra_pista(E, pid, m)
    return '\n'.join(x for x in out if x)


def _segurado(E, pid, m, n):
    """quem recebeu o recado segura o portador: os blocos passam depois da entrega"""
    import ato
    feito, pq = ato.passa(E, pid, int(n), 'esperar', texto=f"seguram {_nome(E, pid)} até a resposta ficar pronta", para=False); return f"Mandam você esperar a resposta, e a porta fica fechada por {estado.tantos(feito, 'bloco')}."


def _outra_pista(E, pid, m):
    """quem senta e fica ouve: uma pista de outra missão, ou da alma de alguém dali"""
    import alma
    for k, x in sorted(_todas(E).items()):
        if (x.get('trama') or {}).get('m') and x['estado'] in ('aberta', 'tomada') and x['onde'] == m['onde'] and x is not m and _falta_pista(x): return [f'E fala-se de outra coisa ({k}).'] + _da_pista(E, pid, k, _falta_pista(x))
    q = next((k for k in sorted(alma.gente_viva(E, m['onde'])) if k != quem(m) and alma.de(E, k).get('segredo') and 'voz' not in alma.pistas(E, pid, k)), None)
    if not q: return []
    _ap(E, alma._pista(E, pid, q, 'voz'), f"{_nome(E, pid)} ouve falar de {_nome(E, q)}", tipo='fala', quem=(pid,)); return [alma._texto_parte(E, q, 'voz') + '.']


def _aperta(E, pid, mid, m, d):
    import fala
    q = quem(m); como = f'missoes.py fim {mid} ' + next(l for l, f, _ in fins_de(mid, m) if f == 'aperta'); chave = f'tramas_aperta_{mid}'
    if E['turno'].get('tramas_viu') != [chave, estado.agora(E)]:
        E['turno']['tramas_viu'] = [chave, estado.agora(E)]; return _teste(E, pid, q, 'medio', 'que pague o que a verdade vale', como, so=True)[1]
    ok, t = _teste(E, pid, q, 'medio', 'que pague o que a verdade vale', como); E['turno'].pop('tramas_viu', None); n = _nova_paga(E, m, d)
    ef = [_mis(mid, 'ap', 1)] + ([_mis(mid, 'paga', n)] if ok else []) + _lembra(E, q, pid, 'pôs preço no que sabia de mim', -1 if ok else -2)
    if ok and m.get('troca'): ef = [f for f in ef if f[3] != 'paga']
    _ap(E, ef, f"{_nome(E, pid)} põe preço no que sabe da missão {mid}", quem=(pid, q), onde=m['onde'])
    return t + '\n' + (f'A paga da missão {mid} agora é de {n} de prata. Falta escolher o fim.' if ok else 'A paga fica como está, e isso não vai ser esquecido. Falta escolher o fim.')


# ---------- as complicações ----------
def _cp(m): return m.get('cp') or {}


def _calou(E, pid, m, c):
    """o que o personagem fez antes e que evita esta complicação"""
    cl = m.get('cl')
    if c in ('outro_pedido', 'embrulho_mexe', 'bolsa_vazia'): return cl == dict(outro_pedido='dizer', embrulho_mexe='abrir', bolsa_vazia='testemunha')[c]
    if c == 'hora_marcada': return bool(m.get('perg'))
    if c == 'segue_voce': return E['relogio']['bloco'] == 0
    if c == 'revista': import gente; return any(_p(E, k).get('papel') in ('guarda', 'capitão') and gente.afeto(E, k, pid)[0] >= 15 for k in __import__('alma').gente_viva(E, m['onde']))
    if c == 'um_braco_so': return bool(((_p(E, pid).get('marca') or {}).get('caca') or {}).get('com'))
    if c == 'ninhada': return (_hoje(E) % 364) // 91 != 0
    if c == 'o_alvo_fala': return E['relogio']['bloco'] in M.ESCUROS
    return False


def _segundo(E, pid, m, c):
    """quem entra na complicação, além de quem já está nela"""
    import rivais, regiao
    if c == 'outro_pedido': L = [k for k in _vizinhos_de(E, quem(m), True) if _p(E, k)['moedas'] >= 6 and k != m['trama'].get('q')]; s = max(L, key=lambda k: _of(E, m, c, k), default=None); return s if s and 3 * _of(E, m, c, s) >= m['paga'] > 0 else None      # quem paga mais perto do que o papel paga; por menos de um terço, ninguém se mete
    if c == 'saiu_na_frente': s = regiao.saltos(E, m['onde']); L = [k for k in sorted(rivais.rivais(E)) if s.get(_p(E, k)['lugar'], 99) <= 2 and k != quem(m) and _of(E, m, c, k)]; return max(L, key=lambda k: _of(E, m, c, k), default=None)      # o que tem com que apostar
    return None


def _acontece(E, pid, mid, qd):
    """a complicação do momento `qd`, se é a hora dela: a cena e as letras (uma vez por missão)"""
    m = _todas(E)[mid]; c = (m.get('trama') or {}).get('c')
    if not c or _cp(m) or T.COMPLICA[c]['qd'] != qd or pid != _eu(E): return []
    if _calou(E, pid, m, c): _ap(E, [_mis(mid, 'cp', dict(l='-', d=_hoje(E)))], f'(segredo do Mestre) a missão {mid} segue sem tropeço', tipo='mestre'); return []
    s = _segundo(E, pid, m, c)
    if s is None and c in ('outro_pedido', 'saiu_na_frente'): return []
    n = _of(E, m, c, s); cp = dict(l='?', d=_hoje(E), **({'n': n} if n else {}))      # a oferta dita é a que se paga
    if c == 'dobro_na_estrada' and not 0 < 2 * m['paga'] <= n: return []      # quem oferece o dobro tem o dobro
    ef = [_mis(mid, 'cp', cp)] + ([_mis(mid, 'seg', s)] if s else []); _ap(E, ef, f"a missão {mid} complica: {_fmt(E, dict(m, seg=s, cp=cp), T.COMPLICA[c]['sinal'])}", quem=(pid,), onde=m['onde']); return _tela_cp(E, mid)


def _revista(E, pid, m):
    """a guarda quer ver: o que a lei do reino em que ele está diz da coisa, e dele (a área 12). A chave de T.REVISTA. Belogar não tem lei contra coisa que se leva: ali é a sorte da tabela"""
    import reinos
    r = reinos.de(E, pid); v = reinos.parte('vida')
    if ((_p(E, pid).get('marca') or {}).get('procurado') or {}).get(r): return 'procurado'
    if r == reinos.HOJE: return 'belogar'
    return 'lei' if v and not m.get('leva') and any(x['k'] == m['alvo'] for x in v.proibido(E, pid, r)) else 'limpo'


def _letra_cp(E, pid, m, t, d):
    """a letra como se lê: a frase, o que a lei diz (na revista), e se ela acaba a missão ou pode voltar"""
    k = _revista(E, pid, m) if '{lei}' in t else None
    if 'a paga sobe um quarto' in t and not m.get('troca') and _entra(E, dict(m, paga=_px(E, m, '', 1.25)[0][-1])) <= _entra(E, m): t = re.sub(r'[:,] a paga sobe um quarto', '', t)      # a bolsa não alcança: ela não sobe, e a letra não diz que sobe
    return _fmt(E, m, t.replace('{lei}', T.REVISTA[k][0] if k else '')) + _aviso(E, d if k in (None, 'belogar') else {**{x: y for x, y in d.items() if x != 'sorte'}, **({} if k == 'limpo' else {'est': 'falhou'})}, m, pid)      # onde a lei responde, não há sorte
def _ouve(m): return quem(m) if m['trama']['c'] in ('outro_pedido', 'ouvido_na_porta') else None      # a quem se faz o pedido de uma letra
def _custo(d):
    """o que uma letra tira dele na hora, tirado do efeito dela: a letra nunca cobra calada"""
    return [estado.tantos(d.get('blocos') or 0, 'bloco')] * bool(d.get('blocos')) + [f"{d.get('prata')} de prata"] * bool(d.get('prata')) + [f"{d.get('comida')} de comida"] * bool(d.get('comida')) + ([f"{d['mat'][1]} de {estado.nome_bem(d['mat'][0])}"] if d.get('mat') else []) + [f"cansaço +{d.get('cansaco')}"] * ((d.get('cansaco') or 0) > 0)
def _aviso(E, d, m=None, pid=None):
    """o que a letra não diz sozinha, antes de ele escolher: o que ela custa, o dado que pede e o que sai dele, em quanto fica a paga, que ela acaba a missão, que é contra a lei, que pode voltar"""
    L = _custo(d)
    if 'teste' in d: L.append(f"{_dado_diz(E, pid, _ouve(m), d['teste'][0])}. Passou: {_fmt(E, m, d['teste'][3])}. Falhou: {_fmt(E, m, d['teste'][4])}")
    if d.get('px') is not None and m: L.append(_px_diz(E, m, d['px']))
    if 'sorte' in d and d['sorte'][1].get('est') == 'falhou': L.append('se ficarem, a missão acaba, sem falta')
    L += ['a missão acaba aqui, sem falta'] * (d.get('est') == 'falhou') + ['é contra a lei daqui'] * bool(d.get('lei')) + ['isso pode voltar'] * any(x and not T.CONTAS[x[0]].get('bom') for x in (d.get('conta'), d.get('depois'))); return f" ({'; '.join(L)})" if L else ''


def _tela_cp(E, mid):
    m = _todas(E)[mid]; r = T.COMPLICA[m['trama']['c']]; return [f"**{mid}:** {_fmt(E, m, r['sinal'])}."] + [f"  {l}) {_letra_cp(E, _eu(E), m, t, d)}" for l, (t, d) in r['op'].items()] + [f'  (`tramas.py passo {mid} LETRA`)']


def _resolve(E, pid, chave, d, como, o_que, so, ouvinte=None):
    """tira o dado de dentro de uma saída (o teste, a sorte) e devolve os efeitos que valem: (efeitos, texto) ou (None, texto) se só mostrou"""
    d = dict(d); t = ''
    if 'teste' in d:
        grau, sim, nao, ts, tn = d.pop('teste'); ok, t = _teste(E, pid, ouvinte, grau, o_que, como, so)
        if ok is None: return None, t
        d.update(sim if ok else nao); d['saiu'] = ('Passou: ' + ts) if ok else 'Falhou: ' + tn
    elif so: return None, 'Essa saída não pede dado: escolha a letra, sem `conta`.'
    if 'sorte' in d: ch, sim, nao, ts, tn = d.pop('sorte'); foi = estado.sorte(E, f'tramas|sorte|{chave}').random() < ch; d.update(sim if foi else nao); d['saiu'] = ts if foi else tn
    return d, t


def _falta_para(E, pid, d):
    p = _p(E, pid); cg = p.get('carga') or {}
    if d.get('aposta', 0) > p.get('moedas', 0): return f"pede {d['aposta']} de prata"
    if d.get('prata', 0) > p.get('moedas', 0): return f"pede {d['prata']} de prata"
    if d.get('mat') and cg.get(d['mat'][0], 0) < d['mat'][1]: return f"pede {d['mat'][1]} de {estado.nome_bem(d['mat'][0])}"
    if d.get('comida', 0) > cg.get('comida', 0): return f"pede {d['comida']} de comida na carga"


def passo(E, pid, mid, letra, so=False):
    """a escolha de uma complicação"""
    m = _minha(E, pid, mid)
    if _cp(m).get('l') != '?': _nao(f'a missão {mid} não tem escolha na mesa.')
    c = m['trama']['c']; r = T.COMPLICA[c]; t, d = r['op'].get(letra) or _nao(f"as letras são {', '.join(r['op'])}.")
    if d.get('aposta'): d = dict(d, aposta=_of(E, m, c, m.get('seg')))
    x = _falta_para(E, pid, d)
    if x: _nao(f'não dá: {x}.')
    if d.get('aposta') == 0: _nao(f"{_nome(E, m.get('seg'))} já não tem o que apostar.")
    letra_diz = _letra_cp(E, pid, m, t, {}); evento = _fmt(E, m, t.replace(': {lei}', '')); pago = _custo(d)
    if '{lei}' in t: k = _revista(E, pid, m); t = t.replace(': {lei}', ''); s = d['sorte']; d = dict(d, sorte=(dict(belogar=s[0], limpo=0).get(k, 1), *s[1:3], T.REVISTA[k][1] or s[3], s[4]))
    como = f'tramas.py passo {mid} {letra}'; ouv = _ouve(m); d, dito = _resolve(E, pid, mid + c, d, como, r['nome'], so, ouv)
    if d is None: return dito
    if d.get('saiu'): d['saiu'] = _fmt(E, m, d['saiu'])
    _passa(E, pid, d.get('blocos') or 0, f"{_nome(E, pid)}: {r['nome']}"); m = _todas(E)[mid]
    if m['estado'] != 'tomada': return f'O tempo passou, e a missão {mid} passou com ele.'
    base = [_mis(mid, 'cp', dict(_cp(m), l=letra, d=_hoje(E)))]; out = [dito, _mai(letra_diz) + (f" ({', '.join(pago)})" if pago else '') + '.', _mai(d['saiu']) + '.' if d.get('saiu') else '']
    if d.get('px') is not None: base += _px(E, m, mid, d['px'])
    if d.get('fl') or d.get('sem'): base.append(_mis(mid, 'fl', {**(m.get('fl') or {}), d.get('fl') or 'sem': 1}))
    if d.get('aposta'): base.append(_mis(mid, 'aposta', dict(r=m['seg'], n=d['aposta'], dia=_hoje(E) + estado.sorte(E, f'tramas|aposta|{mid}').randint(2, 5))))
    _ap(E, base, f"{_nome(E, pid)}, na missão {mid}: {evento}", quem=(pid,), onde=m['onde']); m = _todas(E)[mid]
    if d.get('est') == 'falhou': n = fecha(E, mid, pid, 'passo', d); return '\n'.join(x for x in out + [f'A missão {mid} acaba aqui, sem falta' + (f': {n:+d} de prata' if n else '') + '.'] if x)
    ef = efeitos(E, mid, pid, d, m); _ap(E, ef, f'o que ficou da escolha na missão {mid}', quem=(pid,), onde=m['onde'])
    if d.get('pista'): q = d['pista'] if d['pista'] in ('mao', 'rua', 'voz') else _falta_pista(_todas(E)[mid]); out += _da_pista(E, pid, mid, q) if q and m['trama'].get('m') else ['E não havia mais do que isso.']
    if d.get('ferida'): out.append('Uma pedra solta: a perna abriu (ferida leve).' if any(f[0] == 'ferida' for f in ef) else 'A volta foi escura, e as pernas aguentaram.')
    return '\n'.join(x for x in out if x)


def _px_diz(E, m, x):
    """em quanto fica a paga, com o número que o `_px` vai gravar"""
    import porta
    v = _px(E, m, '', x)[0][-1]
    if isinstance(v, dict): return 'a paga fica em ' + porta.paga_diz(E, dict(m, troca=v))
    n = _entra(E, dict(m, paga=v)) if v else 0; return f'a paga fica em {n} de prata' if n else 'fica sem paga'      # o que entra, e não o que fica escrito: a bolsa pode não alcançar
def _entra(E, m):
    """a prata que entra se a missão se cumpre como está no papel"""
    a = _paga(E, m, 1)[0]; return a + _adianta(E, m, 1, a)
def _px(E, m, mid, x):
    """a paga da missão que segue, vezes x: a prata, os dias de casa ou as unidades"""
    if isinstance(m.get('troca'), dict):
        t = dict(m['troca']); k = 'dias' if t['k'] == 'casa' else 'n'; n = t[k] * x; t[k] = max(1, math.ceil(n) if x > 1 else math.floor(n)); return [_mis(mid, 'troca', t if x else None)]
    return [_mis(mid, 'paga', max(0, int(m['paga'] * x) if x <= 1 else max(m['paga'], _paga(E, m, x)[0])))]      # sobe até onde a bolsa de quem paga aguenta, e é esse o número que a letra diz


def _entrega_antes(E, pid, mid, m, d):
    """a complicação da porta: aparece na hora de entregar, e a entrega espera a letra"""
    import missoes
    if _cp(m).get('l') == '?': return '\n'.join(_tela_cp(E, mid))
    if d.get('est') != 'cumprida' or estado.fora(E, pid): return None
    if not ((m.get('fl') or {}).get('sem') or missoes.confere(E, mid, pid)[0]) or missoes.longe_da_paga(E, m, _p(E, pid)): return None
    return '\n'.join(_acontece(E, pid, mid, 'entrega')) or None


def entrega(E, pid, mid):
    """(missoes.entrega) a missão que tem história fecha por aqui, pelo fim do papel; None: a de sempre"""
    m = _todas(E).get(mid) or {}
    return fim(E, pid, mid, 'a') if m.get('trama') else None


# ---------- tomar, largar, vencer ----------
def tomou(E, pid, mid):
    """(missoes.toma) as linhas depois de tomar: o papel que se lê, a coisa que se recebe, a complicação"""
    m = _todas(E)[mid]
    if not m.get('trama') or pid != _eu(E): return ''
    L = _le(E, pid, mid)
    if m['trama'].get('m'):
        r = _mo(mid, m); la = _la(E, m)
        if (m.get('leva') and (not r.get('f') or ((_p(E, pid).get('maestria') or {}).get('forja') or 0) >= 2)) or (not m.get('leva') and la == _p(E, pid)['lugar']): L += _da_pista(E, pid, mid, 'mao')
        L += _letra(E, mid)
    L += _acontece(E, pid, mid, 'tomar')
    if m['trama'].get('m'): L.append(f'`tramas.py pergunta {mid}` · `rua {mid}` · `ver {mid}`')
    return '\n' + '\n'.join(L) if L else ''


def _le(E, pid, mid):
    """o papel reescrito tem uma frase riscada: quem o lê ganha a pista da rua"""
    m = _todas(E)[mid]
    return ['No papel reescrito há uma frase riscada.'] + _da_pista(E, pid, mid, 'rua') if m.get('rx') and (m.get('trama') or {}).get('m') and 'rua' not in sei(m) else []


def _letra(E, mid):
    """o que o arquivo do Mestre põe na descrição de alguns papéis (e a conta de quantos ele viu)"""
    s = _sm().get('LETRA') or {}; m = _todas(E)[mid]; k = m['trama']['m']; n = _oc(E).get(s.get('conta')) or 0
    if k not in (s.get('em') or ()) or m['trama'].get('p') or m.get('lt') or estado.sorte_fixa(E, f'tramas|letra|{mid}').random() >= s['chance']: return []
    _ap_s(E, [_poe(s['conta'], min(s['max'], n + 1)), _mis(mid, 'lt', 1)], 'um papel como outros'); return [s['sinal']]


def vence(E, mid):
    """(missoes.virada) o papel que ninguém pegou: a coisa acontece sem o personagem, e sai uma notícia. False: a missão é das de sempre"""
    import noticias
    m = _todas(E)[mid]; r = _mo(mid, m)
    if not r: return False
    lid = m['onde']; d = T.VENCE.get(m['trama']['m']) or {}; suj = m['trama'].get('q'); q = quem(m); ef = [_mis(mid, 'estado', 'venceu')]; l = E['lugares'][lid]; er = E['lugares'].get(_la(E, m)) or {}
    if d.get('bicho') and (er.get('bichos') or {}).get(m['alvo'], 0) >= 2: ef.append(['lugar', _la(E, m), f"bichos.{m['alvo']}", 'soma', -1])
    if d.get('preco'): x, dias = d['preco']; ef.append(_poe(f'tramas/caro/{lid}', dict(x=x, ate=_hoje(E) + dias)))
    if d.get('chega') and _vivo(E, m.get('quem_vai')) and m.get('alvo') in E['lugares'] and not estado.fora(E, m['quem_vai']): ef.append(['pessoa', m['quem_vai'], 'lugar', 'poe', m['alvo']])
    if d.get('pop') and (l.get('pop') or 0) > 20: ef.append(['lugar', lid, 'pop', 'soma', d['pop']])
    if d.get('comida') and (l.get('estoque') or {}).get('comida', 0) >= d['comida']: ef.append(['estoque', lid, 'comida', 'soma', -d['comida']])
    if d.get('magoa') and _vivo(E, suj) and suj != q: ef += _lembra(E, suj, q, 'pôs num papel o que devia ter dito a mim', d['magoa'])
    if d.get('rua'): ef += [f for k in _rua(E, lid, (q, suj, _eu(E)), estado.sorte(E, f'tramas|vence|{mid}')) for f in _lembra(E, k, q, 'pagava com o alheio', d['rua'])]
    ef += noticias.nova(E, lid, _mai(_fmt(E, m, r['vence'])) + f' ({estado.em(E, lid)})', 1, ('missão',), ja=ef)
    estado.aplica(E, 'missao', ef, onde=lid, texto=f'a missão {mid} venceu no quadro, sem ninguém')
    if d.get('frente') and not m.get('noite'): _frente(E, m, 1, 'ninguém avisou')
    return True


@G.em('materia.preco', ordem=60)
def _preco(preco_, E, lid, bem):
    x = _oc(E).get(f'tramas/caro/{lid}'); return preco_ * x['x'] if x and preco_ and x['ate'] >= _hoje(E) and G.vale(E) else None


# ---------- o rival fecha a missão do jeito dele ----------
def _escolhe_rival(E, mid, pid):
    """o fim que a alma do rival escolhe: a primeira chave que bate entre os fins do motivo; senão, o do papel"""
    m = _todas(E)[mid]; d = _alma(E, pid); tem = {d.get('quer'), d.get('teme'), d.get('nunca')} - {None}; suj = m['trama'].get('q')
    for l, f, x in fins_de(mid, m):
        if f == 'aperta' or (f == 'leva' and suj and _p(E, suj).get('papel') in T.SENHORES) or (f == 'poupa' and suj == pid): continue
        if tem & set(T.FINS[f]['quem']) and _p(E, pid)['moedas'] >= (x.get('bolso') or 0): return f, x
    return 'feito', fins_de(mid, m)[0][2]


def rival_antes(E, mid, pid, grupo=None):
    """(rivais) antes de matar o dono da frente: o rival que não o quer morto fecha a missão por outra porta, e o alvo segue vivo. True: já fechou"""
    m = _todas(E).get(mid) or {}
    if not (m.get('trama') or {}).get('m') or m['tipo'] != 'matar': return False
    f, d = _escolhe_rival(E, mid, pid)
    if d.get('est') == 'cumprida' and not d.get('sem'): return False
    fecha(E, mid, pid, f, d, tipo_ev='rival', grupo=grupo); return True


def do_rival(E, mid, pid, grupo=None):
    """(missoes.cumpre, no começo) o fim do rival: None segue como é; 0, já fechou"""
    m = _todas(E)[mid]; t = m.get('trama') or {}
    if mid in _AGORA or not t: return None
    if t.get('c') == 'bolsa_vazia': return dict(paga=m['paga'] // 3)
    if t.get('c') == 'um_braco_so' and _alma(E, pid).get('nunca') == 'para_tras' and not t.get('m'):
        fecha(E, mid, pid, 'passo', dict(est='falhou', rua=2), tipo_ev='rival', grupo=grupo); return 0
    if not t.get('m'): return None
    f, d = _escolhe_rival(E, mid, pid)
    if f == 'feito': return None
    fecha(E, mid, pid, f, d, tipo_ev='rival', grupo=grupo); return 0


# ---------- chegar: a mão, e as complicações do caminho e do lugar ----------
def _dele(E, pid): return [(k, m) for k, m in sorted(_todas(E).items()) if m['estado'] == 'tomada' and m.get('quem') == pid and m.get('trama')]


def _chegou(E, pid, lid):
    if pid != _eu(E): return []
    L = []; uma = False
    for mid, m in _dele(E, pid):
        x = _la(E, m)
        if lid != x and (E['lugares'].get(lid) or {}).get('masmorra') != x: continue
        if not m.get('la'): _ap(E, [_mis(mid, 'la', _hoje(E))], f'(segredo do Mestre) {_nome(E, pid)} chegou ao lugar da missão {mid}', tipo='mestre')
        r = _mo(mid, m)
        if r and 'mao' not in sei(m) and not (m.get('leva') and r.get('f')): L += _da_pista(E, pid, mid, 'mao')
        if not uma and (y := _acontece(E, pid, mid, 'caminho') if not m.get('leva') and m['tipo'] != 'escolta' else []): L += y; uma = True
        if not uma and (y := _acontece(E, pid, mid, 'lugar')): L += y; uma = True
    return L


@G.em('ermo.entra', ordem=60)
def _no_ermo(E, pid, lid): return _chegou(E, pid, lid)


@G.em('viagem.chega', ordem=60)
def _na_vila(E, pid): return _chegou(E, pid, _p(E, pid)['lugar']) + (_naufrago(E, pid) or _reliquia(E, pid) or _tres_roubos(E, pid))


@G.em('viagem.bloco', ordem=70)
def _na_estrada(E, pid, v):
    if pid != _eu(E): return []
    for mid, m in _dele(E, pid):
        if (m.get('leva') or m['tipo'] == 'escolta') and (y := _acontece(E, pid, mid, 'caminho')): v['parou'] = f'a missão {mid} pede uma escolha (`tramas.py passo {mid} LETRA`)'; return y      # quem o para na estrada para a viagem
    return []


@G.em('luta.cenario', ordem=70)
def _alvo_na_luta(E, S, C):
    """o que a complicação deixou no alvo: já ferido, já cansado de outro, ou mãe de ninhada"""
    eu = _eu(E)
    if not eu or not any(f.get('id') == eu and f.get('lado') == 'A' for f in S['L']): return
    for mid, m in _dele(E, eu):
        fl = m.get('fl') or {}; onde = _aqui(E, eu); alvo = next((f for f in S['L'] if f.get('lado') == 'B' and (f.get('bicho') == m['alvo'] if m['tipo'] == 'caça' else f.get('id') and f['id'] == _dono_da_frente(E, m))), None)
        if not alvo or onde != _la(E, m) or fl.get('sem'): continue
        x = .5 if fl.get('metade') else .75 if fl.get('junto') else 1
        if x < 1: alvo['pv'] = max(1, min(alvo['pv'], math.ceil(alvo['pvmax'] * x))); alvo['pv_visto'] = alvo['pv']
        if fl.get('mae') and isinstance(alvo.get('def_fixa'), (int, float)): alvo['def_fixa'] += 2


# ---------- a fala: quem sabe por que se pede, pede melhor ----------
def _sabido(E, pid, ouvinte): return next((k for k, m in sorted(_todas(E).items()) if (m.get('trama') or {}).get('m') and quem(m) == ouvinte and sabe(m) and not m.get('us') and caderno.sabe(_p(E, pid), 'seg/' + k)), None)


@G.em('fala.conta', ordem=60)
def _na_conta(E, pid, ouvinte, degrau, jeito): return [(3, 'sabe por que pediu')] if ouvinte and pid == _eu(E) and _sabido(E, pid, ouvinte) else []


@G.em('fala.depois', ordem=60)
def _gastou(E, pid, ouvinte, ok, jeito):
    k = _sabido(E, pid, ouvinte) if ouvinte and pid == _eu(E) else None
    if k: _ap_s(E, [_mis(k, 'us', 1)], 'o que se sabia pesou uma vez')
    return []


# ---------- a pergunta, a rua, a cláusula ----------
def _missao(E, mid):
    m = _todas(E).get(mid) or _nao(f'não há a missão "{mid}" (`missoes.py ver`).')
    if m['estado'] not in ('aberta', 'tomada'): _nao(f"a missão {mid} já acabou ({m['estado']}).")
    if m['estado'] == 'tomada' and m.get('quem') != _eu(E): _nao(f'a missão {mid} está na mão de outro.')
    return m


def _olho(E, eu, m, o_que):
    import teste
    a = _p(E, eu)['atributos']; at = max(('Empatia', 'Percepção'), key=lambda x: a.get(x, 0)); fd = (T.MOTIVOS.get((m.get('trama') or {}).get('m')) or {}).get('fd') or estado.sorte_fixa(E, f"tramas|fd|{m['onde']}|{m['alvo']}|{m['desde']}").randint(1, 3)
    return teste.rola(E, o_que, at, T.OLHA_CD + T.OLHA_FUNDO * fd, quem=eu)


def c_pergunta(E, eu, pos, op):
    import teste
    if not pos or (len(pos) > 1 and pos[1] != 'cara'): _nao('uso: pergunta MISSÃO [cara].')
    mid = pos[0]; m = _missao(E, mid); q = quem(m); estado.presente(E, eu, 'perguntar')
    if q not in E['gente']: _nao(f'quem pôs esse papel foi {_nome(E, q)}: não há a quem perguntar.')
    if not _vivo(E, q): _nao(f"{_nome(E, q)} {estado.morte_diz(E, _p(E, q))}.")
    if estado.onde(E, q) != _aqui(E, eu): _nao(f"{_nome(E, q)} está {estado.em(E, estado.onde(E, q))}.")
    r = _mo(mid, m); n = _nome(E, q)
    if len(pos) > 1:
        if not r or not r.get('ou') or not sabe(m): _nao('só se pergunta na cara quando já se tem duas leituras.')
        if len(sei(m)) > 2 or caderno.sabe(_p(E, eu), f'seg/{mid}@certo'): _nao('isso você já sabe.')
        ok, t = _teste(E, eu, q, 'medio', 'que diga qual das duas é', f'tramas.py pergunta {mid} cara', 'conta' in op.get('_', ()))
        if not ok: return t if ok is None else t + f'\n{n} olha para o lado, e a pergunta fica no ar.'
        v = _verdade(E, mid, m, True); _ap(E, caderno.aprende(E, eu, f'seg/{mid}@certo', v), f'{n} responde', tipo='fala', quem=(eu, q), onde=m['onde']); return t + f'\n**Das duas, uma:** {v}.'
    if m.get('perg'): _nao(f'você já perguntou isso a {n}: a resposta é a mesma.')
    d = _olho(E, eu, m, f'ouve o que {n} não diz'); L = [teste.diz(E, d)]; _ap(E, [_mis(mid, 'perg', _hoje(E))], f'{_nome(E, eu)} pergunta a {n} por que pede ({mid})', tipo='fala', quem=(eu, q), onde=m['onde'])
    fr = _fmt(E, m, r['diz']) if r else estado.sorte_fixa(E, f'tramas|sem|{mid}').choice(T.SEM)
    if r and d['passou']: L += _da_pista(E, eu, mid, 'voz')
    else: L.append(f'{n} diz: {fr}' + (' Parece verdade.' if d['passou'] or d['total'] <= d['contra'] - 10 else ''))
    if (m.get('trama') or {}).get('c') == 'hora_marcada' and not _cp(m): L.append(f'E mais: "tem de ser logo". Quem sabe disso antes de tomar não é apanhado pela pressa.')
    return '\n'.join(L + _le(E, eu, mid))


def c_rua(E, eu, pos, op):
    import teste
    if len(pos) != 1: _nao('uso: rua MISSÃO.')
    mid = pos[0]; m = _missao(E, mid); q = quem(m); p = estado.presente(E, eu, 'ouvir a rua')
    if p['lugar'] != m['onde']: _nao(f"a rua que sabe disso é a {estado.de(E, m['onde'])}.")
    if q not in E['gente']: _nao('esse papel é do lugar, e não de alguém: a rua não tem o que contar.')
    if m.get('rua_d') == _hoje(E): _nao('hoje a rua já disse o que tinha a dizer. Amanhã.')
    if 'rua' in sei(m): _nao('isso a rua já lhe contou.')
    L = [k for k in dict.fromkeys(_vizinhos_de(E, q) + _vizinhos_de(E, q, True)) if k != q]
    import alma
    L = L or [k for k in sorted(alma.gente_viva(E, m['onde'])) if k != q and _p(E, k).get('papel') in T.OUVEM and not _crianca(E, k)]      # sem laço nem mágoa por perto, quem ouve todo mundo
    if not L: _nao(f"ninguém {estado.em(E, m['onde'])} sabe da vida de {_nome(E, q)}.")
    boca = estado.sorte(E, f'tramas|boca|{mid}').choice(L); _passa(E, eu, 1, f"{_nome(E, eu)} ouve a rua {estado.em(E, m['onde'])}"); m = _todas(E).get(mid) or {}
    if m.get('estado') not in ('aberta', 'tomada'): return 'O bloco passou, e o papel já não está no quadro.'
    d = _olho(E, eu, m, 'separa o que a rua sabe do que ela inventa'); out = [teste.diz(E, d)]; ef = [_mis(mid, 'rua_d', _hoje(E))]
    if not d['passou']: ef += _lembra(E, q, eu, 'andou perguntando de mim', -1); out.append(f'{_nome(E, boca)} fala muito, e não diz nada que sirva. {_nome(E, q)} vai saber que você perguntou.')
    _ap(E, ef, f"{_nome(E, eu)} pergunta por {_nome(E, q)} na rua", tipo='fala', quem=(eu, boca), onde=m['onde'])
    if d['passou']: out.append(f'Quem fala é {_nome(E, boca)}.'); out += _da_pista(E, eu, mid, 'rua') if _mo(mid, m) else [_mai(_fmt(E, m, estado.sorte_fixa(E, f'tramas|ruasem|{mid}').choice(T.RUA_SEM))) + '.']
    return '\n'.join(out)


def _sem_clausula(E, m, k):
    """por que esta cláusula não diz nada neste papel (e seria pagar por ela à toa), ou None"""
    if k == 'vivo' and m['tipo'] not in ('caça', 'matar', 'escolta') and not _dono_da_frente(E, m): return 'neste papel não há gente nem bicho a trazer vivo'
    if k == 'abrir' and m['tipo'] in ('caça', 'matar', 'escolta'): return 'neste papel não se leva coisa nenhuma que se abra'
    return None


def c_clausula(E, eu, pos, op):
    if len(pos) != 2 or pos[1] not in T.CLAUSULAS: _nao('uso: clausula MISSÃO ' + '|'.join(T.CLAUSULAS) + '.')
    mid, k = pos; m = _missao(E, mid); q = quem(m); estado.presente(E, eu, 'tratar')
    if m['estado'] != 'aberta': _nao('a cláusula se pede antes de tomar.')
    if m.get('cl') or m.get('cln'): _nao('uma cláusula por missão: essa já teve a dela.')
    if q in E['gente'] and estado.onde(E, q) != _aqui(E, eu): _nao(f"{_nome(E, q)} está {estado.em(E, estado.onde(E, q))}.")
    if q not in E['gente'] and _aqui(E, eu) != m['onde']: _nao(f"isso se trata {estado.em(E, m['onde'])}.")
    if (pq := _sem_clausula(E, m, k)): _nao(f"{pq}. Aqui cabem: {', '.join(x for x in T.CLAUSULAS if not _sem_clausula(E, m, x))}.")
    t = T.CLAUSULAS[k][0]; r = _mo(mid, m); nao = bool(r) and r['rec'] == k; ef = [_mis(mid, 'cln' if nao else 'cl', k)] + _px(E, m, mid, T.CLAUSULA['recusa' if nao else 'paga'])
    _ap(E, ef, f"{_nome(E, eu)} pede uma cláusula na missão {mid}: {t}", quem=(eu, q), onde=m['onde']); import porta; m = _todas(E)[mid]; pg = porta.paga_diz(E, m); n = _nome(E, q)
    if nao: return f'"{_mai(t)}." {n} muda de cor, e diz que não. A paga cai: {pg}.\n' + '\n'.join(_da_pista(E, eu, mid, 'voz'))
    return f'"{_mai(t)}." {n} aceita, e desconta: {pg}.'


# ---------- ver ----------
def c_ver(E, eu, pos, op):
    import missoes, porta
    if pos and pos[0] in _todas(E):
        mid = pos[0]; m = _missao(E, mid); L = [f"{mid} · {missoes.texto(E, m)} · {porta.paga_diz(E, m)} · até o Dia {m['prazo']} · de {_nome(E, quem(m))}"]
        if m.get('cl'): L.append(f"Está combinado: {T.CLAUSULAS[m['cl']][0]}.")
        if (a := m.get('aposta')): L.append(f"Aposta pendente: {a['n']} de prata com {_nome(E, a['r'])}, em quem volta primeiro.")
        if m['onde'] == _p(E, eu)['lugar'] and not estado.fora(E, eu): L += _le(E, eu, mid)
        m = _todas(E)[mid]; r = _mo(mid, m)
        if r and sei(m): L.append('Você sabe: ' + ' · '.join({'voz': _fmt(E, m, r['diz']), 'rua': _fmt(E, m, r['rua']), 'mao': _fmt(E, m, r['mao'])}[x] for x in sei(m)))
        if sabe(m) and r: L.append('**Por quê:** ' + _verdade(E, mid, m, caderno.sabe(_p(E, eu), f'seg/{mid}@certo')) + '.')
        elif not sabe(m): L.append(f"Por quê: ? ({len(sei(m))} de 2 pistas; `tramas.py pergunta {mid}`, `rua {mid}`, e o que se vê lá)")
        if _cp(m).get('l') == '?': L += _tela_cp(E, mid)
        if m['estado'] == 'tomada': L += [f'Os fins (`missoes.py fim {mid} LETRA`):'] + (fins(E, mid, eu) if r else [f'  a) {_nome_fim("feito", {})}: {porta.paga_diz(E, m)}'])
        return '\n'.join(L)
    if pos:
        f = getattr(mod('casos'), 'ver', None)
        return f(E, eu, pos[0]) if f else _nao(f'não há nada com o nome "{pos[0]}".')
    L = [f'{k} · {missoes.texto(E, m)} · {len(sei(m))} de 2 pistas' + (' · há uma escolha na mesa' if _cp(m).get('l') == '?' else '') for k, m in _dele(E, eu)] + [f"cena · {T.CENA[c['k']]['nome']}: `tramas.py passo {c['k']} LETRA`" for c in [_oc(E).get('tramas/cena')] if c]
    f = getattr(mod('casos'), 'ver', None); x = f(E, eu) if f else ''
    if x and not x.startswith('Nada aberto'): L.append(x)
    return '\n'.join(L) or 'Nada em aberto além do que está no quadro.'


# ---------- as cenas ----------
def cena(E, k, suj=None, **mais):
    """abre uma das quatro cenas (quem a chama é a área dona do bicho, da coisa ou do mar). As linhas, ou [] se não cabe agora"""
    eu = _eu(E); o = _oc(E); ult = o.get(f'tramas/cenas/{k}')
    if not G.vale(E) or not eu or k not in T.CENA or o.get('tramas/cena') or (ult is not None and _hoje(E) - ult < T.CENA_CADA.get(k, 0)): return []
    if k == 'tres_roubos':
        import gente, alma
        L = [x for x in alma.gente_viva(E, _lugar(E, eu)) if not _crianca(E, x) and (_p(E, x).get('idade') or T.ADULTO) >= 18]; suj = suj or (min(L, key=lambda x: (gente.afeto(E, x, eu)[0], x)) if L else None)
        if not suj: return []
    if k == 'nome_novo': import regiao, alma; s = regiao.saltos(E, _lugar(E, eu)); suj = suj or next((x for x in sorted(alma.gente_viva(E)) if 1 <= s.get(_p(E, x)['lugar'], 99) <= 3 and not _crianca(E, x) and not any(y.get('de') == eu for y in _p(E, x).get('memoria') or [])), None)
    if k == 'nome_novo' and not suj: return []
    r = dict(k=k, dia=_hoje(E), onde=_lugar(E, eu), suj=suj, **mais); _ap(E, [_poe('tramas/cena', r), _poe(f'tramas/cenas/{k}', _hoje(E))], T.CENA[k]['sinal'].replace('{suj}', _nome(E, suj)), tipo='encontro' if 'encontro' in M.EVENTOS else 'missao', quem=(eu,), onde=r['onde']); return _tela_cena(E, r)


def _tela_cena(E, r): x = T.CENA[r['k']]; return [f"**{_mai(x['nome'])}:** {_tx(x['sinal'].replace('{suj}', _nome(E, r.get('suj'))))}."] + [f'  {l}) {t}{_aviso(E, d)}' for l, (t, d) in x['op'].items()] + [f"  (`tramas.py passo {r['k']} LETRA`)"]


def _naufrago(E, pid):
    if pid != _eu(E): return []
    import reinos
    return cena(E, 'naufrago') if reinos.reino_de(E, _p(E, pid)['lugar']) == 'r_mares' and estado.sorte(E, 'tramas|naufrago').random() < T.NAUFRAGO else []


def _reliquia(E, pid):
    """quem chega com o osso a um lugar de santuário: a fila se abre"""
    x = T.CENA['reliquia']['coisa']
    if pid != _eu(E) or not E['lugares'][_p(E, pid)['lugar']].get('santuario') or not any(n and b.partition(':')[0] == x for b, n in (_p(E, pid).get('carga') or {}).items()): return []
    return cena(E, 'reliquia')
def _tres_roubos(E, pid):
    """o ladrão da loja: enquanto a área 3 não chama a cena ela mesma, a chance da tabela, ao chegar a um povoado, uma vez por ano"""
    return cena(E, 'tres_roubos') if pid == _eu(E) and estado.sorte(E, 'tramas|tres_roubos').random() < T.TRES_ROUBOS else []
def _sonho(E):
    """a noite de lua cheia em que se acorda com um nome na boca; pede a vez da fila"""
    import fila; eu = _eu(E)
    if fila.lua(E) != 'cheia' or estado.fora(E, eu) or not _calmo(E) or estado.sorte(E, 'tramas|sonho').random() >= T.SONHO or not fila.vez(E, 'tramas'): return
    if (L := cena(E, 'nome_novo')): _ap_s(E, fila.marca_ef(E, 'tramas', 'nome_novo'), 'o sonho'); _nota(E, '\n'.join(L))
def _cena_passa(E):
    """a cena que ele deixou sem resposta: o mundo responde. Do acusado, vale o silêncio; o resto só passa"""
    r = _oc(E).get('tramas/cena')
    if not r or _hoje(E) - r['dia'] < T.CENA_DIAS.get(r['k'], T.CENA_DIAS['resto']): return
    if r['k'] == 'tres_roubos' and _p(E, r['suj']).get('estado') == 'vivo': passo_cena(E, _eu(E), r['k'], 'c'); _nota(E, f"Ninguém disse nada, e a vila decidiu: foi {_nome(E, r['suj'])}."); return
    _ap_s(E, [_poe('tramas/cena', None)], 'a cena passou')


def passo_cena(E, eu, k, letra):
    r = _oc(E).get('tramas/cena'); x = T.CENA[k]; t, d = x['op'].get(letra) or _nao(f"as letras são {', '.join(x['op'])}."); d = dict(d)
    if not r or r['k'] != k: _nao('essa cena não está na mesa.')
    if (f := _falta_para(E, eu, d)): _nao(f'não dá: {f}.')
    if d.get('devolve') and sum(n for b, n in (_p(E, eu).get('carga') or {}).items() if b.partition(':')[0] == x.get('coisa')) < d['devolve']: _nao('você não tem o bastante para isso.')
    if d.get('procura') and _p(E, r['suj']).get('estado') != 'vivo': _nao(f"{_nome(E, r['suj'])} já não vive.")
    _passa(E, eu, d.get('blocos') or 0, f"{_nome(E, eu)}: {x['nome']}"); m = dict(de=r['suj'] or r['onde'], onde=r['onde'], tipo='cena', alvo=k, trama=dict(m=None, q=r['suj'], v=0)); ef = [_poe('tramas/cena', None)]; ef += efeitos(E, k, eu, d, m, ef)
    if d.get('devolve', 0) > 1: ef += [y for _ in range(d['devolve'] - 1) if (y := _coisa_dele(E, eu, x['coisa']))]
    if (z := d.get('depois')): ef += conta_ef(E, *z, None, None, None, ef)
    _ap(E, ef, f"{_nome(E, eu)}: {t}", quem=(eu,), onde=r['onde']); out = [_mai(t) + (f" ({', '.join(_custo(d))})" if _custo(d) else '') + '.']
    if d.get('peste'):
        import frentes
        f = next((i for i, y in sorted(frentes.ativas(E).items()) if y['molde'] == 'peste'), None)
        if f: frentes.barra(E, f, 'a relíquia voltou ao altar') if d['peste'] < -1 else frentes.recua(E, f, 'a relíquia voltou ao altar'); out.append('A doença recua.')
    if d.get('lei'):
        import reinos
        out += [y for y in reinos.crime(E, eu, d['lei']) or []] if hasattr(reinos, 'crime') else []
    if d.get('procura'): out.append(f"{_nome(E, r['suj'])} vive {estado.em(E, _p(E, r['suj'])['lugar'])}.")
    return '\n'.join(out)


# ---------- o favor: uma missão com motivo certo ----------
def favor(E, pid, paga=None, alvo='erva:0', n=2):
    """nasce, de graça para o quadro, uma missão comum desta pessoa, com motivo e 28 dias; a paga é o bem combinado ({bem, n}) ou a prata dela. O id, ou None"""
    if not G.vale(E) or not _vivo(E, pid) or not _alma(E, pid): return None
    lid = _p(E, pid)['lugar']; k = f"m{((E['mundo'].get('seq') or {}).get('missao') or 0) + 1:04d}"; reg = dict(de=pid, onde=lid, tipo='entrega', alvo=alvo, n=n, paga=0 if isinstance(paga, dict) else int(paga or min(10, _p(E, pid)['moedas'] * T.BOLSA)), prazo=_hoje(E) + 28, frente=None, estado='aberta', quem=None, desde=_hoje(E), cat=0, perto=True, para=_eu(E))
    if isinstance(paga, dict): reg['troca'] = dict(k='materia', bem=paga['bem'], n=paga['n'])
    reg.update(trama(E, reg, certo=True)); import missoes
    if not (reg.get('trama') or {}).get('m'): return None
    _ap(E, [['mundo', 'seq', 'missao', 'soma', 1], ['mundo', 'missoes', k, 'poe', reg]], f"{_nome(E, pid)} cobra um favor em papel: {missoes.texto(E, reg)}", tipo='querer', quem=(pid,), onde=lid); return k


# ---------- O PEDIDO DE CONFIANÇA (classe.py) ----------
def versao(q, m):
    """a versão deste pedido: a escrita nele, ou a dos que já estavam abertos quando a etapa entrou"""
    return m.get('v') or (T.LIDOS.get(q) if m.get('tipo') == 'segredo' and m.get('dia') == T.LIDOS_DIA else None)


def _fechados(E): return {(t, v) for t, v, d in _oc(E).get('tramas/pedidos') or [] if _hoje(E) - d < T.PEDIDO_CADA}


def pedido_proprio(E, q, pid, m, ms):
    """(classe._missoes_abrem) o pedido que não é igual a outro aberto, nem ao que fechou há menos de meio ano: escolhe a versão, e troca o tipo se neste já não há nenhuma"""
    import alma, classe, tabelas_classes as TC
    if not G.viva(E): return m
    ab = {(x.get('tipo'), versao(k, x)) for k, x in ms.items()} | _fechados(E); rs = estado.sorte_fixa(E, f'tramas|pedido|{q}|{_hoje(E)}'); t0 = m['tipo']; i = T.ORDEM.index(t0) if t0 in T.ORDEM else 0
    for t in [t0] + [x for x in T.ORDEM[i + 1:] + T.ORDEM[:i] if x != t0]:
        L = [v for (tp, v) in T.PEDIDOS if tp == t and (tp, v) not in ab]; fr = alma.pedido(E, q, dict(m, tipo=t)); usadas = {x.get('fr') for x in ms.values()}
        if fr and fr not in usadas and (t, 'alma') not in ab: L += ['alma'] * max(1, len(L) // 2)
        if not L: continue
        v = rs.choice(L); m = dict(m, tipo=t, v=v)
        if t != t0: d = TC.MISSAO_TIPOS[t]; m.update(prazo=d['prazo'], dureza=d['dureza'], paga=TC.MISSAO_PAGA[d['dureza']])
        if v == 'alma': m['fr'] = fr; return m
        s = T.PEDIDOS[(t, v)][1]; L = _vizinhos_de(E, q, s == 'magoa') if s else []
        if L: m['sobre'] = rs.choice(L)
        if t in ('entrega', 'visita') and (t != t0 or (E['lugares'].get(m.get('alvo')) or {}).get('tipo') == 'ermo'): m['alvo'] = rs.choice(classe._aonde(E, _p(E, q).get('lugar')))
        return m
    return m


def frase(E, q, m):
    """a frase do pedido, pela versão dele; None: a tabela diz"""
    import alma
    v = versao(q, m); r = T.PEDIDOS.get((m.get('tipo'), v))
    if m.get('v') == 'alma': return m.get('fr')
    if not r or not G.vale(E): return None
    t = alma._g(_p(E, q), r[0])
    if m['tipo'] in ('entrega', 'visita') and m.get('alvo') in E['lugares']: t += f" ({estado.em(E, m['alvo'])})"
    if m['tipo'] == 'caca': t += f" ({m.get('n', 2)} bichos)"
    if m.get('sobre') and m['tipo'] in ('recado', 'vinganca') and _p(E, m['sobre']): t += f" ({_nome(E, m['sobre'])})"
    return t


def dita(E, q, m):
    """(classe._missao_frase) a frase do pedido: a que ele guardou, a da alma, a da versão. '' : a da tabela"""
    if not G.viva(E): return ''
    if m.get('v'): return frase(E, q, m) or ''
    import alma
    fr = alma.pedido(E, q, m); outros = ((_p(E, estado.eu(E)).get('marca') or {}).get('missoes') or {}) if estado.eu(E) else {}
    if fr and any(k != q and x.get('fr') == fr for k, x in outros.items() if isinstance(x, dict)): fr = ''
    return fr or frase(E, q, m) or ''


def guardou(E, m):
    """(classe._missoes_vencem) o segredo guardado até o último dia está cumprido: o pedido com mais catorze dias para voltar a quem pediu, ou None"""
    return dict(m, feito=True, ate=_hoje(E) + T.PEDIDO_VOLTA) if G.viva(E) and m.get('tipo') == 'segredo' and not m.get('quebrou') and not m.get('feito') else None


def _fecha_pedido(E, q, m, ja=()):
    v = versao(q, m); L = next((f[4] for f in reversed(list(ja)) if f[:3] == ['mundo', 'oculto', 'tramas/pedidos']), None) or _oc(E).get('tramas/pedidos') or []
    return [_poe('tramas/pedidos', (L + [[m['tipo'], v, _hoje(E)]])[-T.PEDIDO_GUARDA:])] if v and G.viva(E) else []


def pedido_vencido(E, q, m, ja=()):
    """(classe._missoes_vencem) o pedido que acabou sem volta: a versão dele descansa, e o que foi contado ainda chega a quem confiou"""
    return _fecha_pedido(E, q, m, ja) + ([_poe(f'tramas/solto/{q}', dict(k=m['quebrou'], dia=_hoje(E), t=m['tipo']))] if m.get('quebrou') and G.viva(E) else [])


def fim_pedido(E, q, m, ja=()):
    """(classe.missao_cumpre) o que o pedido deixa: guardou, a paga da alma; contou, quem pediu ainda não sabe; usou, sabe em catorze dias"""
    import alma
    if not G.viva(E): return []
    ef = _fecha_pedido(E, q, m); eu = _eu(E); x = m.get('quebrou')
    if x: return ef + [_poe(f'tramas/solto/{q}', dict(k=x, dia=_hoje(E), t=m['tipo']))]
    if m['tipo'] == 'segredo': ef += _lembra(E, q, eu, 'guardou o que eu lhe confiei até o fim', T.GUARDOU); ef += alma.paga_ef(E, q, list(ja) + ef)
    return ef


def pedido_diz(E, q, m): return f"{_nome(E, q)} ainda acha que você guardou. `tramas.py passo {q} a` conta a verdade antes que outro a conte." if m.get('quebrou') and G.viva(E) else ''


def _abertos(E): eu = _eu(E); return ((_p(E, eu).get('marca') or {}).get('missoes') or {}) if eu else {}


def _no_pedido(E, q, **m): L = _abertos(E); return ['pessoa', _eu(E), 'marca.missoes', 'poe', {**L, q: {**L[q], **m}}]


def _tenta(E, marcadas=False):
    """`marcadas`: só as que o arquivo do Mestre pôs num dia certo (essas não esperam a semana da caixa). A tentação de um pedido: aos 60% do prazo (na visita, na entrega e na caça, quando já se esteve lá); nos que o arquivo do Mestre marcou, no dia dele"""
    import caixa
    hoje = _hoje(E); ag = {k: d for d, w, k in agenda(E, 'tenta')}; eu = _eu(E)
    for q, m in sorted(_abertos(E).items()):
        v = versao(q, m)
        if not v or m.get('tenta') or not _vivo(E, q) or m.get('quebrou'): continue
        if q in ag: na_hora = ag[q] <= hoje <= m['ate']
        elif marcadas: continue
        elif m['tipo'] in ('visita', 'entrega', 'caca'): na_hora = bool(m.get('feito'))
        else: na_hora = hoje >= m['dia'] + T.TENTA_EM * (m['ate'] - m['dia']) and hoje <= m['ate']
        if not na_hora: continue
        import alma
        r = T.PEDIDOS.get((m['tipo'], v)); t = alma._g(_p(E, q), (_sm().get('TENTA') or {}).get(q) if q in ag else r[2] if r else T.TENTA_ALMA); u = T.USA.get((m['tipo'], v)); lid = _lugar(E, eu); o = lambda l: [_poe(f'tramas/resp/{q}', dict(k='tenta', q=q, l=l, dia=hoje))]
        op = dict(a='calar', b='contar'); n = _prata_de(E, lid, u['prata']) if u and u.get('prata') else 0
        if u and (n or not u.get('prata')): op['c'] = 'usar o que sabe' + (f': {n} de prata' if n else f": {u['mat'][1]} de {estado.nome_bem(u['mat'][0])}" if u.get('mat') else ': a rua fica do seu lado')
        fz = {l: o(l) for l in op}
        if n and 'c' in op: fz['c'] += [['estoque', lid, 'prata', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]]
        x = caixa.nova(E, q, f'que você guarde o que prometeu, e {t}', hoje + T.TENTA_PRAZO, op, fz, 'a', motivo='quem pediu não está aqui para ouvir', mais=[_no_pedido(E, q, tenta=hoje), _ritmo(E, 'caixa')]); return bool(x)
    return False


def _l_tenta(E, r):
    q, l = r['q'], r['l']; eu = _eu(E); m = _abertos(E).get(q)
    if l == 'a' or not m or not eu: return
    ef = [_no_pedido(E, q, quebrou='contou' if l == 'b' else 'usou')]; u = T.USA.get((m['tipo'], versao(q, m))) or {}
    if l == 'c' and u.get('mat'): b, n = u['mat']; lid = _lugar(E, eu); n = min(n, int(E['lugares'][lid]['estoque'].get(b, 0))); ef += [['estoque', lid, b, 'soma', -n], ['pessoa', eu, 'carga.' + b, 'soma', n]] if n else []
    if l == 'c' and u.get('rua'): ef += [f for k in _rua(E, _lugar(E, eu), (q, eu), estado.sorte(E, f'tramas|usou|{q}')) for f in _lembra(E, k, eu, 'disse o que todo mundo queria saber', u['rua'])]
    _ap(E, ef, f"{_nome(E, eu)} não guardou o que {_nome(E, q)} confiou", quem=(eu,))


def _solto(E):
    """quem foi traído ainda acha que não foi: uma vez em três, por semana, alguém conta; quem usou, em catorze dias"""
    import alma
    for c in sorted(x for x in _oc(E) if x.startswith('tramas/solto/')):
        r = _oc(E)[c]; q = c.rsplit('/', 1)[1]; n = _hoje(E) - r['dia']
        if not _vivo(E, q) or not _eu(E): _ap_s(E, [_poe(c, None)], 'ninguém mais para saber'); continue
        if (n >= T.USOU_DIAS) if r['k'] == 'usou' else (n > 0 and n % 7 == 0 and estado.sorte(E, f'tramas|solto|{q}').random() < T.SOLTO):
            ef = [_poe(c, None)] + (alma.farpa_ef(E, q, 'segredo_solto', 4) or _lembra(E, q, _eu(E), 'espalhou o que eu contei', -4)); _ap(E, ef, f"{_nome(E, q)} fica sabendo que {_nome(E, _eu(E))} não guardou o que lhe confiou", tipo='laco')


def _confessa(E, eu, q):
    import alma
    r = _oc(E).get(f'tramas/solto/{q}') or _nao(f'não há nada entre você e {_nome(E, q)} que precise ser dito.')
    if estado.onde(E, q) != _aqui(E, eu): _nao(f"{_nome(E, q)} está {estado.em(E, estado.onde(E, q))}.")
    _ap(E, [_poe(f'tramas/solto/{q}', None)] + (alma.farpa_ef(E, q, 'palavra', 3) or _lembra(E, q, eu, 'não guardou, e veio dizer', -3)), f"{_nome(E, eu)} diz a {_nome(E, q)} que não guardou", tipo='fala', quem=(eu, q), onde=_p(E, eu)['lugar']); return f'{_nome(E, q)} ouve até o fim, e não grita. Dói menos do que ouvir de outro.'


# ---------- a virada ----------
def _ritmo(E, *k, **x): return _poe('tramas/ritmo', {**(_oc(E).get('tramas/ritmo') or {}), **{y: _hoje(E) for y in k}, **x})
def _calmo(E):
    """é hora de o mundo cobrar alguma coisa? Não, com cinco perguntas abertas, cinco pedidos na caixa, luta aberta ou o personagem caído"""
    import caixa, diretor
    eu = _eu(E); return bool(eu) and len((E.get('turno') or {}).get('perguntas') or []) < 5 and len(caixa.abertos(E)) < 5 and not diretor.caiu(E, eu) and not estado.luta_aberta(E)
def _semana(E, k='caixa'): return _hoje(E) - ((_oc(E).get('tramas/ritmo') or {}).get(k) or -99) >= 7


def _pergunta_conta(E, de, pede, op, fz, padrao, motivo, prazo=7):
    """uma conta que pede resposta: a letra se cumpre na virada, com o mundo daquele dia"""
    import caixa
    return caixa.nova(E, de, pede, _hoje(E) + prazo, op, fz, padrao, motivo=motivo, mais=[_ritmo(E, 'caixa', 'conta', 'dia')])


def _cobra(E, chave, r):
    """uma conta que chegou: (os efeitos, o texto da notícia do turno) ou ('caixa', ...) já posta. A que não tem mais a quem chegar, some"""
    import alma
    eu = _eu(E); k = r['k']; de, q = r.get('de'), r.get('q'); rs = estado.sorte(E, 'tramas|' + chave); lid = r['onde'] if r.get('onde') in E['lugares'] else _lugar(E, eu); ld = _lugar(E, eu); nd, nq = _nome(E, de, 'quem pediu'), _nome(E, q, 'alguém'); apaga = [_poe(chave, None)]; n0 = _p(E, eu)['moedas']
    letra = lambda l, **x: [_poe(f'tramas/resp/{chave.rsplit("/", 1)[1]}', dict(k=k, l=l, de=de, q=q, onde=lid, dia=_hoje(E), **x))]
    rua = lambda v, t: [f for x in _rua(E, lid, (de, q, eu), rs) for f in _lembra(E, x, eu, t, v)]
    cx = lambda *a, **b: (_ap_s(E, apaga, 'uma conta chega') if _pergunta_conta(E, *a, **b) else None)
    if k == 'lingua':
        if not _vivo(E, de): return apaga, None
        if rs.random() < .5: return apaga + rua(-1, 'anda sabendo da vida dos outros') + _lembra(E, de, eu, 'disse que você sabia, antes que você dissesse', -1), f'{nd} contou primeiro, a seu favor, o que você sabia'
        x = min(T.LINGUA_PEDE, _p(E, de)['moedas']); return cx(de, 'que você diga o que vai fazer com o que sabe', dict(a='jura que não diz a ninguém', b=f'pede mais {x} de prata para calar'), dict(a=letra('a'), b=letra('b')), 'a', 'quem sabe pesa')
    if k == 'vinga':
        import missoes
        m = next((i for i, y in sorted(_todas(E).items()) if y['estado'] == 'aberta' and y.get('para') == eu and y['onde'] == lid), None)
        return apaga + ([_mis(m, 'estado', 'venceu')] if m else rua(-1, 'ouvi dizer que não se pode confiar nele')), f"uma encomenda {estado.em(E, lid)} foi parar na mão de outro, e {nd if _vivo(E, de) else 'alguém'} não pediu desculpa"
    if k == 'descoberto':
        w = q if _vivo(E, q) else de
        if not _vivo(E, w): return apaga, None
        return cx(w, 'que você explique a peça que lhe entregou', dict(a=f'assume, e refaz com matéria boa ({T.DESCOBERTO_METAL} de metal)', b='nega'), dict(a=letra('a', w=w) + [['pessoa', eu, 'carga.metal:0', 'soma', -T.DESCOBERTO_METAL]], b=letra('b', w=w)), 'b', 'viraram a peça na luz')
    if k == 'procura':
        ch = _mente(E, eu); return cx(lid, 'que você diga onde está o que levou' if q or de else 'que você diga se viu alguém passar', dict(a='diz, e entrega', b=f'mente ({ch:.0%} de acreditarem)', c=f'paga {T.PROCURA_PAGA} de prata para não perguntarem mais'),
                                      dict(a=letra('a', mid=r.get('mid')), b=letra('b', ch=ch), c=letra('c') + [['pessoa', eu, 'moedas', 'soma', -T.PROCURA_PAGA], ['estoque', ld, 'prata', 'soma', T.PROCURA_PAGA]]), 'a', 'um homem de fora faz a mesma pergunta em cada porta')
    if k == 'culpa':
        if not _vivo(E, q): return apaga + rua(-1, 'levou a coisa, e nem quis saber para onde'), f"{estado.em(E, lid)[:1].upper() + estado.em(E, lid)[1:]}, sabe-se agora quem levou aquilo, e no que deu"
        return cx(q, 'que você ouça o que aconteceu depois', dict(a='ouve até o fim', b='oferece um conserto na bigorna (1 de metal)', c='fecha a porta'), dict(a=letra('a'), b=letra('b') + [['pessoa', eu, 'carga.metal:0', 'soma', -1]], c=letra('c')), 'c', 'descobriu quem levou')
    if k == 'volta': return _volta(E, r, rs, lid, eu, apaga)
    if k == 'gratidao':
        if estado.fora(E, eu): return None
        L = [b for b in ('metal:0', 'couro:0', 'madeira:0', 'erva:0') if E['lugares'][ld]['estoque'].get(b, 0) >= 12]; n = rs.randint(2, 4)
        if L: b = rs.choice(L); return apaga + [['estoque', ld, b, 'soma', -n], ['pessoa', eu, 'carga.' + b, 'soma', n]], f'à porta, sem bilhete, {n} de {estado.nome_bem(b)}'
        L = _rua(E, ld, (de, q, eu), rs)[:1]; return apaga + [f for x in L for f in _lembra(E, x, eu, 'me falaram bem dele, e sem ele pedir', 2)], (f'{_nome(E, L[0])} cumprimenta você pelo nome, e diz de quem o ouviu' if L else None)
    if k == 'fiador':
        cr = q if _vivo(E, q) else lid; pg = lambda n: [['pessoa', eu, 'moedas', 'soma', -n], ['pessoa', cr, 'moedas', 'soma', n] if cr in E['gente'] else ['estoque', cr, 'prata', 'soma', n]]
        return cx(cr, f'{T.FIADOR_PAGA} de prata: a folha de baixo tem a sua marca', dict(a=f'paga os {T.FIADOR_PAGA}', b=f'paga {T.FIADOR_PAGA // 2}, e diz quem o enganou', c='não paga'), dict(a=letra('a') + pg(T.FIADOR_PAGA), b=letra('b') + pg(T.FIADOR_PAGA // 2), c=letra('c')), 'c', 'a marca é sua, e isso se prova')
    if k == 'despejo': return cx(lid, 'um teto por 7 noites para três famílias com os móveis na estrada', dict(a=f'dá o teto ({T.TETO_COMIDA} de comida)', b='diz que não há lugar'), dict(a=letra('a') + [['pessoa', eu, 'carga.comida', 'soma', -T.TETO_COMIDA], ['estoque', ld, 'comida', 'soma', T.TETO_COMIDA]], b=letra('b')), 'b', 'alguém disse o seu nome a elas')
    return apaga, None


def _mente(E, pid): import tabelas as TB; a = _p(E, pid)['atributos']; return max(.25, min(.8, .5 + .04 * TB.bonus(a.get('Astúcia', a.get('Vontade', 50)))))


def _volta(E, r, rs, lid, eu, apaga):
    """quem ele deixou ir: duas em três, bem; a cláusula `vivo` e a coleira tiram o terço ruim"""
    bom = r.get('bom') or rs.random() < 2 / 3; est = E['lugares'][lid]['estoque']; ld = _lugar(E, eu); quem_ = _nome(E, r.get('q'), 'quem você deixou ir') if not r.get('bicho') else f"{(estado.especie(r['bicho']) or {}).get('nome', 'o bicho')} que você deixou ir"
    if bom:
        n = min(2, int(E['lugares'][ld]['estoque'].get('couro:0', 0)))
        if r.get('bicho') or rs.random() < .5: return apaga + [_poe('tramas/aviso', dict(ate=_hoje(E) + 28, de=quem_))], f'{quem_[:1].upper() + quem_[1:]} foi visto na estrada, e parou onde você costuma passar: ali, por um mês, alguma coisa vigia por você'
        return apaga + ([['estoque', ld, 'couro:0', 'soma', -n], ['pessoa', eu, 'carga.couro:0', 'soma', n]] if n else []), f'{quem_} deixou {n} de couro à porta, e não ficou para o agradecimento' if n else f'{quem_} mandou dizer que está bem'
    c = min(5, int(est.get('comida', 0))); return apaga + ([['estoque', lid, 'comida', 'soma', -c]] if c else []) + [f for x in _rua(E, lid, (eu,), rs) for f in _lembra(E, x, eu, 'deixou ir o que não devia', -1)], f"{quem_[:1].upper() + quem_[1:]} voltou com fome {estado.em(E, lid)}: faltam {c} de comida, e lembram de quem o deixou ir"


@G.em('viagem.encontro', ordem=70)
def _avisado(enc, E, pid, v):
    """quem ele poupou avisa do perigo: um encontro da estrada não acontece, uma vez"""
    a = _oc(E).get('tramas/aviso')
    if not enc or not a or pid != _eu(E) or a['ate'] < _hoje(E) or enc.get('desafeto') or not G.vale(E): return None
    _ap(E, [_poe('tramas/aviso', None)], f"um sinal na estrada, deixado por {a['de']}: {_nome(E, pid)} espera, e o perigo passa", tipo='viagem', quem=(pid,)); return False


def _l_conta(E, r):
    """a letra de uma conta, cumprida na virada"""
    import alma, lacos_var
    eu = _eu(E); k, l = r['k'], r['l']; de, q = r.get('de'), r.get('q'); lid = r['onde']; rs = estado.sorte(E, f'tramas|letra|{k}|{de}|{q}'); ef = []; t = ''
    rua = lambda v, x: [f for y in _rua(E, lid, (de, q, eu), rs) for f in _lembra(E, y, eu, x, v)]
    if k == 'lingua':
        if l == 'a': ef = _lembra(E, de, eu, 'sabe, e jurou que não diz', 1); t = f'{_nome(E, de)} acredita, por enquanto'
        elif _vivo(E, de): n = min(T.LINGUA_PEDE, _p(E, de)['moedas']); ef = ([['pessoa', de, 'moedas', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]] if n else []) + (alma.farpa_ef(E, de, 'vergonha', 3) or _lembra(E, de, eu, 'cobrou pelo silêncio', -3)); t = f'{_nome(E, de)} paga {n} de prata, e não olha para você'
    if k == 'descoberto':
        w = r.get('w')
        if l == 'a': ef = _lembra(E, w, eu, 'errou comigo, e refez', 1); t = f'{_nome(E, w)} fica com a peça boa'
        else: ef = (alma.farpa_ef(E, w, 'mentira', 3) or _lembra(E, w, eu, 'me deu coisa falsa', -3)) + rua(-2, 'deu peça falsa e negou'); t = f'{_nome(E, w)} põe a peça falsa na mesa da taverna, à vista de todos'
    if k == 'procura':
        m = _todas(E).get(r.get('mid')) or {}
        if l == 'b' and rs.random() >= r['ch']: l = 'a'; t = 'Não acreditaram. '
        if l == 'a':
            boca = next((c for c, x in _oc(E).items() if c.startswith('tramas/boca/') and x.get('mid') == r.get('mid')), None)
            if boca: z = boca.rsplit('/', 1)[1]; v = _oc(E)[boca].get('veio'); ef = [_poe(boca, None)] + ([['pessoa', z, 'lugar', 'poe', v]] if _vivo(E, z) and v in E['lugares'] and not estado.fora(E, z) else []) + (_lembra(E, z, eu, 'me entregou a quem perguntou', -4) if _vivo(E, z) else [])
            else: n = _prata_de(E, lid, (m.get('paga') or 6) // 2) if m.get('coisa') == eu and not t else 0; ef = ([['estoque', lid, 'prata', 'soma', -n], ['pessoa', eu, 'moedas', 'soma', n]] if n else []) + _lembra(E, q, eu, 'disse onde eu estava', -2)
            t += 'O homem de fora leva o que procurava' + (', e deixa a recompensa' if any(f[0] == 'estoque' for f in ef) else '')
        else: t = 'O homem de fora agradece, e vai perguntar noutra porta'
    if k == 'culpa' and _vivo(E, q): ef = _lembra(E, q, eu, *(('foi quem levou, mas ouviu até o fim', -1) if l == 'a' else ('foi quem levou, e consertou o que dava', 1) if l == 'b' else ('foi quem levou, e fechou a porta', -3))); t = f'{_nome(E, q)} ' + dict(a='fala até acabar, e vai embora mais leve', b='leva o conserto debaixo do braço', c='fica um bom tempo diante da porta')[l]
    if k == 'fiador':
        if l == 'b': ef = _lembra(E, de, eu, 'disse o meu nome ao credor', -2)
        if l == 'c':
            f = getattr(mod('quedas'), 'no_ef', None); ef = f(E, eu, 'assinada', q, T.FIADOR_PAGA, 28)[0] if f and _vivo(E, q) else []; ef = ef or rua(-1, 'pôs a marca e não pagou') + _lembra(E, q, eu, 'pôs a marca e não pagou', -3)
        t = dict(a='a folha de baixo queima na vela', b='o credor dobra a folha, e muda de rua', c='o credor guarda a folha com cuidado demais')[l]
    if k == 'despejo': ef = rua(2, 'deu teto a quem estava na estrada') if l == 'a' else rua(-1, 'deixou famílias na estrada'); t = 'três famílias dormem sob teto' if l == 'a' else 'os móveis seguem pela estrada'
    _ap(E, ef or [_poe('tramas/resp/feita', None)], _mai(t) + '.', tipo='laco', quem=(eu,)); _nota(E, t)


def _nota(E, t):
    n = (E.get('turno') or {}).get('notas')
    if t and isinstance(n, list): n.append(_mai(t) + '.')


def _letras(E):
    for c in sorted(x for x in _oc(E) if x.startswith('tramas/resp/')):
        r = _oc(E)[c]
        if not isinstance(r, dict): continue
        _ap_s(E, [_poe(c, None)], 'a resposta se cumpre')
        if not _eu(E): continue
        try: (_l_tenta if r['k'] == 'tenta' else _l_conta)(E, r)
        except SystemExit: pass                             # o que já não cabe não acontece


def _bocas(E):
    """quem foi morar com ele: 1 de comida por dia (da carga; senão, 1 de prata na praça); sem uma coisa nem outra, vai embora"""
    eu = _eu(E)
    for c in sorted(x for x in _oc(E) if x.startswith('tramas/boca/')):
        r = _oc(E)[c]; z = c.rsplit('/', 1)[1]; nome = _nome(E, z, 'quem você trouxe'); lid = _p(E, eu).get('lugar') if eu else None
        if not eu or (z in E['gente'] and not _vivo(E, z)): _ap_s(E, [_poe(c, None)], 'a boca a mais já não come'); continue
        if _hoje(E) > r['ate']:
            import gente
            fica = z in E['gente'] and gente.opiniao(E, z, eu)[0] >= 4; ef = [_poe(c, None)] + conta_ef(E, 'gratidao', 14, .5, r.get('mid'), None, z if z in E['gente'] else None) + ([] if fica or z not in E['gente'] or r.get('veio') not in E['lugares'] else [['pessoa', z, 'lugar', 'poe', r['veio']]])
            _ap(E, ef, f"{nome} já se sustenta{', e fica por aqui' if fica else ', e segue o seu caminho'}", tipo='laco', quem=(eu, z)); _nota(E, f"{nome} já se sustenta{', e fica' if fica else ', e parte'}"); continue
        p = _p(E, eu)
        if (p.get('carga') or {}).get('comida', 0) >= 1: ef = [['pessoa', eu, 'carga.comida', 'soma', -1]]
        elif p['moedas'] >= 1 and E['lugares'][lid]['estoque'].get('comida', 0) >= 1: ef = [['pessoa', eu, 'moedas', 'soma', -1], ['estoque', lid, 'prata', 'soma', 1], ['estoque', lid, 'comida', 'soma', -1]]
        else: ef = [_poe(c, None)] + _lembra(E, z, eu, 'me levou, e não tinha o que me dar', -2) + ([['pessoa', z, 'lugar', 'poe', r['veio']]] if z in E['gente'] and r.get('veio') in E['lugares'] else []); _nota(E, f'{nome} foi embora: não havia o que comer')
        _ap(E, ef, f'{nome} come da casa', tipo='laco', quem=(eu,))


def noite(m):
    """o dia em que anda o que alguém escondeu: a primeira lua a dez dias ou mais do papel, e dentro do prazo; senão, o último dia"""
    import fila
    return next((d for d in range(m['desde'] + 10, m['prazo'] + 1) if fila.lua(d)), m['prazo'])


def _noites(E):
    for mid, m in sorted(_todas(E).items()):
        if (m.get('trama') or {}).get('m') == 'hora_escondida' and m['estado'] in ('aberta', 'tomada') and not m.get('noite') and _hoje(E) >= noite(m):
            _ap_s(E, [_mis(mid, 'noite', _hoje(E))], 'a noite certa'); _frente(E, m, 1, 'era a noite certa')


def _reescreve(E):
    """a missão com história que ninguém pegou, na metade do prazo: a paga sobe um quarto, e o papel novo traz uma frase riscada. Pede a vez da fila"""
    import fila, noticias, porta
    if _hoje(E) < _livre_em(E): return
    for mid, m in sorted(_todas(E).items(), key=lambda x: (x[1]['prazo'], x[0])):
        if m['estado'] != 'aberta' or not (m.get('trama') or {}).get('m') or m.get('rx') or _hoje(E) * 2 < m['desde'] + m['prazo'] or not _perto_dele(E, m['onde']): continue
        if not fila.vez(E, 'tramas'): _ap_s(E, fila.espera_ef(E, 'tramas'), 'a vez das tramas'); return
        n = max(m['paga'], min(math.ceil(m['paga'] * (1 + T.REESCRITO)), int(_bolsa(E, quem(m)) * T.BOLSA) if quem(m) == m['de'] else m['paga'])); ef = [_mis(mid, 'rx', _hoje(E)), _mis(mid, 'paga', n)] + fila.marca_ef(E, 'tramas', 'reescrito/' + mid); r = _mo(mid, m)
        ef += noticias.nova(E, m['onde'], f"{_nome(E, quem(m))} arrancou o papel do quadro {estado.de(E, m['onde'])} e pôs outro" + (f', por {n} de prata' if n > m['paga'] else '') + ', com uma frase riscada', 1, ('missão',), ja=ef)
        _ap(E, ef, f'o papel da missão {mid} é reescrito', tipo='querer', quem=(quem(m),), onde=m['onde']); return


def _livre_em(E): return next((d for d, w, k in agenda(E, 'livre')), (_oc(E).get('entrada/tramas') or 0) + T.LIVRE_DIAS)


def _anota(E):
    """o motivo das que nasceram fica anotado: o quadro esquece as velhas"""
    u = _oc(E).get('tramas/ult') or {}; n = _ult(E)
    if n != u: _ap_s(E, [_poe('tramas/ult', n)], 'o que já se pediu')


def agenda(E, tipo=None):
    """[(dia, tipo, chave)] do arquivo do Mestre, neste mundo. Entrada mais tarde, tudo desliza junto, menos as datas que são do save"""
    import alma
    A = _sm().get('AGENDA') or {}; d0 = _oc(E).get('entrada/tramas')
    if not A or d0 is None or not alma._do_save(E): return []
    base = min(A); fixo = _sm().get('AGENDA_FIXA') or (); return [(d if d in fixo else d + max(0, d0 - base), w, k) for d, (w, k, *_) in sorted(A.items()) if tipo in (None, w) and not (d in fixo and d < d0)]


def _janela(E):
    """a oficina atrasada a catorze dias de se perder: uma frase, uma vez"""
    m = _p(E, _eu(E)).get('marca') or {}; a = m.get('oficina_paga'); d = next((d for d, _, _ in agenda(E, 'janela')), None)
    if d is None or _hoje(E) < d or not m.get('oficina_propria') or not isinstance(a, int) or _oc(E).get('tramas/janela') or not 0 <= a + __import__('oficina_propria').PERDE - _hoje(E) <= 14: return
    _ap_s(E, [_poe('tramas/janela', _hoje(E))], 'a janela da oficina'); _nota(E, _sm().get('JANELA'))


def _gente_nova(E):
    """as pessoas que o arquivo do Mestre faz chegar, uma por vez da fila, sem prata"""
    import fila, pessoas, talento, alma
    for d, _, k in agenda(E, 'gente'):
        r = (_sm().get('GENTE_NOVA') or {}).get(k); dt = (_p(E, k).get('marca') or {}).get('detido')
        if r and r.get('dias') and isinstance(dt, dict) and _vivo(E, k) and dt.get('ate', 0) < _hoje(E): _ap_s(E, [['pessoa', k, 'marca.detido', 'poe', None]], f"{r['nome']} sai da cela")
        if not r or _hoje(E) < d or k in (_oc(E).get('tramas/chegou') or []): continue
        lid = r['lugar'] if r['lugar'] in E['lugares'] else next((x for x, l in E['lugares'].items() if l.get('tipo') == r['lugar']), None)
        if k in E['gente'] or not lid: _ap_s(E, [_poe('tramas/chegou', (_oc(E).get('tramas/chegou') or []) + [k])], 'já não cabe'); continue
        if not fila.vez(E, 'tramas'): _ap_s(E, fila.espera_ef(E, 'tramas'), 'a vez das tramas'); return
        reg = talento.nasce(E, k, dict(nome=r['nome'], nivel=r['nivel'], atributos=pessoas.padrao(r['nome'], r['nivel'])['atributos'], lugar=lid, papel=r['papel'], povo='humano', moedas=0, idade=r['idade'], sobre=r['sobre'])); reg['marca'] = {**(reg.get('marca') or {}), **{x: ({**y, 'onde': lid, 'desde': _hoje(E), 'ate': _hoje(E) + r.get('dias', 28)} if x == 'detido' else y) for x, y in r['marca'].items()}}
        estado.aplica(E, 'mestre', [['pessoa', 'nasce', k, reg], _poe('tramas/chegou', (_oc(E).get('tramas/chegou') or []) + [k])] + fila.marca_ef(E, 'tramas', 'gente/' + k), onde=lid, texto='(segredo do Mestre) alguém chega'); return


def virada(E):
    """uma vez por dia. O que abre coisa nova pede a vez (os casos primeiro, depois esta parte, depois as quedas do mundo); o que é consequência, não: uma por dia, e um pedido na caixa por semana"""
    if not G.vale(E): return
    _letras(E); _anota(E); _noites(E)
    if _eu(E): _bocas(E); _solto(E); _cena_passa(E); _apostas(E)
    x = getattr(mod('casos'), 'virada', None)
    if x: x(E)
    if _eu(E):
        import diretor
        if not diretor.caiu(E, _eu(E)) and not estado.luta_aberta(E): _gente_nova(E); _reescreve(E); _janela(E); _sonho(E)
    x = getattr(mod('quedas'), 'virada', None)
    if x: x(E)
    if _calmo(E) and (_oc(E).get('tramas/ritmo') or {}).get('dia') != _hoje(E): _consequencia(E)
    for c in [c for c, x in _oc(E).items() if c.startswith('tramas/caro/') and x and x['ate'] < _hoje(E)]: _ap_s(E, [_poe(c, None)], 'o preço volta')


PEDE = ('lingua', 'descoberto', 'procura', 'culpa', 'fiador', 'despejo')      # as contas que podem vir pela caixa


def _consequencia(E):
    if _semana(E, 'conta'):
        for c, r in sorted(_contas(E).items(), key=lambda x: (x[1]['dia'], x[0])):
            if r['dia'] > _hoje(E) or (r['k'] in PEDE and not _semana(E)): continue
            x = _cobra(E, c, r)
            if isinstance(x, tuple): ef, t = x; _ap(E, ef + [_ritmo(E, 'conta', 'dia')], _mai(t) + '.' if t else '(segredo do Mestre) uma conta que não achou ninguém', tipo='laco' if t else 'mestre', quem=(_eu(E),), onde=_lugar(E, _eu(E))); _nota(E, t); return
            if c not in _oc(E) or _oc(E)[c] is None: return
    _tenta(E, marcadas=not _semana(E))


# ---------- a morte, a tela, o Mestre ----------
@G.em('morte', ordem=60)
def _morreu(E, pid):
    """a missão aberta de quem morreu sai do quadro como antes; o que ele não chegou a saber, já não saberá"""
    if not G.vale(E): return []
    ef = [_poe(c, None) for c in (f'tramas/solto/{pid}', f'tramas/boca/{pid}') if c in _oc(E)]; _ap_s(E, ef, 'o que acaba com quem morreu'); return []


@G.em('gente.ver', ordem=60)
def _da_pessoa(E, pid):
    L = [k for k, m in sorted(_todas(E).items()) if m['estado'] in ('aberta', 'tomada') and (m.get('trama') or {}).get('m') and quem(m) == pid]; return [_do_mestre(E, k) for k in L[:2]]


def _do_mestre(E, mid):
    m = _todas(E)[mid]; r = _mo(mid, m); t = m['trama']; return f"{mid} ({r['nome']}): {_verdade(E, mid, m, True)}. Quem mais quer: {_fmt(E, m, r['quer'])}. Se ninguém pegar: {_fmt(E, m, r['vence'])}." + (f" No meio: {_nome(E, t['q'])}." if t.get('q') else '') + (f" Complica: {T.COMPLICA[t['c']]['nome']}." if t.get('c') else '')


def c_mestre(E, eu, pos, op):
    if pos[:1] == ['cena'] and eu: return '\n'.join(cena(E, *pos[1:2])) or 'essa cena não cabe agora.' if pos[1:] and pos[1] in T.CENA else _nao('as cenas são: ' + ', '.join(T.CENA) + '.')
    if pos[:1] == ['favor']: k = favor(E, pos[1]) if pos[1:] and pos[1] in E['gente'] else None; return f'SÓ O MESTRE. {_do_mestre(E, k)}' if k else _nao('uso: mestre favor PESSOA (viva, com alma, e um motivo que caiba).')
    if pos and pos[0] in _todas(E): return 'SÓ O MESTRE. ' + _do_mestre(E, pos[0]) if (_todas(E)[pos[0]].get('trama') or {}).get('m') else f'{pos[0]} é o que diz ser.'
    if pos:
        f = getattr(mod('casos'), 'mestre', None)
        return f(E, pos[0]) if f else _nao(f'não há "{pos[0]}".')
    L = [_do_mestre(E, k) for k, m in sorted(_todas(E).items()) if m['estado'] in ('aberta', 'tomada') and (m.get('trama') or {}).get('m') and (_perto_dele(E, m['onde']) or m.get('quem') == _eu(E))]
    L += [f"conta, Dia {r['dia']}: {T.CONTAS[r['k']]['t']}" + (f" (missão {r['mid']})" if r.get('mid') else '') for _, r in sorted(_contas(E).items(), key=lambda x: x[1]['dia'])]
    f = getattr(mod('casos'), 'mestre', None); L += [y for y in f(E).split('\n') if y != 'SÓ O MESTRE'] if f else []
    return 'SÓ O MESTRE\n' + ('\n'.join(L) or 'nada correndo.')


def _corta(t, n):
    while len(t.encode()) > n: t = t[:-2].rsplit(' ', 1)[0] + '…'
    return t


def _linha(E):
    """as missões tomadas que têm escolha na mesa ou pista por achar"""
    L = [f'{k}: ' + (f'escolha na mesa (`tramas.py passo {k}`)' if _cp(m).get('l') == '?' else f'{min(2, len(sei(m)))} de 2 pistas') for k, m in _dele(E, _eu(E)) if _cp(m).get('l') == '?' or m['trama'].get('m')] if _eu(E) else []
    return _corta(' · '.join(L), T.PARTE_BYTES['missoes']) if L else ''


def mesa(E):
    """uma linha de cada parte, 250 bytes ao todo: a queda, o caso, a missão, nesta ordem de quem fica"""
    if not G.vale(E): return []
    out = []; sobra = T.MESA_BYTES
    for n in ('quedas', 'casos'):
        f = getattr(mod(n), 'mesa', None); L = (f(E) if f else None) or []
        if L: x = _corta((L if isinstance(L, str) else ' · '.join(L)), T.PARTE_BYTES[n]); out.append(x); sobra -= len(x.encode()) + 1
    x = _linha(E); return out + ([x] if x and len(x.encode()) <= sobra else [])


def _das_partes(E, f): return [y for x in _deles(f, E) if x for y in ([x] if isinstance(x, str) else x)]
def voce(E): return _das_partes(E, 'voce') if G.vale(E) else []
def so_mestre(E): return _das_partes(E, 'so_mestre') if G.vale(E) else []      # as missões saem por `gente.py ver` e por `tramas.py mestre`: zero bytes na MESA
def retomar(E): return _das_partes(E, 'retomar') if G.vale(E) else []


# ---------- a entrada ----------
def _missoes_da_entrada(E):
    """as missões já abertas que ganham motivo: só no mundo em que nasceram, e só as que seguem abertas, com a gente viva"""
    import alma
    if not alma._do_save(E): return []
    ef = []
    for mid, (k, c, q, v) in (_sm().get('ENTRADA') or {}).items():
        m = _todas(E).get(mid) or {}
        if m.get('estado') != 'aberta' or not _vivo(E, quem(m)) or (q and not _vivo(E, q)) or m.get('trama'): continue
        ef.append(_mis(mid, 'trama', dict(m=k, c=c, q=q, v=v, p=1)))
    return ef


def efeitos_entrada(E):
    """um evento do Mestre: o ritmo, os pedidos fechados, o motivo das missões que já estavam abertas; e o que as outras duas partes trazem. Sem prata, sem tocar na ficha do personagem"""
    ef = [_poe('tramas/ritmo', {}), _poe('tramas/pedidos', []), _poe('tramas/ult', {})] + _missoes_da_entrada(E); L = [('mestre', ef, '(segredo do Mestre) por que cada papel foi posto', None)]
    for x in _deles('efeitos_entrada', E): L += list(x or [])
    return L


# ---------- a linha de comando ----------
def c_passo(E, eu, pos, op):
    if len(pos) != 2: _nao('uso: passo MISSÃO|CENA|PESSOA LETRA.')
    k, l = pos; so = 'conta' in op.get('_', ())
    if k in T.CENA: return passo_cena(E, eu, k, l)
    if k in E['gente'] and l == 'a': return _confessa(E, eu, k)
    return passo(E, eu, k, l, so)


COMANDOS = dict(ver=c_ver, pergunta=c_pergunta, rua=c_rua, clausula=c_clausula, passo=c_passo, mestre=c_mestre)
SO_LEEM = ('mestre',)


def comando(E, a):
    """um comando qualquer da área: o texto (sys.exit no erro, sem mudar nada)"""
    import sombra
    if not a: return __doc__.strip()
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade. Nada mudou.')
    k = a[0]; eu = _eu(E); f = COMANDOS.get(k)
    if not f and k in tuple(getattr(mod('quedas'), 'COMANDOS', ())) + tuple(getattr(mod('quedas'), 'DO_MESTRE', ())): return mod('quedas').comando(E, a)
    if not f and k in getattr(mod('casos'), 'COMANDOS', {}):
        if not eu: sys.exit('não há personagem vivo. Nada mudou.')
        op = {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a[1:] if re.match(r'^[a-z_]+=', x)}; pos = sombra.palavras('tramas', [k] + [x for x in a[1:] if not re.match(r'^[a-z_]+=', x)], op)[1:]
        return mod('casos').COMANDOS[k][0](E, eu, pos + [f'{x}={y}' for x, y in op.items()])
    if not f: _nao(f'não entendi "{k}": `tramas.py` sozinho mostra os comandos.')
    op = {x.split('=', 1)[0]: x.split('=', 1)[1] for x in a[1:] if re.match(r'^[a-z_]+=', x)}; pos = sombra.palavras('tramas', [k] + [x for x in a[1:] if not re.match(r'^[a-z_]+=', x)], op)[1:]
    if not eu and k not in SO_LEEM: sys.exit('não há personagem vivo. Nada mudou.')
    op['_'] = [x for x in pos if x == 'conta']; return f(E, eu, [x for x in pos if x != 'conta'], op)


def main(a):
    if not a: print(__doc__.strip()); return
    E = estado.carrega(); G.carrega(); out = comando(E, a); estado.grava(E); print(out)
    import ato
    if a[0] not in ('mestre', 'preso', 'solta', 'bane', 'fogo') and (u := ato.ultima_linha(E, estado.eu(E))): print(u)


for _n in ('quedas', 'casos'): mod(_n)      # as outras duas partes penduram o que é delas

