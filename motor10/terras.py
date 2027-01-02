#!/usr/bin/env python3
"""terras.py — MOTOR 10, A ETAPA DA VARIEDADE: OS LUGARES (área 13; o desenho: projeto/etapa_variedade/areas/13_lugares.md). O módulo principal da área: só ele está em MODULOS.

=== COMO AS TRÊS PARTES SE ENCAIXAM (para quem programa) ===
  terras.py + tabelas_terras.py          a lei do aviso (§2), os 18 lugares (§3), o mar (§4), como se descobre (§11), os comandos, a entrada (§15)
  terras_veios.py + tabelas_terras_veios.py        os veios (§5), o soterrado (§6), mandar alguém (§9), os achados de estrada (§10)
  terras_passado.py + tabelas_terras_passado.py    as oito masmorras (§7), a folha (§8)
Cada parte faz `import terras as Z` no topo e pendura os pontos dela com `@G.em(...)` no próprio arquivo (duas partes no mesmo ponto só com respostas diferentes). terras.py importa as duas no FIM do arquivo (a que falta, cala).
Uma parte chama a outra por `Z.parte('veios')` / `Z.parte('passado')` (o módulo ou None).
O QUE CADA PARTE PODE TER, e terras.py chama na ordem veios, passado (sempre já com o marco):
  virada(E)  ·  mesa_pedacos(E, pid) → ['Fora: Lourenço, 3 dias (55%)', ...] (a MESA tem UMA linha de até 250 bytes: terras.py a monta e corta)  ·  so_mestre(E), retomar(E), voce(E) → [linhas]  ·  registra(E)
  efeitos_entrada(E) → [(tipo, efeitos, texto, lugar)]
  COMANDOS = {'nome': (fn, 'como se escreve')}, fn(E, pid, pos, op) → texto (pos: as palavras depois do nome; op: {'se': 'volta', 'copia': '1'}); recusa: sys.exit. Quem grava e imprime é terras.py.
AS PORTAS QUE OS DE FORA CHAMAM (delegadas daqui): regra, acha (aqui) · disputa, manda [veios] · boca, boca_da_sala, fim_de [passado]
O SEGREDO: tabelas_segredo.TERRAS é um dict; cada parte ACRESCENTA as chaves dela numa seção própria no fim do arquivo (TERRAS['MARCAS'] = ...). Daqui: ONDE, RECANTO_DE, FILA, RENDIDO, FUNDO... · veios: VEIOS_TERRAS, SOLTOS, VERDADES, RENDE, CONDICAO ·
  passado: MARCAS, RESPOSTAS, CERTA, BOCAS, FINS, COISAS, LETRA, RISCOS, CRUZA. Ler por `Z.segredo('NOME')` ({} se falta).
AS MARCAS DA PESSOA: marca.terra (a ida aberta) e marca.terra_fica (o que o lugar lhe tirou, as idas inteiras) são daqui · marca.terras = {folhas, papel, coisas} é do passado · quem foi mandado: a do veios.
O QUE TERRAS.PY DÁ ÀS OUTRAS DUAS:
  Z.vale(E) · Z.oc(E, k, senao) e Z.oc_ef(k, v) (mundo.oculto['terras/' + k]) · Z.eu(E) (o personagem vivo ou None) · Z.lugar(E, k) → o registro do lugar da seção 3: dict(host, aberto, pistas, ...) · Z.lid(E, k) → onde ele fica, se já está aberto
  Z.ida_npc(E, pids, k, blocos, preparos=n) → dict(golpe, morreu=[pid], L=[...], ef=[...]): a MESMA conta do lugar para quem vai sem tela (mandado, enviado da disputa, rival)
  Z.pista_ef(E, pid, k, 'chao'|'boca'|'coisa') → efeitos da pista que veio de fora (o achado que é pista `coisa`) · Z.rastro_ef(E, n) (os rastros do Casal: o verbo `rastro`)
  Z.vez(E) e Z.vez_ef(E, k) / Z.espera_ef(E): a fila das novidades, uma só para as três partes (chave 'terras')
O QUE TERRAS.PY PEDE ÀS OUTRAS DUAS (some calado se não houver): veios.soterra(E, pid, lid, pids, cat=...) → linhas (o teto que cai no Terceiro Sino, §6) · veios.veios_de(k) → {material: (n, teto)} do lugar que nasce ·
  passado.verbos(E, pid, [(verbo, ...)], mid=None) → efeitos (os VERBO do §7.5; também para o RENDE do veios) · passado.volta_ef(E, dias, texto, [verbos], pid=None) → efeitos (mundo.oculto['terras/volta'])

  python3 terras.py                              os lugares que ele conhece: a página de cada um, o que falta é "?"
  python3 terras.py olha K                       na boca do lugar, 1 bloco: aprende o preparo e o jeito, sem correr risco. De longe, só a página
  python3 terras.py faz K ATO [...]              o que se faz lá dentro (`faz K` sozinho diz o que cabe)
  python3 caca.py sair|coletar ... recanto=K preparo=a,b,c      entra num lugar que fica dentro de um ermo; o preparo é o da página, na ordem dela
  (os outros comandos são das outras duas partes: `terras.py ajuda`)
"""
if __name__ == '__main__':                                  # a linha de comando corre no módulo importado: assim os pontos se penduram uma vez só, e o que ele liga (MEU, TRABALHA) é o que eles leem
    import signal, importlib; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    import sys; sys.exit(importlib.import_module('terras')._main(sys.argv[1:]))
import sys, math, random
import ganchos as G
import tabelas_terras as TT
T_ = TT.TERRA; ESC = (0, 5)


# ==================== O QUE É DE TODOS (as três partes) ====================
def _oc(E): return (E.get('mundo') or {}).get('oculto') or {}
def vale(E): return G.vale(E) and ('entrada/terras' in _oc(E) or 'terras/caldeiras' in _oc(E))
def oc(E, k, senao=None): x = _oc(E).get('terras/' + k); return senao if x is None else x
def oc_ef(k, v): return ['mundo', 'oculto', 'terras/' + k, 'poe', v]
def parte(n): return sys.modules.get('terras_' + n)
def segredo(n): import tabelas_segredo as TS; x = TS.TERRAS.get(n); return {} if x is None else x
def eu(E): import estado; k = estado.eu(E); return k if k and E['gente'][k]['estado'] == 'vivo' else None
def _dia(E): return E['relogio']['dia']
def _p(E, k): return E['gente'][k]
def _nm(E, k): return E['gente'][k]['nome'] if k in E['gente'] else str(k)
def _cap(x): return x[:1].upper() + x[1:]
def _e(L): L = list(L); return ' e '.join([', '.join(L[:-1]), L[-1]] if len(L) > 1 else L)
def _bl(n): return f"{n:g} bloco{'' if n == 1 else 's'}"
def _un(n, x): return f"{n} {x}{'' if n == 1 else 's'}"
def _vb(nome, um, dois):
    """o verbo que concorda com o nome do lugar"""
    return dois if nome[:3] in ('as ', 'os ') else um
def _nao(x): x = x.rstrip(); sys.exit(x + ('' if x.endswith(('.', '!', '?', '."', '?"')) else '.') + ' Nada mudou.')
def _mod(n):
    """um módulo de outra área, se já existe (importação protegida)"""
    import importlib
    try: return importlib.import_module(n)
    except ModuleNotFoundError as e:
        if e.name != n: raise
        return None
def _chama(parte_, f, senao, *a, **k): m = parte(parte_); fn = getattr(m, f, None) if m else None; return fn(*a, **k) if fn else senao
def _ap(E, tipo, ef, texto, onde=None, quem=()):
    import estado
    return estado.aplica(E, tipo, ef, onde=onde, quem=list(quem), texto=texto) if ef else None


def lugar(E, k):
    """o registro do lugar da seção 3: dict(aberto, lid, pistas, idas={PID: idas inteiras}, mortos=[nomes], fim)"""
    return oc(E, k) or {}
def lid(E, k):
    """onde o lugar fica, se já está aberto (o ermo dele, ou o hospedeiro do recanto); senão None"""
    r = lugar(E, k); return r.get('lid') if r.get('aberto') and r.get('lid') in E['lugares'] else None
def _reg_ef(E, k, ja=None, **mais): return [oc_ef(k, dict(ja if ja is not None else lugar(E, k), **mais))]
def vez(E, miuda=True): import fila; return fila.vez(E, 'terras', miuda=miuda)
def vez_ef(E, k, miuda=True): import fila; return fila.marca_ef(E, 'terras', k, miuda)
def espera_ef(E, miuda=True): import fila; return fila.espera_ef(E, 'terras', miuda)
def recanto(k): return T_[k]['forma'] == 'recanto'


def regra(E, lid_, recanto=None):
    """a chave da regra que manda neste lugar, ou None: o ermo que nasceu com ela, ou o recanto aberto dentro dele (o que já perdeu a regra cala)"""
    if not vale(E): return None
    l = E['lugares'].get(lid_) if isinstance(lid_, str) else None
    if not isinstance(l, dict): return None
    k = recanto if recanto and recanto in (l.get('recantos') or ()) else None if recanto else (l.get('regra') or {}).get('k') if isinstance(l.get('regra'), dict) else None
    return k if k in T_ and not lugar(E, k).get('fim') and not (k == 'caldeiras' and _oc(E).get('mitica/lugar/caldeiras')) else None


# as portas das outras duas partes: sem a parte, a resposta de quem não sabe de nada
def disputa(E, lid_, mat): return _chama('veios', 'disputa', None, E, lid_, mat)
def manda(E, pid, ordem, alvo, **como): return _chama('veios', 'manda', None, E, pid, ordem, alvo, **como)
def boca(E, mid, k=None): return _chama('passado', 'boca', None, E, mid, k)
def boca_da_sala(E, sid): return _chama('passado', 'boca_da_sala', None, E, sid)
def fim_de(E, mid): return _chama('passado', 'fim_de', None, E, mid)


# ==================== A PÁGINA (o caderno) ====================
def chave(E, k, grau=''): r = lugar(E, k); base = f"lugar/{r.get('lid') or 'terra_' + k}" + (f'@{k}' if recanto(k) else ''); return base + (f'@{grau}' if grau else '')
def grau(E, pid, k):
    """o degrau da página: '', 'boato', 'visto', 'regra' ou 'senhor'"""
    import caderno
    p = _p(E, pid); return next((g for g in ('senhor', 'regra', 'visto') if caderno.sabe(p, chave(E, k, g))), 'boato' if caderno.sabe(p, chave(E, k)) else '')
def _texto(k, g):
    R = T_[k]
    if g == 'boato': return f"{R['nome']}: há um lugar assim. {_cap(R['sinais'][0])}"
    if g == 'visto': return f"{R['nome']}: {TT.MEDE[k]}. Cobra sempre: {TT.CUSTA[k]}"
    if g == 'regra': return f"{R['nome']}: o que serve: " + (' · '.join(f'{x}) {y}' for x, y in zip('abc', R['prep'])) or 'nada') + f". {_cap(TT.RESPOSTA[k])}"
    return f"{R['nome']}: ele entra e sai como quem é de lá, e guia os outros"
def pagina_ef(E, pid, k, ate):
    """os efeitos que levam a página até o degrau `ate` (e escrevem os de baixo)"""
    import caderno
    p = E['gente'].get(pid)
    if not p or p['estado'] != 'vivo': return []
    ef = []
    for g in TT.DEGRAUS[:TT.DEGRAUS.index(ate) + 1]: ef += caderno.aprende(E, pid, chave(E, k, '' if g == 'boato' else g), _texto(k, g))
    return ef
def _sobe_pagina(E, pid, k, n=1): g = grau(E, pid, k); i = TT.DEGRAUS.index(g) if g else -1; return pagina_ef(E, pid, k, TT.DEGRAUS[min(2, i + n)]) if i < 2 else []
def conhece(E, pid): return [k for k in T_ if grau(E, pid, k)]


# ==================== A CENA: a conta do lugar, igual para o jogador, para a gente do mundo e para a prova ====================
class Cena:
    """uma ida, um passo por vez. `t` é a marca da ida (muda aqui); `g`, a ficha curta de cada um que está dentro; `dado`, quem rola. Nada aqui escreve no mundo: `out` diz o que houve.
    A LEI mora em `lei`: nenhum dano, prisão ou morte sai enquanto o aviso não apareceu na tela num passo ANTERIOR desta ida. O que viria antes disso vira o próprio aviso"""
    def __init__(s, k, t, g, dado, bl=2, lua='', c=None):
        s.k, s.R, s.t, s.g, s.dado, s.bl, s.lua, s.c = k, T_[k], t, g, dado, bl, lua, c or {}; s.esc = bl in ESC or bool(s.c.get('neblina')); s.out = []; s.L = []
        t.setdefault('conta', 0); t.setdefault('folga', 0); t.setdefault('blocos', 0); t.setdefault('golpes', 0); t.setdefault('fora', {})
        if t.get('aviso'): t['viu'] = 1
        n = len(t.get('preparo') or '') + (1 if t.get('resp') else 0) + (1 if t.get('veste') else 0) + (1 if t.get('senhor') else 0); s.n = n; s.desc = min(TT.DESCONTO_MAX, TT.DESCONTO * n)
    def dentro(s): return [q for q in s.g if q['id'] not in s.t['fora'] and not q.get('morto')]
    def tem(s, letra): return letra in (s.t.get('preparo') or '')
    def diz(s, x): s.L.append(x)
    def lei(s): return bool(s.t.get('viu'))
    def avisa(s, x=None):
        if not s.t.get('aviso'): s.t['aviso'] = 1; s.out.append(('aviso',)); s.diz(f"AVISO: {x or s.R['aviso']}. " + ('Correr agora não fere ninguém; custa tudo o que vocês carregam: `terras.py faz areia largar`.' if s.k == 'areia' else f"{'Subir ao barco' if s.k == 'fundo' else 'Sair'} agora não custa nada{': ' + s.c['sai'] if s.c.get('sai') else ''}."))
    def teste(s, q, atr, contra, que, mais=0): return s.dado.teste(q, atr, max(5, contra), que, mais)
    def um(s, p, que): return p > 0 and s.dado.um(p, que)
    def sobe(s, n, golpe=None):
        """a conta sobe n: cada folga engole uma subida. No aviso ela para até o passo seguinte"""
        for _ in range(n):
            if s.t['folga'] > 0: s.t['folga'] -= 1; s.diz('O preparo segura.') if not s.t.get('disse_folga') else None; s.t['disse_folga'] = 1; continue
            if s.t['conta'] >= TT.AVISO:
                if not s.lei(): s.avisa(); return
                (golpe or s.golpe)(); s.t['conta'] = TT.AVISO; return
            s.t['conta'] += 1
            if s.t['conta'] == TT.SINAL: s.diz(_cap(s.R['sinais'][-1]) + '.')
            else: s.avisa()
    def bate(s):
        """conta um golpe (a lei primeiro); falso se ele ainda não pode vir"""
        if not s.lei(): s.avisa(); return False
        s.t['golpes'] += 1; s.t['limpa'] = 0; s.out.append(('golpe',)); return True
    def fere(s, q, f, passou=False, porque=''):
        """tira a fração f do PV de q; no segundo golpe da ida, quem não passou e já estava abaixo de um terço morre ali"""
        if not s.lei(): return s.avisa()
        if not passou and s.t['golpes'] >= 2 and q['pv'] < TT.MORRE_ABAIXO: return s.mata(q, porque or f"{s.R['nome']} não o {_vb(s.R['nome'], 'deixou', 'deixaram')} sair")
        f = min(f, max(0, q['pv'] - .02)); q['pv'] -= f; s.out.append(('pv', q['id'], f)) if f > 0 else None
    def mata(s, q, porque):
        if not s.lei(): return s.avisa()
        q['morto'] = 1; s.t['fora'].pop(q['id'], None); s.out.append(('morre', q['id'], porque)); s.diz(f"{q['nome']} morre: {porque}.")
    def prende(s, q, como, texto):
        if not s.lei(): return s.avisa()
        s.t['fora'][q['id']] = [como, 0]; s.diz(texto)
    def solta(s, q, texto=''): s.t['fora'].pop(q['id'], None); s.diz(texto) if texto else None
    def golpe(s, quem=None):
        """o golpe comum: um teste de cada um; quem passa sofre um terço"""
        if not s.bate(): return
        W = s.R['golpe'] or {}; s.diz(f"O GOLPE, {s.R['em']}.")
        for q in list(quem or s.dentro()):
            f = W.get('pv', .3); f = W['sem_ferro'] if 'sem_ferro' in W and not q.get('ferro') else f; f = f if isinstance(f, float) else f[0]
            ok = s.teste(q, W.get('teste', 'Vigor'), TT.CONTRA, f"aguentar {s.R['em']}"); s.fere(q, f * TT.PASSOU if ok else f, ok)
            if W.get('dur') and q.get('ferro'): s.out.append(('dur', q['id'], W['dur']))
            if not ok and not q.get('morto') and W.get('estado') in ('enterrado', 'preso'): s.prende(q, W['estado'], f"{q['nome']} fica {W['estado']}.")
    def lento(s): return min(s.dentro(), key=lambda q: q['atr'].get('Agilidade', 0), default=None)
    def chefe(s): return next((q for q in s.g if q.get('chefe')), s.g[0])
    def outros(s): c = s.chefe(); return [q for q in s.dentro() if q is not c]


# ---------- as dezoito regras (as linhas do desenho, seção 3); `ato` é "bloco" quando só o tempo passa ----------
def _r_caldeiras(C, ato, arg):
    t, N = C.t, TT.CALDEIRAS
    if ato == 'despir': t['monte'] = 1; C.diz('O ferro fica num monte, na boca. ' + ('Há quem o guarde.' if C.tem('a') else 'Ninguém o guarda.')); return
    if ato == 'vestir': t['monte'] = 0; C.diz('Cada um pega o seu do monte.'); return
    if ato != 'bloco': return
    pico = N['ferramenta'] if any(q.get('picareta') for q in C.dentro()) else 0; M = pico if t.get('monte') or C.tem('a') else sum(q.get('ferro', 0) for q in C.dentro()); M += C.c.get('obra', 0)
    C.sobe((0 if t['blocos'] <= 3 else 1) if M <= N['ate'][0] else 1 if M <= N['ate'][1] else 2)
    if t.get('monte') and not C.tem('a') and C.um(1 / N['leva'], 'monte'): C.out.append(('leva_peca',))


def _fenda(C):
    t, N = C.t, TT.LINGUA; g = C.dentro()
    if not g: return
    if not C.lei(): return C.avisa()
    if t.get('modo') == 'atados' and len(g) > 1:
        q = max(g, key=lambda x: x['atr'].get('Força', 0)); ok = C.teste(q, 'Força', TT.CONTRA, 'segurar a corda por todos', N['soma'] * (len(g) - 1))
        if ok: C.diz('O gelo abre, um cai, e a corda segura: ninguém se fere.'); return
        if C.bate(): C.diz('O gelo abre, e a corda leva TODOS.'); [C.fere(x, N['todos']) for x in g]
        return
    q = C.dado.escolhe(g)
    if not C.bate(): return
    ok = C.teste(q, 'Força', TT.CONTRA, 'agarrar a beira da fenda'); C.fere(q, N['um'] * (TT.PASSOU if ok else 1), ok); C.diz(f"O gelo abre debaixo de {q['nome']}" + (', que se agarra à beira.' if ok else '.'))
    if not ok and not q.get('morto'): C.prende(q, 'preso', f"{q['nome']} está preso na fenda: tirá-lo pede corda e 1 bloco (`faz lingua descer`).")
def _r_lingua(C, ato, arg):
    t, N = C.t, TT.LINGUA
    if ato in ('atar', 'soltar'):
        t['modo'] = 'atados' if ato == 'atar' else 'soltos'; C.diz('Uma corda só para todos: se um cai, os outros seguram, ou vão junto.' if ato == 'atar' else 'Cada um por si: cai um, e cai só ele.'); return
    if ato == 'fogo': return _fenda(C)
    if ato not in ('bloco', 'descer'): return
    if C.um(max(0, (N['escuro'] if C.esc else N['fenda'].get(C.bl, 1 / 3)) - N['preparo'] * C.n), 'fenda'): _fenda(C)
    if ato != 'descer': return
    ps = [q for q in C.g if C.t['fora'].get(q['id'], [''])[0] == 'preso' and not q.get('morto')]
    if not ps: C.diz('Não há ninguém na fenda.'); return
    q = ps[0]; ajuda = [x for x in C.dentro()]
    if ajuda: C.solta(q, f"{q['nome']} sobe pela corda.")
    elif C.teste(q, 'Força', TT.CONTRA - C.desc, 'subir a fenda sozinho'): C.solta(q, f"{q['nome']} sobe a fenda com as mãos.")
    else: C.fere(q, .05, True); C.diz(f"{q['nome']} escorrega, e segura: ainda dá para tentar.")


def _cava(C):
    """a neve de cima: cada um que ficou de fora tira um; quem ficou um bloco sem ninguém cavar morre"""
    ent = [q for q in C.g if C.t['fora'].get(q['id'], [''])[0] == 'enterrado' and not q.get('morto')]; n = len(C.dentro())
    for i, q in enumerate(sorted(ent, key=lambda q: not q.get('chefe'))):
        if i < n: C.solta(q, f"Cavam, e {q['nome']} respira.")
        elif not n and C.teste(q, 'Força', TT.COLO['cava'] - C.desc, 'cavar de dentro'): C.solta(q, f"{q['nome']} acha o ar com as mãos.")
        elif C.t['fora'][q['id']][1] >= (0 if n else 1): C.mata(q, 'a neve, e ninguém a tempo')
        else: C.t['fora'][q['id']][1] += 1; C.diz(f"{q['nome']} cava para o lado errado. Há ar para mais uma tentativa: `faz colo cavar`.")
def _r_colo(C, ato, arg):
    N = TT.COLO; g = C.dentro()
    if ato in ('bloco', 'cavar'):
        if any(v[0] == 'enterrado' for v in C.t['fora'].values()): _cava(C); return
        if ato == 'cavar': C.diz('Não há ninguém debaixo da neve.'); return
        n = (0 if C.tem('a') else sum(1 for q in g if q.get('chapa'))) + (0 if C.tem('b') else 1) + (1 if len(g) > N['gente'] else 0) + (1 if C.c.get('picareta') else 0) + (2 if C.c.get('luta') else 0); C.sobe(n)
    elif ato == 'gritar': C.sobe(2)
    elif ato == 'gestos': C.t['calado'] = 1


def _r_mata(C, ato, arg):
    t, N = C.t, TT.MATA; t.setdefault('div', 0); t.setdefault('paga', 0); t.setdefault('tirou', {}); q = C.chefe()
    if ato in N and ato in ('poda', 'lenha', 'bicho', 'luta', 'arranca', 'fogo'):
        quem = arg or q['id']; t['div'] += N[ato]; t['tirou'][quem] = t['tirou'].get(quem, 0) + N[ato]
    elif ato == 'plantar': t['paga'] += N['plantar']; C.diz('A muda fica de pé sozinha.')
    elif ato == 'enterrar': t['paga'] += N['enterrar']; C.diz('A terra fecha em cima, sem ninguém jogar.')
    elif ato == 'deixar': t['paga'] += int(arg or 0); C.diz('Quando olham de novo, não está mais no chão.')
    elif ato == 'apagar': t['paga'] += segredo('MATA').get('forno', 4); C.diz('A fumaça que não se via para de sair, e o chão esfria.')
    liq = _mata_liq(C)
    if liq >= N['aviso']: t.setdefault('devia', liq); C.avisa()
    elif liq >= 1 and not t.get('s1'): t['s1'] = 1; C.diz(_cap(C.R['sinais'][0]) + '.')
    if ato == 'sai' and liq >= N['refem'] and liq > t.get('devia', 99) and C.bate():      # quem não tirou mais nada depois do aviso sai inteiro
        vivos = [x for x in C.g if not x.get('morto')]; r = max(vivos, key=lambda x: (t['tirou'].get(x['id'], 0), not x.get('chefe'))); C.prende(r, 'refem', f"A companhia sai, menos {r['nome']}: ficou onde dormiu, com raiz no pulso, respirando.")
        t['paga_dobro'] = 2 * liq
def _mata_liq(C): return _liq(C.t)
def _liq(t): return t.get('div', 0) - t.get('paga', 0) - 2 * len(t.get('preparo') or '') - (1 if t.get('resp') else 0) - (1 if t.get('senhor') else 0)


def _r_vela(C, ato, arg):
    t, N = C.t, TT.VELA; g = C.dentro(); t.setdefault('ar', N['ar'])
    if ato not in ('bloco', 'ventilar', 'arrastar', 'abafar'): return
    caidos = [q for q in C.g if t['fora'].get(q['id'], [''])[0] == 'caido' and not q.get('morto')]
    if ato == 'arrastar':
        for q in caidos[:max(1, len(g))]: C.solta(q, f"{q['nome']} é arrastado para onde há ar.")
        t['saiu'] = 1; return
    for q in caidos:                                        # quem ficou um bloco no chão sem ninguém o levar
        if t['fora'][q['id']][1] >= 1 or not g: C.mata(q, 'faltou ar')
        else: t['fora'][q['id']][1] += 1
    g = C.dentro(); meio = sum(.5 if q.get('povo') in ('anão', 'gnomo') else 1 for q in g); luz = C.c.get('luz') and not C.tem('b')
    gasta = math.ceil(meio) + (1 if C.c.get('trabalho', 1) and ato == 'bloco' else 0) + (1 if luz else 0) + (1 if any(q.get('grave') for q in g) else 0)
    poe = (N['vento'] if C.tem('a') or ato == 'ventilar' else 0) + (1 if C.tem('c') else 0) + (1 if t.get('veste') else 0)
    if ato == 'abafar': gasta += N['abafa']
    antes = t['ar']; t['ar'] = max(0, min(N['ar'], t['ar'] - gasta + poe))
    if t['ar'] <= N['baixa'] < antes: C.diz('A vela se abaixa, azul, e fica assim.' if luz else 'Alguém boceja, e outro, e não é sono.')
    if t['ar'] <= N['apaga']: C.avisa(None if luz else 'o peito puxa, e não vem nada')
    if t['ar'] <= 0 and C.lei():
        falham = [q for q in g if not C.teste(q, 'Vigor', N['vigor'] - C.desc, 'ficar de pé sem ar')]
        if falham and C.bate():
            for q in falham: C.fere(q, .15, True); C.prende(q, 'caido', f"{q['nome']} cai. Tem um bloco: `faz vela arrastar`, ou sair com ele.")


def _r_calada(C, ato, arg):
    t, N = C.t, TT.CALADA; cur = [q for q in C.dentro() if q.get('curado')]
    if ato == 'costurar': return
    if cur and not C.tem('a'): C.avisa(f"a ferida que a magia fechou em {_e(q['nome'] for q in cur)} começa a abrir")
    elif not t.get('s1'): t['s1'] = 1; C.diz(_cap(C.R['sinais'][0]) + '.')
    if ato != 'bloco' or not cur or C.tem('a') or not C.lei() or not C.bate(): return
    for q in cur: C.fere(q, N['pv']); q['curado'] = 0; C.out.append(('ferida', q['id'], True)); C.out.append(('descura', q['id'])); C.diz(f"A ferida de {q['nome']} abre como no dia. `faz calada costurar`: 1 de remédio, 1 bloco.")


def _areia_contra(C, f):
    """o número de correr da maré, da faixa `f`, com a carga, a lua e o preparo de agora (o dado e a tela leem daqui)"""
    N = TT.AREIA; i = N['faixas'].index(f); x = N['contra'][i] if C.lua != 'cheia' or f == 'quarta' else N['contra'][max(0, i - 1)]
    return max(5, x + 2 * int(C.c.get('peso', 0) // N['peso']) - C.desc - N['prep'] * len(C.t.get('preparo') or ''))


def _r_areia(C, ato, arg):
    t, N = C.t, TT.AREIA
    if ato == 'ir':
        i = N['faixas'].index(arg); t.update(faixa=arg, largou=0); C.diz(f"A areia {dict(perto='perto do capim', meio='do meio', longe='de longe', quarta='que quase nunca aparece')[arg]}, com o mar fora.")
        if C.um(N['acha'][i], 'achado'): C.out.append(('acha_areia', arg))
        else: C.diz('Nada que valha a volta.')
        C.avisa()
    elif ato == 'largar' and t.get('faixa'): t['largou'] = 1; C.out.append(('larga',)); C.diz('Largam tudo e correm. O mar fica com o que ficou.')
    elif ato in ('volta', 'sai') and t.get('faixa'):
        f, t['faixa'] = t['faixa'], None
        if t.get('largou'): C.diz('Chegam ao capim com a água nos calcanhares.'); return
        i = N['faixas'].index(f); c = C.chefe()
        r = C.dado.margem(c, 'Agilidade', _areia_contra(C, f), 'correr da maré')
        if r >= 0: C.diz('A água chega aos joelhos, e o capim também.'); return
        if not C.bate(): return
        C.out.append(('perde', c['id'])); C.diz('A água chega antes. O que vocês levavam vai com ela.')
        if f in ('longe', 'quarta') and r <= -N['fica'] and not C.tem('a'): C.mata(c, 'o mar'); return
        for q in C.dentro(): C.fere(q, N['pv'][i])


def _fundo_tira(C):
    """o que se abate do número do toque: o afeto de quem está no barco, a cera, o resto do preparo"""
    t, N = C.t, TT.FUNDO; c = C.chefe(); laco = max([q.get('laco', 0) for q in C.g if q is not c and not q.get('morto')] or [0])
    return min(N['laco_max'], laco // N['laco']) + (N['cera'] if C.tem('b') else 0) + TT.DESCONTO * ((1 if C.tem('c') else 0) + (1 if C.tem('a') else 0) + bool(t.get('resp')) + bool(t.get('senhor')))
def _r_fundo(C, ato, arg):
    t, N = C.t, TT.FUNDO; c = C.chefe(); t.setdefault('toque', 0); t.setdefault('falhou', 0); alto = [q for q in C.g if q is not c and not q.get('morto')]; tira = _fundo_tira(C)
    if ato == 'puxar':
        if not C.lei(): C.diz('Ele sobe quando quer: ainda quer.'); return
        C.fere(c, N['puxa'], True); C.solta(c); t['fim'] = 1; C.diz('O barco puxa. Ele sobe, brigando, sem nada.'); return
    if ato == 'buscar':
        if c['id'] not in t['fora']: C.diz('Não há ninguém lá embaixo.'); return
        q = max(alto, key=lambda x: (x.get('laco', 0), x['atr'].get('Vontade', 0)), default=None)
        if not q: C.mata(c, 'o sino, e ninguém no barco que o chamasse'); return
        if C.teste(q, 'Vontade', N['busca'] - tira // 2, 'descer e dizer o nome dele'): C.solta(c, f"{q['nome']} desce, diz o nome dele, e os dois sobem."); t['fim'] = 1
        else: C.fere(q, N['puxa'] / 2, True); C.diz(f"{q['nome']} volta à tona sem ele. Ainda dá."); t['tentou'] = t.get('tentou', 0) + 1
        return
    if ato in ('descer', 'bloco') and t.get('fim'): C.diz('Este ano, chega. `faz fundo subir`: o barco volta.'); return
    if ato not in ('descer', 'bloco'): return
    if c['id'] in t['fora']: C.diz('Ele está lá embaixo, e acha isso razoável. `faz fundo buscar`.'); return
    ok = C.teste(c, 'Vontade', N['toques'][min(2, t['toque'])] - tira, f"ouvir o {('primeiro', 'segundo', 'terceiro')[min(2, t['toque'])]} toque")
    if ok:
        t['toque'] += 1; C.diz(f"O {('primeiro', 'segundo', 'terceiro')[t['toque'] - 1]} toque passa por ele.")
        if t['toque'] >= 3: t['fim'] = 1; C.out.append(('ganha', 'bronze-da-maré', 1)); C.out.append(('sino', c['id'], bool(C.tem('b')))); C.diz('Ele sobe, com alguma coisa na mão que ainda treme.')
        return
    t['falhou'] += 1
    if t['falhou'] == 1 or not C.lei(): C.avisa(); C.diz('O barco pode puxá-lo (`faz fundo puxar`), ou ele tenta outra vez.') if C.lei() or t.get('aviso') else None; return
    if C.bate(): C.prende(c, 'fundo', 'Ele fica. Quem o chama tem de descer: `faz fundo buscar`.')


def _posto_teste(C, ato):
    """(quem fala, o atributo, o número) de cada jeito de passar pelo guarda"""
    N = TT.POSTO; atr, contra = dict(senha=('Inteligência', N['senha']), verdade=('Empatia', N['verdade']), enganar=('Astúcia', N['enganar'])).get(ato, ('Carisma', 34))
    return max(C.dentro(), key=lambda x: x['atr'].get(atr, 0)), atr, max(5, contra - C.desc - C.c.get('rendido', 0))


def _r_posto(C, ato, arg):
    t = C.t; t.setdefault('pediu', 0)
    if ato in ('bloco', 'render', 'sai') or t.get('aberta'): return
    q, atr, contra = _posto_teste(C, ato)
    if ato == 'verdade' and C.c.get('calado'): C.diz('Ele olha para a parede. Hoje não fala com ninguém.'); return
    if C.teste(q, atr, contra, dict(senha='achar a senha nos papéis da casa', verdade='dizer a verdade a um homem bom', enganar='mostrar um selo falso').get(ato, 'pedir passagem')):
        t['aberta'] = ato; C.diz('A tranca corre por dentro. Ele não olha para trás.'); return
    t['pediu'] += 1
    if ato == 'verdade': C.out.append(('cala',))
    if t['pediu'] == 1: C.diz('"Senha?", ele repete, sem raiva.')
    elif t['pediu'] == 2 or not C.lei(): C.avisa()
    elif C.bate(): C.diz('Ele desce a lança. Não há mais o que pedir.'); C.out.append(('luta', 'guarda'))


def _r_cratera(C, ato, arg):
    t = C.t
    if ato == 'sair': t['saiu'] = 1; return
    if ato not in ('bloco', 'dividir'): return
    if ato == 'dividir': C.avisa(); return                   # contar em voz alta quebra qualquer lei
    q = C.c.get('chegou')
    if q and not t.get('recebeu'):                           # a lei fechada: cada grupo que chega se encara, e recua ou não
        if C.teste(C.chefe(), 'Vontade', TT.CRATERA['medo'] - C.desc, f'fazer {q} dar meia-volta'): t['recebeu'] = 1; C.out.append(('recebeu', q)); C.diz(f'{_cap(q)}: olham para os dele, contam, e dão meia-volta.')
        elif not C.lei(): C.avisa(f'{q} não recua, e já há mão no cabo')
        elif C.bate(): t['recebeu'] = 1; C.diz(f'{_cap(q)}: não recuam. A conversa acaba em ferro.'); C.out += [('recebeu', q), ('luta', 'todos')]
        return
    if C.um(max(0, 1 / 2 - C.n / 7 + TT.CRATERA['briga'] * {'aberta': -1, 'fechada': 1}.get(C.c.get('lei'), 0)), 'conta'):
        if not C.lei(): C.avisa(); return
        if C.bate(): C.diz('Um grito, e todos se levantam ao mesmo tempo.'); C.out.append(('luta', 'todos'))


def _r_campo(C, ato, arg):
    t = C.t; t.setdefault('perg', 0)
    if ato == 'lado':                                        # tomar um lado é lutar contra o outro: só depois da pergunta, e do aviso num passo anterior
        if t.get('calmo') or not t['perg'] or not C.esc: C.diz('Ninguém pergunta de que lado ele é.'); return
        if not C.lei(): C.avisa('quem toma um lado luta contra o outro, ali mesmo. Dito outra vez, começa'); return
        t['lado'] = arg; C.diz('Metade da neblina abre caminho. A outra metade para de marchar, e olha.'); C.out.append(('luta', 'mortos')); return
    if ato == 'paz': t['calmo'] = 1; return
    if ato != 'bloco' or t.get('calmo') or t.get('lado'): return
    if not C.esc: C.diz('Terra revolvida, trigo em fila. De dia ninguém pergunta.') if not t.get('s1') else None; t['s1'] = 1; return
    t['perg'] += 1; C.diz('"De quem és?" A pergunta vem dos dois lados.' + (' Responde-se com `terras.py faz campo lado a|b`: quem toma um lado luta contra o outro.' if t['perg'] == 1 else ''))
    contra = C.c.get('contra'); espera = 1 if contra else 1 + C.n // 2      # os que ele já recusou uma vez conhecem-lhe a cara: nenhum preparo os demora
    if contra and not C.lei(): C.diz('Os de um dos lados não perguntam: apontam. São os que ele recusou, e vêm na frente.')
    if t['perg'] <= espera and not C.lei(): C.avisa('a pergunta já veio, e só vem mais uma vez') if t['perg'] == espera else None; return
    if not C.lei(): C.avisa(); return
    if C.bate(): C.diz('Ninguém respondeu. Vêm os dois.'); C.out.append(('luta', 'mortos'))


def _r_passo(C, ato, arg):
    t = C.t
    if ato in ('bloco', 'esperar'):
        if C.um(1 / TT.PASSO['vem'], 'vem'): t['vem'] = C.dado.escolhe(['um cão sem dono', 'um carteiro com a bolsa de couro', 'um homem de fardo, que não diz o que leva', 'uma mulher com um menino pela mão']); C.diz(f"Vem alguém: {t['vem']}. Agora dá para cruzar."); return
        t.pop('vem', None); C.sobe(1, lambda: _passo_golpe(C))
    elif ato == 'cruzar':
        if C.tem('a') or C.tem('c') or t.get('vem') or C.c.get('peso_igual'): t['cruzou'] = 1; C.out.append(('cruza', True)); C.diz('Um por um, e a cada um alguma coisa do mesmo peso passa no sentido contrário' + (f": {t['vem']} sai do lado de vocês, no meio da sua gente" if t.get('vem') else '') + '.')
        else: C.diz('Nada pesa do outro lado: o corredor dá em pedra. Só cruza quem encontra peso igual vindo de lá.')
def _passo_golpe(C):
    if not C.bate(): return
    C.diz('O corredor acaba do lado errado.')
    for q in C.dentro(): ok = C.teste(q, 'Vontade', TT.CONTRA, 'não seguir os próprios passos'); C.fere(q, TT.PASSO['pv'] * (TT.PASSOU if ok else 1), ok)
    C.t['cruzou'] = 1; C.out.append(('perde', C.chefe()['id'])); C.out.append(('cruza', False))


def _r_lenta(C, ato, arg):
    N = TT.LENTA
    if ato != 'bloco': return
    for q in C.dentro(): q['sono'] = q.get('sono', 0) + N['sono']; C.out.append(('sono', q['id'], N['sono']))
    if any(q['sono'] >= N['cai'] for q in C.dentro()): C.sobe(1, lambda: _lenta_golpe(C))
def _lenta_golpe(C):
    if C.bate(): C.diz('Só um instante, encostado à parede. Quando se levantam, a barba cresceu.'); C.out.append(('dorme', TT.LENTA['golpe']))


def _r_encruzilhada(C, ato, arg): pass


def _r_terceiro(C, ato, arg):
    t, N = C.t, TT.TERCEIRO; t.setdefault('n', 0); t.setdefault('teto', C.dado.fixo(N['golpes'][0], N['golpes'][1], 'golpes') + C.c.get('mais', 0)); t.setdefault('segundo', C.dado.fixo(1, 2, 'segundo'))
    if ato == 'escutar':
        q = max(C.dentro(), key=lambda x: x['atr'].get('Percepção', 0) + (10 if x.get('povo') == 'anão' else 0)); ok = C.teste(q, 'Percepção', (N['anao'] if q.get('povo') == 'anão' else N['escuta']) - C.desc, 'ouvir a pedra')
        C.diz(('Faltam dois, ou menos.' if t['teto'] - t['n'] <= 2 else 'Ainda aguenta mais de dois.') if ok else 'A pedra não diz nada a ele.'); return
    if ato != 'bater': return
    t['n'] += 1; falta = t['teto'] - t['n']
    if falta <= 0:
        if not C.lei(): C.avisa(); return
        if C.bate():
            C.diz('O TERCEIRO SINO. O teto vem inteiro.'); fic = []
            for q in list(C.dentro()): ok = C.teste(q, 'Agilidade', TT.CONTRA - C.desc, 'correr antes do teto'); C.fere(q, .5 * (TT.PASSOU if ok else .5), True); fic += [] if ok else [q]
            for q in fic: C.prende(q, 'soterrado', f"{q['nome']} fica do lado de dentro.")
            t['caiu'] = 1; C.out.append(('soterra', [q['id'] for q in fic]))
        return
    C.out.append(('metal', 'metal:1' if not t.get('sino') else 'metal:2', 2 if t.get('sino') == 2 else 1))
    if falta <= t['segundo'] and t.get('sino', 0) < 2: t['sino'] = 2; C.diz('O segundo sino.'); C.avisa('o segundo sino. O terceiro não avisa')
    elif falta <= 3 and not t.get('sino'): t['sino'] = 1; C.diz('Um sino, embaixo da terra. Todos param de bater ao mesmo tempo.')


def _r_boca(C, ato, arg):
    t = C.t; t.setdefault('pat', 0); c = C.chefe()
    if ato == 'descer':
        if t.get('subiu'): C.diz('As mãos não aguentam outra descida hoje.'); return
        if t['pat'] >= 4: C.diz('A corda acaba aqui.'); return
        t['pat'] += 1; B = TT.BOCA[t['pat'] - 1]; ha = 'Não há mais nada aqui: alguém já levou.' if t['pat'] in (C.c.get('foi') or ()) else 'Há uma coisa ali, que alguém deixou; a mão já leva outra, e uma é o que ela segura.' if t.get('trocou') else 'Há uma coisa ali, que alguém deixou: `faz boca deixar` a troca pelo que o poço lhe tirou.'; C.diz(f"O patamar {t['pat']}: vai-se {B['nome']}. {ha}")
    elif ato == 'subir':
        if not t['pat']: C.diz('Já está em cima.'); return
        t['subiu'] = 1; t['pat'] = 0; C.diz('Sobe, e tudo volta' + (', menos o que ficou.' if t.get('deixou') else '.')); return
    elif ato == 'deixar': t['deixou'] = t['pat']; C.out.append(('troca', t['pat'])); return
    elif ato == 'buscar':
        if c['id'] in t['fora']: q = _na_corda(C); C.solta(c, f"{q['nome'] if q else 'Alguém'} desce e diz o nome dele. Ele sobe."); t['subiu'] = 1; t['pat'] = 0
        else: C.diz('Não há ninguém lá embaixo.')
        return
    elif ato != 'bloco': return
    if t['pat'] >= 3 and C.lei(): C.fere(c, TT.BOCA[2]['pv'] * (0 if C.t.get('veste') else 1), True)
    elif t['pat'] >= 3: C.avisa()
    if t['pat'] == 4 and C.lei():
        corda = _na_corda(C)
        if not C.teste(corda or c, 'Vontade', TT.BOCA[3]['contra'] - C.desc - (TT.DESCONTO if C.tem('b') else 0), 'lembrar quem está na corda') and C.bate():
            if corda: C.prende(c, 'poco', 'Ele olha a corda, e não sabe para que serve. Alguém tem de descer e dizer o nome dele: `faz boca buscar`.')
            else: C.fere(c, .3, True); t['subiu'] = 1; t['pat'] = 0; C.out.append(('sem_nome', c['id'])); C.diz('Sobe por costume da mão, e não sabe mais o próprio nome. Vai voltar. Não para todos.')


def _na_corda(C):
    """quem segura a corda: a pessoa que ficou na boca para isso (o preparo b); senão, dos que desceram, quem mais lhe quer; ninguém, se ele veio só"""
    return C.c.get('corda') or max(C.outros(), key=lambda q: q.get('laco', 0), default=None)


def _r_casal(C, ato, arg):
    t = C.t; r = C.c.get('rastros', 0)
    if ato != 'bloco' or t.get('pisou'): return
    if r >= 1 and not C.lei(): C.avisa(); return             # já há rastro: quem volta daqui não deixa outro
    t['pisou'] = 1
    if C.um(TT.CASAL['rastro'] * .5 ** min(3, C.n), 'rastro'):
        C.out.append(('rastro', 1)); C.diz('Alguém dormiu na sua pegada.')
        if r + 1 >= TT.CASAL['rastros'] and C.bate(): C.diz('São três. Quem quiser, agora, acha.')


def para(C):
    """a ida acabou, para quem vai sem ninguém a lhe dizer? (abriu, caiu, saiu; ou quem escuta a pedra mandou parar no segundo sino)"""
    t = C.t; return not C.dentro() or any(t.get(x) for x in ('caiu', 'aberta', 'fim', 'cruzou', 'subiu', 'calmo')) or C.k == 'terceiro' and C.tem('b') and t.get('sino') == 2


REGRA = {k: globals()['_r_' + k] for k in T_ if k != 'mar'}
PLANO = {   # o que faz, bloco a bloco, quem entra sem ninguém a lhe dizer (a gente do mundo, o mandado, a prova)
 'areia': ('ir:meio', 'volta'), 'fundo': ('descer',) * 4, 'posto': ('verdade',) * 3, 'terceiro': ('bater',) * 9, 'boca': ('descer', 'descer', 'descer', 'descer', 'bloco'), 'mata': ('arranca', 'lenha', 'lenha', 'sai'), 'encruzilhada': (),
}


def passo(C, ato='bloco'):
    """um passo da ida, para quem quer que seja"""
    a, _, arg = ato.partition(':'); C.t['blocos'] += a not in ('sai', 'volta', 'despir', 'vestir', 'atar', 'soltar', 'largar', 'puxar', 'lado'); REGRA[C.k](C, a, arg or None); return C


class DadoMudo:
    """o dado de quem vai sem tela (e o da prova): a mesma chance do teste da mesa, num número só"""
    def __init__(s, r): s.r = r
    def margem(s, q, atr, contra, que, mais=0):
        import tabelas as T
        v = q['atr'].get(atr, 40); x = s.r.random()
        for d in (0, 5, 10):                                # de quanto falhou, na escada que as regras perguntam
            if x < T.chance_teste(contra - d - T.bonus(v) - mais, v): return -d
        return -15
    def teste(s, q, atr, contra, que, mais=0):
        import tabelas as T
        v = q['atr'].get(atr, 40); return s.r.random() < T.chance_teste(contra - T.bonus(v) - mais, v)
    def um(s, p, que): return s.r.random() < p
    def escolhe(s, L): return L[int(s.r.random() * len(L))]
    def fixo(s, a, b, que): return a + int(s.r.random() * (b - a + 1))


class DadoMesa:
    """o dado do jogador: o do teste.py, na tela; o acaso do mundo, pela semente"""
    def __init__(s, E, pid, k, C=None): s.E, s.pid, s.k, s.L = E, pid, k, []
    def margem(s, q, atr, contra, que, mais=0):
        import teste
        r = teste.rola(s.E, que, atr, contra, mais=mais, quem=q['id']); s.L.append(teste.diz(s.E, r)); return r['total'] - contra
    def teste(s, q, atr, contra, que, mais=0): return s.margem(q, atr, contra, que, mais) >= 0
    def _r(s, que): import estado; return estado.sorte(s.E, f'terras|{s.k}|{s.pid}|{que}')
    def um(s, p, que): return s._r(que).random() < p
    def escolhe(s, L): return s._r('qual').choice(list(L))
    def fixo(s, a, b, que): import estado; return estado.sorte_fixa(s.E, f'terras|{s.k}|{s.pid}|{que}|{_dia(s.E)}').randint(a, b)


# ==================== A IDA NO MUNDO ====================
def _t(E, pid): x = ((E['gente'].get(pid) or {}).get('marca') or {}).get('terra'); return x if isinstance(x, dict) else None
def _saida(E, pid): x = (_p(E, pid).get('marca') or {}).get('caca'); return x if isinstance(x, dict) and x.get('ermo') else None
def _companhia(E, pid):
    """quem está com ele agora: na saída, na descida ou na ida do lugar"""
    import estado
    s = _saida(E, pid) or estado.descida(E, pid) or _t(E, pid) or {}
    return [pid] + [c for c in s.get('com') or [] if c in E['gente'] and c != pid and _p(E, c)['estado'] == 'vivo']
def _itens(E, pids): D = set(pids); return [it for it in E['itens']['itens'].values() if it.get('dono') in D]


def ficha(E, pids):
    """a ficha curta de cada um: o que os lugares medem"""
    import estado, tabelas_mundo as M, tabelas_oficio as O, gente
    I = _itens(E, pids); out = []; eu_ = pids[0]
    for k in pids:
        p = _p(E, k); f = 0; chapa = pico = magia = False
        for it in I:
            if it['dono'] != k: continue
            t = it.get('tipo'); magia = magia or bool(it.get('encanto') or it.get('encantada') or it.get('runa') or t == 'escrito' or it.get('maldita'))
            if t == 'arma': f += (M.MATERIA_ARMA.get(it.get('familia')) or {}).get('metal', 1)
            elif t == 'escudo': f += M.MATERIA_ESCUDO.get('metal', 1)
            elif t == 'armadura' and it.get('material') in ('malha', 'placa'):
                n = O.MATERIA_ARMADURA[it['material']][1] * sum(O.PARTE_PESO[x] for x in it.get('cobre') or ('tronco', 'braços', 'pernas')) / 2; f += max(1, round(n)); chapa = chapa or it.get('uso') is not None
            elif t == 'ferramenta': pico = pico or it.get('forma') == 'picareta'; f += 2 if it.get('forma') == 'picareta' else 1
        c = p.get('carga') or {}; f += sum(q for b, q in c.items() if b.startswith('metal') or b == 'ferramenta')
        cu = (p.get('marca') or {}).get('curado'); mx = max(1, estado.pv_max(p))
        out.append(dict(id=k, nome=p['nome'], chefe=k == eu_, atr=p['atributos'], pv=p['pv'] / mx, ferro=int(f), chapa=chapa, picareta=pico, povo=p.get('povo'), magia=magia, maldita=bool(p.get('maldicoes')), sono=p['corpo'].get('sono', 0),
                        grave=any(x.get('grave') for x in p.get('feridas') or []), curado=isinstance(cu, dict) and _dia(E) - cu.get('dia', -99) <= TT.CALADA['dias'], laco=0 if k == eu_ else gente.afeto(E, k, eu_)[0], peso=int(sum(c.values()))))
    return out


def _e_gente(p, x):
    """a pessoa é o que o preparo pede? pelo povo, pelo papel ou pela mão"""
    m = p.get('maestria') or {}
    return x in (p.get('povo'), p.get('papel')) or dict(caçador=m.get('caça', 0) >= 4, druida=p.get('tradicao') == 'verde', fé=p.get('tradicao') == 'fé' or p.get('papel') == 'sacerdote', letra=p.get('papel') in ('escriba', 'mago', 'sacerdote', 'encantador') or p['atributos'].get('Inteligência', 0) >= 60,
                                                        pescador='pesca' in str(p.get('sobre') or ''), barqueiro='barc' in str(p.get('sobre') or '')).get(x, False)


def pede_gente(E, eu_, k):
    """os destinos (ermo ou masmorra) a que `k` vai a soldo de `eu_` por ser quem o lugar pede: o `com:` de um preparo que ele já leu, ou o olho de uma masmorra onde já desceu"""
    D = []
    for x in conhece(E, eu_):
        if grau(E, eu_, x) in ('regra', 'senhor') and lid(E, x) and any(_e_gente(_p(E, k), w) for y in TT.PREPARO[x] if y.startswith('com:') for w in y[4:].split('|')):
            D += [lid(E, x)] + ([_outra(E, lid(E, x))] if x == 'passo' else [])
    return D + (_chama('passado', 'pede_olho', None, E, eu_, k) or [])


def confere(E, pid, k, letras, com=(), gasta=True):
    """confere os preparos que ele disse: (as letras que valem, [o que falta], os efeitos do que se gasta, quem fica na boca, blocos a mais)"""
    import ceu, gente, estado
    P = TT.PREPARO[k]; ok = ''; falta = []; ef = []; fora = []; mais = 0; g = [pid] + [c for c in com if c != pid]; carga = dict(_p(E, pid).get('carga') or {}); bl = E['relogio']['bloco']; l = lid(E, k) or _p(E, pid)['lugar']
    for x in dict.fromkeys(letras):
        i = 'abc'.find(x)
        if i < 0 or i >= len(P): falta.append(f'"{x}" não é preparo dali'); continue
        y = P[i]; c, _, r = y.partition(':'); c = c.strip(); r = r.strip(); q = True; porque = T_[k]['prep'][i]
        if c == 'diz': mais += int(r or 0) if len(g) > 1 else 0      # `diz:n`: combinar com os outros leva n blocos; sozinho, não há com quem
        elif c == 'papel':
            T1 = dict((_p(E, pid).get('marca') or {}).get('terras') or {}); n = int(r); q = T1.get('papel', 0) >= n
            if q and gasta: ef.append(['pessoa', pid, 'marca.terras', 'poe', dict(T1, papel=T1['papel'] - n)])
            if not q: porque += f" ({_un(n, 'folha')} de papel, e ele tem {T1.get('papel', 0)})"
        elif c == 'fica':
            n = int(r.split()[0]); L = [z for z in reversed(g) if z != pid and z not in fora and ('afeto' not in r or gente.afeto(E, z, pid)[0] >= 40)]; q = len(L) >= n; fora += L[:n] if q else []
        elif c in ('com',):
            q = any(gente.afeto(E, z, pid)[0] >= int(r.split()[1]) for z in g if z != pid) if r.startswith('laço') else any(_e_gente(_p(E, z), w) for z in g for w in r.split('|'))
        elif c == 'sem':
            I = _itens(E, g)
            q = not any(it.get('forma') in r.split('|') or (it.get('familia') in r.split('|') and it.get('uso')) for it in I) if r == 'machado|serrote' else not any(it.get('tipo') == 'arma' and it.get('uso') for it in I) if r == 'arma' else not any(f['magia'] for f in ficha(E, g)) if r == 'encanto' \
                else ceu.nome(E, l) != 'vento' if r == 'vento' else sum((_p(E, z).get('carga') or {}).get('tocha', 0) for z in g) == 0 if r == 'luz' else sum(carga.values()) <= 20 if r.startswith('carga') else True
        elif c == 'tem':
            if r.startswith('madeira'): q = any(b.startswith('madeira') and n >= 1 for b, n in carga.items()) or any(it.get('familia') in ('lança', 'alabarda') or it.get('forma') == 'cajado' for it in _itens(E, [pid]))
            elif r.startswith('arma'): q = any(it.get('tipo') == 'arma' and it.get('uso') and not (it.get('encanto') or it.get('encantada')) for it in _itens(E, [pid]))
            elif r.startswith('1 marca'): import caderno; q = bool(_chama('passado', 'leu_alguma', None, E, pid, (segredo('ONDE').get(k) or {}).get('boca', ('',))[0])) or caderno.sabe(_p(E, pid), chave(E, k, 'casa'))
            elif r.startswith('alguém'): o = _outra(E, l); vs = set((E['lugares'].get(o) or {}).get('vizinhos') or []); q = any(z['estado'] == 'vivo' and z['lugar'] in vs and gente.afeto(E, w, pid)[0] >= 20 for w, z in E['gente'].items() if w != pid and z['lugar'] in vs)
            else: q = sum(carga.values()) >= 10
        elif c in ('ate', 'min'): q = len(g) <= int(r) if c == 'ate' else len(g) >= int(r)
        elif c == 'hora': q = bl in ESC if r == 'noite' else bl not in ESC if r == 'dia' else bl == int(r)
        elif c == 'sono': q = all(_p(E, z)['corpo'].get('sono', 0) <= 0 for z in g)
        elif c == 'prata':
            q = _p(E, pid)['moedas'] >= int(r); porque += '' if q else f" ({r} de prata, e ele tem {_p(E, pid)['moedas']})"; v = next((z for z in E['lugares'].get(l, {}).get('vizinhos') or [] if (E['lugares'].get(z) or {}).get('pop')), None); q = q and bool(v)
            if q: ef += [['pessoa', pid, 'moedas', 'soma', -int(r)], ['estoque', v, 'prata', 'soma', int(r)]]
        elif c.startswith('1 bloco'): mais += 1
        elif k == 'mar' and c == 'comida':                   # no mar é provisão, não presente: o dobro do que comem, e segue na carga
            q = carga.get('comida', 0) >= 2 * len(g)
            if not q: porque += f" ({2 * len(g)} de comida, e ele tem {carga.get('comida', 0)})"
        else:
            b, n = (y.rsplit(':', 1) if ':' in y else (y, '1')); n = int(n); q = carga.get(b, 0) >= n
            if q and gasta: carga[b] -= n; ef.append(['pessoa', pid, 'carga.' + b, 'soma', -n])
            if not q: porque += f" ({n} de {estado.nome_bem(b)}, e ele tem {carga.get(b, 0)})"
        if q: ok += x
        else: falta.append(f'{x}) {porque}: falta')
    return ok, falta, ef, fora, mais


def _custo(k, i):
    """o que aquele preparo gasta, para a página o dizer antes ('' se nada)"""
    import estado
    y = TT.PREPARO[k][i]; c, _, r = y.partition(':')
    if c == 'diz': return f'com os outros, {_bl(int(r))}' if r else ''
    if c.startswith('1 bloco'): return 'leva 1 bloco'
    if c == 'papel': return f"gasta {_un(int(r), 'folha')} de papel"
    if c == 'prata': return f'gasta {r} de prata'
    if k == 'mar' or c in ('fica', 'com', 'sem', 'tem', 'ate', 'min', 'hora', 'sono'): return ''
    b, n = y.rsplit(':', 1) if ':' in y else (y, '1'); return f'gasta {n} de {estado.nome_bem(b)}'
def _gastou(ef):
    """o que o preparo gastou, dito na saída"""
    import estado
    X = [f"{-e[4]} de {'prata' if e[2] == 'moedas' else estado.nome_bem(e[2][6:])}" for e in ef if e[0] == 'pessoa' and e[3] == 'soma'] + ['papel' for e in ef if e[2] == 'marca.terras']; return f'O preparo gastou {_e(X)}.' if X else ''
def _de_graca(k, n): return ''.join(x for x, m in TT.DE_GRACA.get(k, ()) if n <= m)
def _outra(E, l):
    """a outra boca do Passo, vista de `l`"""
    O = segredo('ONDE').get('passo') or {}; return O.get('outra') if l == O.get('host') else O.get('host')


def _ajudas(E, pid, k, pids):
    """(ferramenta com a essência da resposta, roupa que atravessa o perigo): cada uma vale um, se a área dona já existe"""
    m = _mod('materiais'); v = _mod('vestes'); c = m.colhe(E, pid) if m and hasattr(m, 'colhe') else {}; r = any(x in (c or {}) for x in T_[k]['resp']); w = 0
    if v and hasattr(v, 'passa') and k in TT.VESTE:
        try: w = v.passa(E, pids, TT.VESTE[k])
        except Exception: w = 0
        w = 1 if w and w != 'pobre' else 0
    return int(bool(r)), int(bool(w))


def _abre(E, pid, k, l, letras, com=()):
    """abre a ida: confere o preparo, gasta o que se gasta, escreve marca.terra. Devolve as linhas da boca do lugar"""
    import estado
    ok, falta, ef, fora, mais = confere(E, pid, k, letras, com); g = [c for c in com if c not in fora]; ja = [x for x in _de_graca(k, 1 + len(g)) if x not in ok]; ok = ''.join(sorted(ok + ''.join(ja))); falta = [x for x in falta if x[:1] not in ja]; r, w = _ajudas(E, pid, k, [pid] + g); s = grau(E, pid, k) == 'senhor'; gastou = _gastou(ef)
    t = dict(k=k, lid=l, conta=0, folga=(len(ok) + r + w + s) if k in TT.CONTA else 0, blocos=0, preparo=ok, resp=r, veste=w, senhor=int(s), com=list(com), na_boca=fora, desde=estado.agora(E), limpa=1, fora={})
    if k == 'caldeiras' and _despertar(E) >= segredo('CALDEIRAS').get('um', 999): t['conta'] = 1
    if k == 'caldeiras' and 'a' in ok: t['monte'] = 1
    if k == 'posto' and lugar(E, k).get('aberta'): t['aberta'] = lugar(E, k)['aberta']
    L = [f"NA BOCA: {T_[k]['nome']}."]; g0 = grau(E, pid, k)
    ef += [['pessoa', pid, 'marca.terra', 'poe', t]] + [y for q in [pid] + list(com) for y in pagina_ef(E, q, k, 'visto')]
    _ap(E, _tipo(E, pid), ef, f"{_nm(E, pid)} chega à boca de um lugar com regra: {T_[k]['nome']}", l, [pid] + list(com))
    if g0 in ('', 'boato'): L.append(f"{_cap(T_[k]['sinais'][0])}; {T_[k]['sinais'][1]}.")
    L.append(f"{_cap(TT.MEDE[k])}. Cobra sempre: {TT.CUSTA[k]}.")
    X = [x for x in ok if x not in ja or grau(E, pid, k) in ('regra', 'senhor')]
    if X: L.append('Preparo que vale: ' + _e(T_[k]['prep']['abc'.index(x)] for x in X) + '.')
    if len(X) < len(ok): L.append('Alguma coisa no modo como eles vêm já ajuda, e ninguém sabe dizer o quê.')
    if gastou: L.append(gastou)
    if falta: L.append('Não vale: ' + ' · '.join(falta) + '.')
    if fora: L.append(f"Na boca {'fica' if len(fora) == 1 else 'ficam'} {_e(_nm(E, x) for x in fora)}.")
    if r or w: L.append('Ajuda: ' + _e(x for x, y in (('a ferramenta tem a essência certa', r), ('a roupa é a certa', w)) if y) + '.')
    if s: L.append('Ele conhece o lugar: os outros pisam onde ele pisa.')
    if not grau(E, pid, k) in ('regra', 'senhor'): L.append(f"O que serve de preparo: ? (`terras.py olha {k}`: 1 bloco, sem risco{_olha_pct(E, pid)}).")
    at = _atos(k, t); L.append(f"Dá para: `caca.py segue`, `caca.py volta`" + (f", `terras.py faz {k} {'|'.join(at)}`" if at else '') + '.') if _saida(E, pid) else L.append(f"Dá para: `terras.py faz {k} {'|'.join(at)}`.")
    if k == 'areia': L.append(_mare(E))
    if k == 'posto' and t.get('aberta'): L.append('A porta está aberta. ' + _passagem(E))
    if k == 'terceiro' and (R := _mod('reinos')) and getattr(R, 'crime', None) and len(_bancada(E, pid)) < 2: L.append('Ninguém da Bancada responde por ele: aqui, o primeiro golpe já é crime de Grundar.')
    if (x := chances(E, pid)): L.append(x)
    if mais: _passa(E, pid, mais, f"{_nm(E, pid)} {'chega por outro caminho' if k == 'casal' else 'combina com os outros, na boca'}"); L.append(f"{'O outro caminho leva' if k == 'casal' else 'Combinar leva'} {_bl(mais)}.")
    return L


def _olha_conta(E, pid):
    """(o atributo, a mão) do teste de `olha`"""
    p = _p(E, pid); return max(('Percepção', 'Sabedoria'), key=lambda y: p['atributos'].get(y, 0)), (p.get('maestria') or {}).get('coleta', 0)
def _olha_pct(E, pid):
    a, mao = _olha_conta(E, pid); return f'; entender: {_pct(E, pid, a, TT.OLHA, mao)}%'
def _tipo(E, pid): import estado; return 'cacar' if _saida(E, pid) else 'masmorra' if estado.descida(E, pid) else 'viagem' if estado.viagem(E, pid) else 'esperar'
def _despertar(E):
    x = _oc(E).get('despertar') or 0; return x if isinstance(x, (int, float)) else x.get('n', 0) if isinstance(x, dict) else 0
def _passa(E, pid, n, texto, dorme=None, esforco='leve'):
    import ato
    if not n: return None
    ja = pid in TRABALHA; TRABALHA.add(pid)      # o bloco que o próprio lugar passa conta uma vez: quem o pediu dá o passo da regra (com a bancada armada, _calor_conta contaria outro)
    try: return ato.passa(E, pid, n, _tipo(E, pid), esforco=esforco, dorme=dorme, texto=texto, para=False, com=[c for c in _companhia(E, pid) if c != pid])[1]
    finally: ja or TRABALHA.discard(pid)


def _cena(E, pid, t, **mais):
    import fila, ceu, estado
    k = t['k']; g = [q for q in ficha(E, _companhia(E, pid)) if q['id'] not in (t.get('na_boca') or [])]; d = DadoMesa(E, pid, k); t = {x: (dict(y) if isinstance(y, dict) else list(y) if isinstance(y, list) else y) for x, y in t.items()}
    c = dict(neblina=ceu.nome(E, t['lid']) == 'neblina' if t['lid'] in E['lugares'] else False, peso=g[0]['peso'], picareta=g[0]['picareta'] and (_saida(E, pid) or {}).get('quer') == 'coleta', rastros=lugar(E, 'casal').get('rastros', 0))
    if k == 'vela': ds = estado.descida(E, pid) or {}; c['luz'] = (ds.get('luz') or {}).get('tipo') == 'tocha'; c['trabalho'] = 0; t['ar'] = _ar(E)
    if k == 'terceiro': c['mais'] = lugar(E, k).get('mais', 0)
    if k == 'caldeiras' and _p(E, pid)['lugar'] == t['lid']: c['sai'] = '`terras.py faz caldeiras sair`'
    if k == 'boca': c['foi'] = lugar(E, k).get('foi') or []; Q = [q for q in _companhia(E, pid) if q != pid and q in (t.get('na_boca') or [])]; c['corda'] = max(ficha(E, [pid] + Q)[1:], key=lambda q: q['laco'], default=None)
    if k == 'caldeiras': c['obra'] = sum(q for o in (E['itens'].get('obras') or {}).values() if o.get('lugar') == t['lid'] and o.get('quem') == pid for b, q in (o.get('gasta') or o.get('materia') or {}).items() if str(b).startswith('metal') and isinstance(q, (int, float)))
    if k == 'cratera' and (x := lugar(E, k)).get('lei') and x['lei'][1] == pid: c['lei'] = x['lei'][0]; c['chegou'] = (x.get('chegou') or [None])[0]; t.pop('recebeu', None)
    if k == 'campo':
        c['contra'] = lugar(E, k).get('contra')
        if lugar(E, k).get('contado'): t['calmo'] = 1        # já ouviram quem venceu, e deitaram-se: ninguém pergunta mais
    if k == 'posto': c['calado'] = lugar(E, k).get('cala', 0) > _dia(E); c['rendido'] = -segredo('RENDIDO').get('numero', 0) if oc(E, 'rendido') else 0
    C = Cena(k, t, g, d, bl=E['relogio']['bloco'], lua=_lua(E), c={**c, **mais}); return C
def _lua(E): import fila; return 'cheia' if _dia(E) % 28 in (0, 1) else fila.lua(E)
def _ar(E):
    """o ar da galeria agora: volta sozinho nos blocos em que não há ninguém"""
    import estado
    x = lugar(E, 'vela').get('ar') or [TT.VELA['ar'], 0]; return min(TT.VELA['ar'], x[0] + TT.VELA['volta'] * max(0, estado.agora(E) - x[1] - 1)) if x[1] else TT.VELA['ar']


def _cat(nome):
    """a categoria da matéria de nome: a da área 1, se ela existe; senão a da tabela daqui"""
    m = _mod('materiais'); f = getattr(m, 'cat', None) if m else None
    try: return f(nome) if callable(f) else TT.CAT_DA.get(nome, 3)
    except Exception: return TT.CAT_DA.get(nome, 3)
def ano_cheio(E, nome):
    """os lugares largam uma Lendária por ano, e não mais: o dia da última, se `nome` é outra e o ano ainda não passou; senão None"""
    d = oc(E, 'lendaria'); return d if d is not None and _dia(E) - d < TT.LENDARIA['dias'] and _cat(nome) == TT.LENDARIA['cat'] else None
def _tudo_dele(E, pid):
    """no Buraco com a lei fechada que ele mesmo escreveu, tudo é dele: cada grupo que chega se encara, e é isso que se paga em vez do ano"""
    x = lugar(E, 'cratera').get('lei'); return bool(x and x[0] == 'fechada' and x[1] == pid)
def ano_ef(E, nome): return [oc_ef('lendaria', _dia(E))] if _cat(nome) == TT.LENDARIA['cat'] else []
def ano_diz(d): return f'O mundo larga uma coisa destas por ano, e a última veio no Dia {d}.'
def _bem(E, nome):
    """a chave de carga do que o lugar dá: a matéria comum como é; a de nome próprio, só quando a área 1 a conhece"""
    import estado
    if ':' in nome: return nome
    b = f'{nome}:{_cat(nome)}'; return b if estado.bem_do_mundo(E, b) else None
def _marca_ef(E, pid, nome, n):
    """o que a área das matérias anota de cada unidade que chega à mão: o dia em que saiu do chão (o que apodrece conta daí) e quem já cobiça"""
    M = _mod('materiais_mundo')
    if not M or ':' in nome or nome not in M.TM.MATERIAL: return []
    return [['mundo', 'oculto', f'cru/{pid}.{nome}', 'poe', [list(x) for x in (M._r(E, f'cru/{pid}') or {}).get(nome, [])] + [[_dia(E), n]]]] + M.cobica_ef(E, pid, nome, n)
def nao_tira(E, l, nome):
    """(materiais_mundo.pode_tirar) a coisa que só sai de dentro do lugar com regra, ou a do ano que já saiu: a recusa, ou None"""
    if not vale(E): return None
    if (l, nome) in segredo('RECANTO_DE'): return 'não se acha andando ali por cima: só lá de dentro'
    if l == lid(E, 'cratera') and lugar(E, 'cratera').get('lei'): return 'no buraco tira-se pela lei dele: `terras.py faz cratera tirar MATÉRIA`'      # um caminho só: o teto do que sai dali conta tudo
    return ano_diz(x) if nome in TT.CAT_DA and (x := ano_cheio(E, nome)) is not None else None
def tirou_ef(E, nome): return ano_ef(E, nome) if vale(E) and nome in TT.CAT_DA else []
NAO_SABE = 'Está ali, e ele não sabe tirar: ninguém lhe ensinou ainda o que aquilo é.'
def _ano_nao(E, pid, nome, k=None):
    """o porquê de o ano não deixar sair mais desta matéria, ou None. No Buraco com a lei fechada dele saem até duas Lendárias ao todo, e elas ocupam a vaga do ano"""
    if k == 'cratera' and _tudo_dele(E, pid) and _cat(nome) == TT.LENDARIA['cat']:
        n = lugar(E, k).get('lend', 0)
        if n >= TT.CRATERA['lendarias']: return 'O buraco já deu as duas que um só leva dali.'
        if n: return None
    x = ano_cheio(E, nome); return None if x is None else ano_diz(x)
def _lei_nao(E, pid):
    """o porquê de a lei do buraco não o deixar tirar, ou None"""
    r = lugar(E, 'cratera'); lei = r.get('lei')
    if not lei: return None
    if lei[0] == 'fechada': return None if lei[1] == pid else 'A lei é fechada: quem tira, briga. `terras.py faz cratera dividir` quebra a lei, e tudo o que ela segurava.'
    if pid not in (r.get('levou') or []): return None
    return 'Uma por grupo, diz a lei, e a dele já saiu.' if lei[1] != pid else 'Uma por grupo: foi ele que o disse, em voz alta, e a dele já saiu.'
def _sabe_cat(E, pid, m):
    """sabe de que categoria é? Sem a área 1, sim; com ela, só quem já a riscou, e o número exato a diria aos outros"""
    M = _mod('materiais_mundo'); return not M or m not in M.TM.MATERIAL or not _bem(E, m) or M._sabe_cat(E, pid, m)
def _tira_conta(E, pid, m, cat=None):
    """(o atributo, o número, a mão) do bloco de `tirar` esta matéria"""
    return 'Percepção' if m in TT.TIRA['planta'] else 'Força', TT.TIRA['contra'][min(7, cat or _cat(m))], (_p(E, pid).get('maestria') or {}).get('coleta', 0)
def _pct(E, pid, atr, contra, mais=0):
    """a chance, em %, do teste que o teste.rola vai fazer: os mesmos dados, o mesmo bônus, a mesma pena"""
    import tabelas as T, corpo, estado
    p = _p(E, pid); v = p['atributos'][atr]; return round(100 * T.chance_teste(contra - T.bonus(v) - corpo.pena(p, estado.agora(E)) - mais, v))
def chances(E, pid):
    """a chance de cada dado que um ato dele pode pedir onde está, dita antes de ele rolar; '' se nenhum (os golpes do lugar não são ato dele)"""
    import estado
    t = _t(E, pid)
    if not t or t.get('luta'): return ''      # com a luta do lugar aberta, ato nenhum se faz
    k = t['k']; L = []
    if k == 'areia' and not t.get('largou'):
        C = _cena(E, pid, t); c = C.chefe()['id']; x = lambda f: f"{_pct(E, c, 'Agilidade', _areia_contra(C, f))}%"
        if t.get('faixa'): L.append(f"Voltar agora, com esta carga (`faz areia volta`): {x(t['faixa'])}.")
        else: L.append('Voltar a tempo, com esta carga: ' + ', '.join(f"{dict(perto='de perto', meio='do meio', longe='de longe', quarta='da quarta')[f]} {x(f)}" for f in TT.AREIA['faixas'] if f != 'quarta' or C.lua == 'cheia') + '.')
    if k == 'posto' and not t.get('aberta'):
        C = _cena(E, pid, t); Q = [(a, *_posto_teste(C, a)) for a in ('senha', 'verdade', 'enganar', 'pedir') if a != 'verdade' or not C.c.get('calado')]
        L.append('Chance: ' + ' · '.join(f"{a} {_pct(E, q['id'], atr, n)}%" for a, q, atr, n in Q) + '.')
    def diz(rotulo, q, atr, contra): L.append(f"{rotulo}: {_pct(E, q['id'] if isinstance(q, dict) else q, atr, max(5, contra))}%.")
    fora = lambda como: [q for q in C.g if C.t['fora'].get(q['id'], [''])[0] == como]
    if k in ('fundo', 'terceiro', 'lingua', 'colo', 'boca', 'cratera'):
        C = _cena(E, pid, t); c = C.chefe()
    if k == 'fundo' and not t.get('fim'):
        alto = [q for q in C.g if q is not c]
        if not fora('fundo'): diz('Ouvir o próximo toque (`faz fundo descer`)', c, 'Vontade', TT.FUNDO['toques'][min(2, t.get('toque', 0))] - _fundo_tira(C))
        elif alto: diz('Descer por ele (`faz fundo buscar`)', max(alto, key=lambda x: (x.get('laco', 0), x['atr'].get('Vontade', 0))), 'Vontade', TT.FUNDO['busca'] - _fundo_tira(C) // 2)
    if k == 'terceiro' and not t.get('caiu'):
        q = max(C.dentro(), key=lambda x: x['atr'].get('Percepção', 0) + (10 if x.get('povo') == 'anão' else 0)); diz('Ouvir a pedra (`faz terceiro escutar`)', q, 'Percepção', TT.TERCEIRO['anao' if q.get('povo') == 'anão' else 'escuta'] - C.desc)
    if k == 'lingua' and fora('preso') and not C.dentro(): diz('Subir a fenda sozinho (`faz lingua descer`)', fora('preso')[0], 'Força', TT.CONTRA - C.desc)
    if k == 'colo':
        if fora('enterrado') and not C.dentro(): diz('Cavar de dentro (`faz colo cavar`)', fora('enterrado')[0], 'Força', TT.COLO['cava'] - C.desc)
        if _noite(E) and t.get('flor') != _dia(E):
            n = estado.sorte_fixa(E, f'terras|rivais|{_dia(E)}').randint(*TT.COLO['rivais'])
            diz('Na flor, `gestos vez`', pid, 'Empatia', TT.COLO['gestos'] - C.desc); diz('`gestos metade`', pid, 'Empatia', TT.COLO['gestos'] - C.desc - 4); diz('`gritar`', pid, 'Vontade', TT.COLO['gestos'] + 2 * n)
    if k == 'boca' and t.get('pat', 0) >= 3 and not fora('poco'): diz('No último patamar, lembrar quem está na corda', _na_corda(C) or c, 'Vontade', TT.BOCA[3]['contra'] - C.desc - (TT.DESCONTO if C.tem('b') else 0))
    if k == 'cratera' and C.c.get('lei') == 'fechada': diz('Fazer cada grupo que chega dar meia-volta', c, 'Vontade', TT.CRATERA['medo'] - C.desc)
    if k == 'calada' and (_p(E, pid).get('carga') or {}).get('remédio', 0) >= 1 and any(f.get('grave') for x in _companhia(E, pid) for f in _p(E, x).get('feridas') or []): diz('Costurar (`faz calada costurar`)', pid, 'Inteligência', TT.CALADA['costura'])
    if k == 'campo' and not lugar(E, k).get('contado') and (E['relogio']['bloco'] in ESC or t.get('perg')): diz('Mentir o empate (`faz campo quem_venceu empate`)', pid, 'Carisma', TT.CAMPO['mente'] - TT.DESCONTO * ('a' in (t.get('preparo') or '')))
    if k in TIRAM and k != 'colo':
        V = (E['lugares'].get(t['lid']) or {}).get('veios') or {}; M = [m for m in V if V[m] >= 1 and m in T_[k]['da'] and _bem(E, m)]; nao = {m: (k == 'cratera' and _lei_nao(E, pid)) or _ano_nao(E, pid, m, k) for m in M}
        P = sorted({_pct(E, pid, a, n, m_) for m in M if not nao[m] for a, n, m_ in ([_tira_conta(E, pid, m)] if _sabe_cat(E, pid, m) else [_tira_conta(E, pid, m, c) for c in (1, 2, 3, 4, 5)])})
        if P: L.append(f"Tirar daqui (`faz {k} tirar MATÉRIA`): {P[0]}%{f' a {P[-1]}%' if len(P) > 1 else ''} por bloco.")
        elif M: L.append(f'Tirar daqui, agora não. {nao[M[0]]}')
    if pid in (t.get('fora') or {}): L = [x for x in L if any(y in x for y in ('cavar', 'descer', 'buscar', 'patamar'))]      # preso fora, só isso ele faz
    if L: L.insert(0, 'Com o corpo de agora (o cansaço do bloco pode baixar):')
    return ' '.join(L)


def _tira_ef(E, pid, l, nome, n=1, veio=True):
    """(os efeitos de tirar `n` da matéria de nome deste lugar, a frase). Sem veio ou sem quem saiba tirar, nada sai"""
    import estado
    b = _bem(E, nome); V = (E['lugares'].get(l) or {}).get('veios') or {}
    if veio and ':' not in nome and V.get(nome, 0) < n: return [], 'Não há mais.'
    if not b: return [], NAO_SABE
    return ([['lugar', l, 'veios.' + nome, 'soma', -n]] if veio and ':' not in nome else []) + [['pessoa', pid, 'carga.' + b, 'soma', n]] + _marca_ef(E, pid, nome, n) + ano_ef(E, nome), f"Fica com {n} de {estado.nome_bem(b, _p(E, pid))}."


def _morto_ef(E, k, q, l):
    """quem morre num lugar vira pista dele: o nome fica"""
    r = lugar(E, k); return _reg_ef(E, k, mortos=((r.get('mortos') or []) + [[_nm(E, q), _dia(E)]])[-6:]) if r else []


MATA_O_SEGUNDO = ('caldeiras', 'lingua', 'colo', 'calada', 'areia', 'passo')      # onde o golpe fere quem não aguenta: do segundo em diante, abaixo de um terço do PV, morre
def _por_um_fio(C):
    """depois do primeiro golpe, quem está abaixo de um terço do PV morre no seguinte: a tela o diz antes"""
    Q = [q['nome'] for q in C.g if not q.get('morto') and q['pv'] < TT.MORRE_ABAIXO] if C.k in MATA_O_SEGUNDO and C.t.get('golpes') and not C.c.get('saindo') else []
    return f"Com o PV que {_e(Q)} {'tem' if len(Q) == 1 else 'têm'}, o próximo golpe mata quem não o aguentar." if Q else ''
def _grava(E, pid, C, texto):
    """o que a cena disse, escrito no mundo num evento só; depois, o que abre coisa própria (luta, soterrado, sono de um mês). Devolve as linhas"""
    import estado, noticias, gente
    k = C.k; l = C.t['lid']; ef = []; L = list(C.dado.L) + list(C.L); depois = []; mort = []; reg = dict(lugar(E, k)); perdeu = {}
    for o in C.out:
        c = o[0]
        if c == 'aviso': ef += [y for q in C.g for y in pagina_ef(E, q['id'], k, 'regra') if y not in ef]
        elif c == 'pv': p = _p(E, o[1]); n = min(p['pv'] - 1 + perdeu.get(o[1], 0), round(o[2] * estado.pv_max(p))); n > 0 and (ef.append(['pessoa', o[1], 'pv', 'soma', -n]), perdeu.__setitem__(o[1], perdeu.get(o[1], 0) - n), L.append(f"  {_nm(E, o[1])} perde {n} de PV."))
        elif c == 'ferida': ef.append(['ferida', o[1], 'abre', 'tronco', o[2]])
        elif c == 'descura': ef.append(['pessoa', o[1], 'marca.curado', 'poe', None])
        elif c == 'morre': mort.append(o)
        elif c == 'dur':
            for it in _itens(E, [o[1]]):
                d = it.get('dur')
                if it.get('uso') and isinstance(d, list) and d[0] > 1 and (it.get('tipo') in ('arma', 'escudo') or it.get('material') in ('malha', 'placa')): v = max(1, d[0] + math.floor(d[1] * o[2])); ef.append(['item', it['id'], 'dur', 'soma', v - d[0]])
        elif c in ('perde', 'larga'):
            q = o[1] if len(o) > 1 else pid; cg = {b: n for b, n in (_p(E, q).get('carga') or {}).items() if n}; ef += [['pessoa', q, 'carga.' + b, 'soma', -n] for b, n in cg.items()]
        elif c == 'ganha': e, d = ([], 'Na mão não há nada: ' + ano_diz(x)[0].lower() + ano_diz(x)[1:]) if (x := ano_cheio(E, o[1])) is not None else _tira_ef(E, pid, l, o[1], o[2]); ef += e; L.append(d)
        elif c == 'metal': ef.append(['pessoa', pid, 'carga.' + o[1], 'soma', o[2]]); C.t['tirado'] = C.t.get('tirado', 0) + o[2]
        elif c == 'sono': ef.append(['pessoa', o[1], 'sono', 'soma', o[2]])
        elif c == 'cala': reg['cala'] = _dia(E) + TT.POSTO['cala']; ef += _reg_ef(E, k, reg)
        elif c == 'recebeu': reg.update(chegou=None, levou=(reg.get('levou') or []) + [o[1]]); ef += _reg_ef(E, k, reg)
        elif c == 'rastro': ef += _rastro(E, o[1], reg)
        elif c == 'leva_peca': ef += _leva(E, C, L)
        elif c == 'acha_areia': ef += _areia_acha(E, pid, l, o[1], L)
        elif c == 'sem_nome': ef += _sem_nome(E, pid, L)
        else: depois.append(o)
    if (x := _por_um_fio(C)): L.append(x)
    if k == 'vela': reg['ar'] = [C.t.get('ar', TT.VELA['ar']), estado.agora(E)]; ef += _reg_ef(E, k, reg)
    if C.t['golpes'] > (_t(E, pid) or {}).get('golpes', 0): ef += [y for q in C.g if not q.get('morto') for y in _sobe_pagina(E, q['id'], k) if y not in ef]
    if k == 'lingua' and not mort and C.t['blocos'] > (_t(E, pid) or {}).get('blocos', 0): e, d = _morto_do_gelo(E, pid, C.dado); ef += e; L += d
    for _, q, porque in mort: ef += [['pessoa', q, 'estado', 'poe', 'morto']] + _morto_ef(E, k, q, l)
    t = {x: y for x, y in C.t.items() if x not in ('disse_folga',) and y not in (None, '')}
    ef.append(['pessoa', pid, 'marca.terra', 'poe', None if any(m[1] == pid for m in mort) else t])
    if _t(E, pid) != t or len(ef) > 1: _ap(E, _tipo(E, pid), ef, texto, l if l in E['lugares'] else None, [q['id'] for q in C.g])
    if mort:
        n = _e(_nm(E, m[1]) for m in mort); e = noticias.nova(E, l, f"{n} não {'voltaram' if len(mort) > 1 else 'voltou'} {estado.de_nome(T_[k]['nome'])}", 2, ('morte', 'terras'), quem=pid) if l in E['lugares'] else []; _ap(E, 'variedade', e, 'a notícia de quem não voltou', l)
    for o in depois: L += _depois(E, pid, C, o) or []
    if (k == 'areia' and (_t(E, pid) or {}).get('faixa') or not C.c.get('saindo') and (k in ('fundo', 'cratera', 'boca') and C.t['blocos'] or k in ('lingua', 'colo') and C.t['fora'] or k == 'campo' and C.t.get('perg'))) and (x := chances(E, pid)): L.append(x)
    return L


def _depois(E, pid, C, o):
    c = o[0]
    if _p(E, pid)['estado'] != 'vivo': return []
    if c == 'luta': return _luta(E, pid, o[1])
    if c == 'soterra':
        f = getattr(parte('veios'), 'soterra', None); ids = o[1]
        if f and ids:
            _ap(E, 'cacar', [['pessoa', pid, 'marca.terra', 'poe', dict(_t(E, pid), fora={})]], 'o teto caiu', C.t['lid'], [pid]); return list(f(E, pid, C.t['lid'], ids, cat=2) or [])
        L = []                                              # sem a outra parte: a companhia cava ali mesmo, e o ar é contado
        for q in ids:
            n = max(1, len(_companhia(E, pid)) - len(ids)); b = math.ceil(9 / n / 4); _passa(E, pid, min(6, b), 'cavam a galeria caída', esforco='pesado'); L.append(f"Cavam {_bl(min(6, b))}, e {_nm(E, q)} sai cinzento de pó.")
        t = _t(E, pid); _ap(E, 'cacar', [['pessoa', pid, 'marca.terra', 'poe', dict(t, fora={})]], 'cavaram', C.t['lid'], [pid]) if t else None; return L
    if c == 'dorme': return _dorme(E, pid, o[1])
    if c == 'cruza': return _cruza(E, pid, o[1])
    if c == 'troca': return _troca_poco(E, pid, o[1])
    if c == 'sino': return _sino(E, pid, o[2])
    return []


def _leva(E, C, L):
    """o monte na boca, sem ninguém: uma peça some (vai para o caixa do povoado vizinho, onde alguém a vendeu)"""
    I = [it for it in _itens(E, [q['id'] for q in C.g]) if it.get('tipo') in ('arma', 'escudo', 'armadura') and it.get('cat', 0) <= 2]
    if not I: return []
    it = C.dado._r('peca').choice(sorted(I, key=lambda x: x['id'])); v = next((x for x in E['lugares'][C.t['lid']].get('vizinhos') or [] if (E['lugares'].get(x) or {}).get('pop')), None)
    if not v: return []
    L.append(f"Quando voltam ao monte, falta {it['nome']}. Há pegada de um só, descalço.")
    return ([['item', it['id'], 'uso', 'poe', None]] if it.get('uso') else []) + [['item', it['id'], 'dono', 'poe', None], ['item', it['id'], 'onde', 'poe', v], ['item', it['id'], 'historia', 'junta', f"Dia {_dia(E)}: sumiu de um monte de ferro, na serra, e foi vendida"]]


def _areia_acha(E, pid, l, faixa, L):
    import estado
    r = estado.sorte(E, f'terras|areia|{pid}|que'); V = (E['lugares'].get(l) or {}).get('veios') or {}
    if faixa == 'quarta' and V.get('âmbar-de-véspera', 0) >= 1 and ano_cheio(E, 'âmbar-de-véspera') is None: e, d = _tira_ef(E, pid, l, 'âmbar-de-véspera'); L.append(f'Entre duas pedras cortadas à mão, uma resina com um bicho dentro. {d}'); return e
    if faixa in ('longe', 'quarta') and V.get('amieiro-afogado', 0) >= 1 and r.random() < .5: e, d = _tira_ef(E, pid, l, 'amieiro-afogado'); L.append(f'Um tronco preto, de pé na areia. {d}'); return e
    b, n = ('madeira:1', 1) if faixa != 'perto' and r.random() < .4 else ('madeira:0', {'perto': 1, 'meio': 2}.get(faixa, 3)); L.append(f"Resto de navio: {n} de {estado.nome_bem(b)}."); return [['pessoa', pid, 'carga.' + b, 'soma', n]]


def _fica_ef(E, q, k, l, como, dias, **mais):
    """alguém fica para trás: o lugar o segura até o prazo, e quem volta ali o tira (`faz K buscar PID`)"""
    return [['pessoa', q, 'marca.some', 'poe', dict(onde=l, terra=k)], oc_ef('fica/' + q, dict(k=k, lid=l, como=como, desde=_dia(E), ate=_dia(E) + dias, **mais))]
def ficou(E): return {x[len('terras/fica/'):]: v for x, v in _oc(E).items() if x.startswith('terras/fica/') and isinstance(v, dict)}
def _solta_ef(E, q): return [oc_ef('fica/' + q, None)] + ([['pessoa', q, 'marca.some', 'poe', None]] if isinstance((_p(E, q).get('marca') or {}).get('some'), dict) and _p(E, q)['marca']['some'].get('terra') else [])


PRAZO = dict(preso=2, enterrado=0, caido=0, fundo=0, poco=3, soterrado=3, refem=30, dorme=30)      # dias que se aguenta sem que ninguém volte
def sai(E, pid, l):
    """a saída do lugar (o ponto ermo.sai, e quem sai de outro jeito): o que o lugar cobra na porta. dict(L, mais=blocos a mais na volta, fica=True se ele ainda não saiu)"""
    import estado
    t = _t(E, pid)
    if not t: return None
    k = t['k']; C = _cena(E, pid, t); L = []; mais = 0
    presos = [q for q in C.g if q['id'] in C.t['fora']]
    if k == 'colo' and presos and C.dentro(): _passa(E, pid, 1, 'cavam a neve'); _cava(C); presos = [q for q in C.g if q['id'] in C.t['fora']]
    if k == 'vela' and presos and C.dentro(): passo(C, 'arrastar'); presos = []
    if k in ('areia', 'mata') : passo(C, 'sai')
    eu_ = C.chefe(); refem = [q for q in C.g if C.t['fora'].get(q['id'], [''])[0] == 'refem']; presos = [q for q in C.g if q['id'] in C.t['fora'] and q not in refem]
    if presos and not C.t.get('deixa'):
        C.t['deixa'] = 1; L += _grava(E, pid, C, f'{_nm(E, pid)} para na saída'); como = 'Ele' if presos[0] is eu_ else _e(q['nome'] for q in presos)
        saida_ = dict(lingua='descer', colo='cavar', fundo='buscar', boca='buscar', vela='arrastar').get(k)
        return dict(L=L + [f"{como} não sai daqui assim." + (f" `terras.py faz {k} {saida_}`" if saida_ else '') + ('' if presos[0] is eu_ else f"; ou `volta` outra vez, e {'fica' if len(presos) == 1 else 'ficam'}: " + (f"há {d} dias para voltar por {'ele' if len(presos) == 1 else 'eles'}." if (d := PRAZO.get(C.t['fora'][presos[0]['id']][0], 2)) else f"quem {'o' if len(presos) == 1 else 'os'} deixa ali agora {'o deixa morto' if len(presos) == 1 else 'os deixa mortos'}."))], fica=True)
    if eu_ in presos: L += _grava(E, pid, C, 'não sai'); return dict(L=L + ['Ele não sai daqui assim.'], fica=True)
    if k == 'mata': mais = max(0, min(TT.MATA['volta'], C.t.get('div', 0) - C.t.get('paga', 0) - 2 * len(C.t.get('preparo') or '')))
    if C.t.get('monte'): L.append('Cada um pega o seu do monte.')
    C.c['saindo'] = 1; L += _grava(E, pid, C, f"{_nm(E, pid)} sai {estado.de_nome(T_[k]['nome'])}"); t = _t(E, pid)
    if not t: return dict(L=L, mais=0)
    if k == 'casal' and (e := _alguem_conta(E, pid, C, L)): _ap(E, _tipo(E, pid), e, 'alguém dos seus conta do Casal', l, [pid])
    ef = [['pessoa', pid, 'marca.terra', 'poe', None]] + (pena := _pena_ef(E, pid, t)); s = _saida(E, pid)
    if pena: x = pena[0][4]; L.append(f"A pena começa agora: detido {estado.em(E, x['onde'])} até o Dia {x['ate']}. Fala e trabalha ali, e não parte (`reinos.py solta`: por fiador, por fuga ou pela pena).")
    for q in presos + refem:
        como = t['fora'][q['id']][0]; d = PRAZO.get(como, 2); x = q['id']
        if x == pid: ef += [oc_ef('fica/' + x, dict(k=k, lid=l, como='refem', desde=_dia(E), ate=_dia(E) + TT.MATA['dias'], paga=t.get('paga_dobro', 12)))]; continue
        if s: s = dict(s, com=[c for c in s.get('com') or [] if c != x]); ef += [['pessoa', x, 'marca.caca', 'poe', None]]
        ef += _fica_ef(E, x, k, l, como, d, **({'paga': t.get('paga_dobro', 12)} if como == 'refem' else {}))
    if s and s != _saida(E, pid): ef.append(['pessoa', pid, 'marca.caca', 'poe', s])
    if t.get('blocos', 0) >= 1 and t.get('limpa') and not t.get('golpes'):
        r = lugar(E, k); idas = dict(r.get('idas') or {}); idas[pid] = idas.get(pid, 0) + 1; ef += _reg_ef(E, k, idas=idas)
        if idas[pid] == TT.SENHOR: ef += pagina_ef(E, pid, k, 'senhor'); L.append(f"Três idas inteiras: {_nm(E, pid)} já anda ali como quem é da casa. Os outros pisam onde ele pisa.")
    _ap(E, _tipo(E, pid), ef, f"{_nm(E, pid)} deixa {T_[k]['nome']} para trás", l, [pid] + [q['id'] for q in presos + refem])
    if pid in [q['id'] for q in refem]: return dict(L=L + _enraizado(E, pid), fica=True)
    if mais: L.append(f"O caminho de volta não é o da ida: {_bl(mais)} a mais.")
    return dict(L=L, mais=mais)


def _enraizado(E, pid):
    """o próprio jogador ficou: ou paga com o que tem, ou dorme até que alguém que o queira o venha buscar"""
    return ['Ele não se levanta: há raiz no pulso. `terras.py faz mata deixar PEÇA|BEM` paga (o dobro do que se devia), ou `terras.py faz mata dormir`: quem gosta dele o procura.']


def nao_parte(E, pid):
    """o detido não parte: a estrada e o cais já o seguram (reinos_vida); o ermo, a masmorra e o barco também. A mesma frase, ou None"""
    R = _mod('reinos'); V = R.parte('vida') if R else None; x = V._detido(E, pid) if V else None
    return V._recusa(E, pid, None, x['onde']) if x else None
def _pena_ef(E, pid, t):
    """a pena que esperava em cima (a do Terceiro Sino) começa no dia em que ele sobe, inteira"""
    x = (t or {}).get('pena'); d = _dia(E); ja = (_p(E, pid).get('marca') or {}).get('detido') or {}
    if not x or _p(E, pid)['estado'] != 'vivo' or (ja.get('ate') or 0) >= d + x['ate'] - x['desde']: return []
    return [['pessoa', pid, 'marca.detido', 'poe', dict(x, desde=d, ate=d + x['ate'] - x['desde'])]]


# ---------- os pontos: o ermo, a coleta, a sala, a descida ----------
@G.em('ermo.terra')
def _terra(E, pid, ermo, quer, alvo, rec, letras):
    """antes de sair: o recanto existe para ele? o que se pede só sai lá de dentro? Terra com regra vai sempre devagar"""
    if not vale(E): return None
    m = str(alvo or '').partition(':')[0]
    if (x := nao_parte(E, pid)): return dict(recusa=x)
    if quer == 'coleta' and m in TT.CAT_DA and (x := _ano_nao(E, pid, m, regra(E, ermo))): return dict(recusa=x)
    if rec:
        k = achado(E, pid, rec)
        if k and fim_diz(E, k) and ermo in (lid(E, k), _outra(E, lid(E, k)) if k == 'passo' else None): return dict(recusa=f'{_cap(T_[k]["nome"])}: {fim_diz(E, k)[0].lower() + fim_diz(E, k)[1:]} Vai-se ali como a qualquer ermo.')
        if not k or not recanto(k) or lid(E, k) not in (ermo, None if k != 'passo' else _outra(E, ermo)) or not regra(E, ermo, k): return dict(recusa=f'"{rec}"? Ele não conhece nenhum lugar assim ali.')
        return dict(devagar=True, k=k)
    if quer == 'coleta' and (ermo, m) in segredo('RECANTO_DE'): return dict(recusa='Isso ele não acha andando ali por cima.')
    k = regra(E, ermo); return dict(devagar=True, k=k) if k else None


def fim_diz(E, k, chega=False):
    """o que ficou de um lugar que já não é o que era: a linha da página, ou (`chega`) o que vê quem pisa ali; None se ele ainda manda"""
    d = lugar(E, k).get('fim'); x = _oc(E).get('mitica/lugar/caldeiras') if k == 'caldeiras' else None
    if not d and not x: return None
    d = d or (x.get('dia') if isinstance(x, dict) else None); a, b = TT.FIM[k]; return b if chega else (f'Acabou no Dia {d}: ' if d else 'Acabou: ') + a + '.'
def _ja_era(E, pid, l):
    """quem chega a um lugar que acabou vê o que ficou dele"""
    x = E['lugares'].get(l) or {}; return [fim_diz(E, k, True) for k in dict.fromkeys([(x.get('regra') or {}).get('k') if isinstance(x.get('regra'), dict) else None, *(x.get('recantos') or ())]) if k in T_ and fim_diz(E, k) and grau(E, pid, k)]


@G.em('ermo.entra', ordem=30)
def _entra_ermo(E, pid, l):
    if not vale(E): return []
    ficou_ = _ja_era(E, pid, l)
    if _viva(E, pid): return ficou_
    s = _saida(E, pid)
    if not s or s['ermo'] != l: return ficou_
    k = regra(E, l, s.get('recanto')) if s.get('recanto') else regra(E, l)
    return ficou_ + (_abre(E, pid, k, l, s.get('preparo') or '', s.get('com') or []) if k else [])


def _k_ato(E, pid, k):
    """o que o bloco de caça ou de coleta foi, para a Mata"""
    s = _saida(E, pid) or {}; b = str(s.get('alvo') or '')
    return 'bloco' if k != 'mata' else ('lenha' if b == 'madeira:0' else 'poda' if b.startswith('erva') and b[-1:] in '012' else 'arranca') if s.get('quer') == 'coleta' else 'bloco'


@G.em('coleta.depois', ordem=30)
def _um_bloco(E, pid, l):
    if not vale(E): return []
    t = _t(E, pid); s = _saida(E, pid)
    if not t or not s or t['lid'] != l or not regra(E, l, t['k'] if recanto(t['k']) else None): return []
    if t['k'] == 'lenta': _um_dia_fora(E, pid, 5)
    C = _cena(E, pid, t); passo(C, _k_ato(E, pid, t['k'])); return _grava(E, pid, C, f"um bloco {T_[t['k']]['em']}")


@G.em('ermo.sai')
def _sai_ermo(E, pid, l): return sai(E, pid, l) if vale(E) else None


@G.em('sala.entra', ordem=30)
def _entra_sala(E, pid, sid):
    """a galeria que fica numa sala de masmorra: a ida abre ao entrar, e fecha ao sair dela"""
    if not vale(E): return []
    t = _t(E, pid); L = []
    if t and t['lid'] != sid and (E['lugares'].get(t['lid']) or {}).get('tipo') == 'sala': L += (sai(E, pid, t['lid']) or {}).get('L', [])
    t = _viva(E, pid)
    k = next((x for x in (E['lugares'].get(sid) or {}).get('recantos') or () if regra(E, sid, x)), None)
    import estado
    L += _ja_era(E, pid, sid)
    if k and not t and estado.quem_desce(E, pid) == pid: L += _abre(E, pid, k, sid, '', (estado.descida(E, pid) or {}).get('com') or [])
    return L


def sai_da_sala(E, pid, sid): t = _t(E, pid); return sai(E, pid, sid) if vale(E) and t and t['lid'] == sid else None      # (masmorra.sair) a sala com regra que é também uma boca: sair por ela é sair do lugar


@G.em('masmorra.bloco')
def _bloco_sala(E, pid, sid):
    if not vale(E): return []
    t = _t(E, pid)
    if not t or t['lid'] != sid: return []
    t = dict(t)
    f = t.pop('fazendo', None); C = _cena(E, pid, t, **({'trabalho': 1} if f == 'trabalho' else {})); passo(C, f if f and f != 'trabalho' else 'bloco'); return _grava(E, pid, C, f"um bloco {T_[t['k']]['em']}")


def _em_curso(E, pid, t):
    """a ida ainda é verdade? (quem morreu, desmaiou, foi preso ou voltou de outro jeito já não está lá)"""
    import estado
    if t['k'] == 'mar': return True
    if t['k'] == 'fundo': return _p(E, pid)['lugar'] == t['lid'] and not estado.fora(E, pid)      # o barco está no mar daquele porto, e ele nele
    s = _saida(E, pid); d = estado.descida(E, pid); v = estado.viagem(E, pid)
    if t['k'] == 'encruzilhada': return bool(v and v.get('estrada') == t['lid'])
    if t['k'] == 'caldeiras' and _p(E, pid)['lugar'] == t['lid']: return True
    return bool(s and s['ermo'] == t['lid'] or d and d.get('sala') == t['lid'])


def _velha_ef(E, pid, t): return [['pessoa', pid, 'marca.terra', 'poe', None]] + _pena_ef(E, pid, t) + (_reg_ef(E, 'fundo', desceu={**(lugar(E, 'fundo').get('desceu') or {}), pid: _dia(E)}) if t['k'] == 'fundo' and (t.get('toque') or t.get('falhou')) else [])
def _viva(E, pid):
    """a marca da ida, se ela ainda é verdade; a que já não é (saiu dali sem o lugar saber) fecha aqui, e nunca impede outro lugar de abrir"""
    t = _t(E, pid)
    if not t or _em_curso(E, pid, t): return t
    _ap(E, 'variedade', _velha_ef(E, pid, t), f"{_nm(E, pid)} já não está {T_[t['k']]['em']}", None, [pid]); return None


def _guarda_ef(E, pid):
    """(o que o poço ainda guarda dele hoje, os efeitos que tiram o que já venceu)"""
    f = (_p(E, pid).get('marca') or {}).get('terra_fica'); f = f if isinstance(f, dict) else {}; v = {x: d for x, d in f.items() if d >= _dia(E)}; return v, [['pessoa', pid, 'marca.terra_fica', 'poe', v or None]] if v != f else []
@G.em('bloco', ordem=80)
def _no_bloco(E, pid, esforco, dorme):
    """o bloco que passou, pessoa por pessoa: a ida que já acabou se apaga; o que o poço ficou com ela cobra"""
    if not vale(E): return []
    m = _p(E, pid).get('marca') or {}; ef = []; t = m.get('terra')
    if isinstance(t, dict) and not _em_curso(E, pid, t): ef += _velha_ef(E, pid, t)
    f = m.get('terra_fica')
    if isinstance(f, dict):
        v, e = _guarda_ef(E, pid); ef += e
        if dorme and 'calor' in v: ef.append(['pessoa', pid, 'cansaco', 'soma', 1])
    return ef


def perdeu(E, pid, o_que):
    """o poço ficou com isto dele, hoje? ('voz', 'letra', 'calor', 'nome')"""
    f = (_p(E, pid).get('marca') or {}).get('terra_fica') if pid in E['gente'] else None
    return isinstance(f, dict) and f.get(o_que, 0) >= _dia(E)


def _ate(E, pid, o_que): return ((_p(E, pid).get('marca') or {}).get('terra_fica') or {}).get(o_que, 0)
@G.em('fala.recusa')
def _sem_preco(E, pid, ouvinte, caminho, jeito=None):
    return f'Preço se fala, e ele está sem voz até o Dia {_ate(E, pid, "voz")}: paga o que pedem, ou leva quem fale por ele. Nada mudou.' if vale(E) and caminho == 'negocio' and perdeu(E, pid, 'voz') else None
@G.em('contrato.recusa')
def _sem_letra(E, eu_, k):
    return f'O papel é traço: ele não lê o que assina, até o Dia {_ate(E, eu_, "letra")}. Quem vai sem papel, por laço ou por favor, vai. Nada mudou.' if vale(E) and perdeu(E, eu_, 'letra') else None
@G.em('fala.conta')
def _sem_voz(E, pid, ouvinte, degrau, jeito):
    """sem voz ninguém fala preço; o resto se pede com as mãos"""
    return [(-8, 'sem voz: ele fala com as mãos')] if vale(E) and perdeu(E, pid, 'voz') else []
@G.em('luta.rodada')
def _ordem_muda(S):
    """sem voz a ordem não sai: quem ele comandava luta como sabe"""
    m = next((f for f in S['L'] if f['lado'] == 'A' and f.get('sem_voz') and f['estado'] == 'pe'), None) if isinstance(S.get('L'), list) else None
    if not m: return
    Q = [f for f in S['L'] if f['lado'] == 'A' and f is not m and (f.get('controla') or f['nome'] in S['ordens'])]; tinha = bool(Q) or 'grupo' in S['ordens']; S['ordens'].pop('grupo', None)
    for f in Q: S['ordens'].pop(f['nome'], None); f['controla'] = False; f.pop('jura_pende', None)
    if tinha: import luta; luta.diz(S, f"  {m['nome']} abre a boca, e a ordem não sai: os seus lutam como sabem.")
@G.em('ficha.gente')
def _ficha_luta(E, p, F):
    if not vale(E) or not isinstance((p.get('marca') or {}).get('terra_fica'), dict): return
    k = next((x for x, q in E['gente'].items() if q is p), None)
    if k and perdeu(E, k, 'voz'): F['sem_voz'] = True
    if k and perdeu(E, k, 'calor'): F['sem_calor'] = True
    if k and perdeu(E, k, 'nome'):
        F['sem_nome'] = True
        for c in ('classe', 'classe2'):
            if isinstance(F.get(c), dict) and not F[c].get('apagada'): F[c]['apagada'] = dict(dia=_dia(E), ate=_ate(E, k, 'nome'), motivo='não sabe o próprio nome')
def nao_lanca(E, pid):
    """(magia_mundo.lancador e truque, magia_cena, improviso) o porquê de esta pessoa não lançar fora da luta, ou None"""
    if not vale(E): return None
    return f'{_nm(E, pid)} está sem voz até o Dia {_ate(E, pid, "voz")}: o feitiço dito não sai. Nada mudou.' if perdeu(E, pid, 'voz') else f'{_nm(E, pid)} não sabe o próprio nome, e a Mana dorme até o Dia {_ate(E, pid, "nome")}. Nada mudou.' if perdeu(E, pid, 'nome') else None


# ==================== A LUTA NUM LUGAR ====================
@G.em('luta.cenario')
def _no_lugar(E, S, C):
    if not vale(E): return
    ids = [x.get('id') for x in C.get('A', []) + C.get('B', []) if isinstance(x, dict)]; k = next((_t(E, i) for i in ids if i in E['gente'] and _t(E, i)), None)
    if not k: return
    S['terra'] = k['k']; S['terra_n'] = 0
    if k.get('monte') and k['k'] == 'caldeiras':
        nomes = {_nm(E, i) for i in ids if i in E['gente']}
        for f in S['L'] if isinstance(S.get('L'), list) else S.get('lutadores') or []:
            if f.get('nome') in nomes: f['sem_arma'] = True


@G.em('luta.fecha_rodada')
def _rodada(S):
    if S.get('terra'):
        S['terra_n'] = S.get('terra_n', 0) + 1
        if S['terra_n'] % TT.RODADAS == 0: import luta; luta.diz(S, f"  {_cap(TT.CORES[S['terra']])} não espera: {T_[S['terra']]['sinais'][-1]}.")


@G.em('luta.vai_lancar')
def _nao_lanca(S, f, k, alvo): return 'está sem voz: o feitiço dito não sai' if f.get('sem_voz') else 'a Mana dorme: não sabe o próprio nome' if f.get('sem_nome') else None
@G.em('luta.abre')
def _frio(S):
    for f in (S.get('L') if isinstance(S.get('L'), list) else S.get('lutadores') or []):
        if f.get('sem_calor'):
            r = _mod('reacoes')
            if r and hasattr(r, 'poe'): r.poe(S, f, 'gelado', 1, f['nome'])
            else:
                import luta
                f['atordoado'] = max(1, f.get('atordoado') or 0); luta.diz(S, f"  {f['nome']} começa gelado: perde a primeira ação.")


def _luta(E, pid, que):
    """abre a luta que o lugar trouxe: o guarda, os mortos da neblina, os homens da cratera. Segue com `ato.py luta roda`"""
    import json, os, ato, estado, criaturas, porta
    t = _t(E, pid); l = t['lid']; g = [q for q in _companhia(E, pid) if q not in t.get('fora', {}) and q not in (t.get('na_boca') or [])]; r = estado.sorte(E, f'terras|luta|{que}|{pid}'); n = len(g); luz = None
    if que == 'guarda': c = segredo('CUSTODIO'); q = E['gente'].get(c.get('pid')); B = [dict(id=c['pid'])] if q and q['estado'] == 'vivo' else []; nome = _nm(E, c.get('pid'))
    elif que == 'mortos': a_mais = TT.CAMPO['contra'] * bool(lugar(E, 'campo').get('contra')); k = min(TT.CAMPO['mortos'][1], (n if t.get('lado') else 2 * n) + 1) + a_mais; c_ = max(1, min(2, E['lugares'].get(l, {}).get('perigo') or 1)); B = [criaturas.no_cenario(x) for x in criaturas.bando('esqueleto', r, n=k, cat=c_)]; nome = f'{k} mortos do outro lado'
    else: k = max(2, min(5, n)); B = [dict(nome=f'homem da cratera {i + 1}', nivel=10 + r.randrange(4), veste=dict(arma=['espada', 'Comum'], armadura=['couro', 'Comum'])) for i in range(k)]; nome = f'{k} homens da cratera'
    if not B: return ['Não há mais ninguém ali.']
    pasta = os.path.join(estado.pasta(), 'lutas'); os.makedirs(pasta, exist_ok=True); base = os.path.join(pasta, f"terra_{pid}_d{_dia(E)}b{E['relogio']['bloco']}")
    json.dump(dict(inicio='perto', lugar={}, tempo=[], ermo=None, A=[dict(id=x, **({'controla': True} if x == pid else {})) for x in g], B=B), open(base + '_cenario.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    _ap(E, _tipo(E, pid), [['pessoa', pid, 'marca.terra', 'poe', dict(t, luta=que)]], f"{_nm(E, pid)} luta com {nome}", l, g)
    quadro = ato.luta_nova(E, base + '_cenario.json', base + '_luta.json'); arq = estado.arq_guarda(base + '_luta.json')
    return [f'A LUTA ABRE: {nome}.', quadro, f"Siga com `ato.py luta roda {arq} \"{_nm(E, pid)}: {porta.ordem_simples(_p(E, pid))}\"`; acabada, `caca.py segue` ou `caca.py volta`."]


@G.em('luta.depois')
def _acabou(E, S):
    """a luta que foi dentro de um lugar: cada três rodadas valem um bloco da conta; e o que aquela luta decidia"""
    if not vale(E) or not S.get('terra'): return []
    pid = next((k for k, p in E['gente'].items() if isinstance((p.get('marca') or {}).get('terra'), dict) and p['marca']['terra']['k'] == S['terra'] and p['estado'] == 'vivo'), None)
    if not pid: return []
    t = _t(E, pid); que = t.get('luta'); L = []
    if S.get('fim') == 'B' and not que: return L
    C = _cena(E, pid, {x: y for x, y in t.items() if x != 'luta'}, luta=1); n = min(3, S.get('terra_n', 0) // TT.RODADAS)
    if t['k'] == 'mata': passo(C, 'luta')
    elif t['k'] in TT.CONTA and t['k'] != 'lenta':
        for _ in range(n):
            passo(C)
            if C.t['golpes'] > t.get('golpes', 0): break      # um golpe por comando: o que a luta demorou não junta dois
        C.t['blocos'] = t['blocos']
    L += _grava(E, pid, C, f"a luta acabou {T_[t['k']]['em']}")
    return L + (_fim_luta(E, pid, que, S) if que else [])


def _fim_luta(E, pid, que, S):
    import noticias, gente
    t = _t(E, pid); venceu = S.get('fim') == 'A'; ef = []; L = []
    if que == 'guarda':
        c = segredo('CUSTODIO'); q = E['gente'].get(c['pid']) or {}
        if venceu:
            ef += _posto_vazio(E, 'morte' if q.get('estado') != 'vivo' else 'força'); t['aberta'] = 'luta'; L.append(_passagem(E))
            if q.get('estado') != 'vivo':
                L.append(f"{c['nome']} não chega a largar a lança."); v = c['povoado']; ef += noticias.nova(E, v, f"mataram o velho do posto, no Bosque do Urso: foi {_nm(E, pid)}", 3, ('crime', 'morte'), quem=pid)
                ef += [y for k, x in E['gente'].items() if x['estado'] == 'vivo' and x['lugar'] == v for y in gente.lembra(E, k, pid, 'matou o velho do posto, a quem a gente levava sopa', -4)] + [['pessoa', pid, 'fama', 'soma', -min(20, _p(E, pid).get('fama') or 0)]] * bool(_p(E, pid).get('fama'))
    elif que == 'mortos' and venceu:
        r = lugar(E, 'campo'); lado = {'a': 'b', 'b': 'a'}.get(t.get('lado')); ef += _reg_ef(E, 'campo', contra=None if lado == r.get('contra') else lado); t['calmo'] = 1; L.append('A neblina desce até o joelho, e depois até o chão.')
    elif que == 'todos' and not venceu: ef += _reg_ef(E, 'cratera', lei=None, chegou=None); L.append('A lei dele acabou ali, no chão.') if (lugar(E, 'cratera').get('lei') or [0, 0])[1] == pid else None
    elif que == 'todos' and venceu: r = lugar(E, 'cratera'); ef += _reg_ef(E, 'cratera', lei=['fechada', pid]); L.append('Os que ficaram de pé olham para ele. A lei agora é a que ele disser.')
    if t: ef.append(['pessoa', pid, 'marca.terra', 'poe', {x: y for x, y in t.items() if x != 'luta'}])
    _ap(E, 'variedade' if not ef else 'cacar', ef, f"o que a luta decidiu {T_[t['k']]['em']}", t['lid'], [pid]); return L

# ==================== O QUE SE FAZ LÁ DENTRO (`terras.py faz K ATO`) ====================
def _raso(x): import caminho, caca; return (getattr(caca, 'raso', None) or getattr(caminho, 'raso', None) or (lambda y: str(y).lower()))(str(x or ''))
def achado(E, pid, x):
    """a chave do lugar que ele disse (a chave, ou o nome), se ele o conhece e a boca está aberta; senão None"""
    y = _raso(x); k = next((k for k in T_ if y == k or y in (_raso(T_[k]['nome']), _raso(T_[k]['nome'].split(' ', 1)[-1]))), None)
    return k if k and (grau(E, pid, k) or (_t(E, pid) or {}).get('k') == k) and (lugar(E, k).get('aberto') or k in ('mar', 'encruzilhada')) else None


ATOS = {   # K: {ato: (os blocos que leva, como se escreve)}. Os que não estão em FEITO vão direto para a regra do lugar
 'caldeiras': dict(despir=(0, 'despir'), vestir=(0, 'vestir'), forja=(0, 'forja [N]'), sair=(0, 'sair')),
 'lingua': dict(atar=(0, 'atar'), soltar=(0, 'soltar'), descer=(1, 'descer'), entrega=(0, 'entrega')),
 'colo': dict(gestos=(0, 'gestos [vez|metade]'), gritar=(0, 'gritar'), cavar=(1, 'cavar')),
 'mata': dict(plantar=(1, 'plantar'), deixar=(0, 'deixar PEÇA|BEM'), enterrar=(1, 'enterrar'), apagar=(3, 'apagar'), atalho=(0, 'atalho ERMO'), dormir=(0, 'dormir')),
 'vela': dict(preparo=(0, 'preparo a,b,c'), ventilar=(1, 'ventilar'), arrastar=(1, 'arrastar'), abafar=(1, 'abafar'), escorar=(0, 'escorar')),
 'calada': dict(costurar=(1, 'costurar'), desfazer=(1, 'desfazer PEÇA'), quebrar=(1, 'quebrar PEÇA'), enterrar=(1, 'enterrar PEÇA'), desenterrar=(1, 'desenterrar PEÇA')),
 'areia': dict(ir=(1, 'ir perto|meio|longe|quarta'), largar=(0, 'largar'), volta=(0, 'volta')),
 'fundo': dict(ir=(1, 'ir [com=ID,ID] [preparo=a,b,c]'), descer=(1, 'descer'), puxar=(0, 'puxar'), buscar=(1, 'buscar'), subir=(1, 'subir')),
 'posto': dict(senha=(2, 'senha'), verdade=(0, 'verdade'), enganar=(0, 'enganar'), pedir=(0, 'pedir'), render=(0, 'render PID')),
 'cratera': dict(lei=(0, 'lei aberta|quinhão|fechada'), dividir=(0, 'dividir'), palavra=(0, 'palavra')),
 'campo': dict(lado=(0, 'lado a|b'), quem_venceu=(0, 'quem_venceu a|b|empate'), paz=(4, 'paz')),
 'passo': dict(cruzar=(1, 'cruzar'), esperar=(1, 'esperar'), murar=(2, 'murar')),
 'lenta': dict(deixar=(0, 'deixar PID'), fundo=(0, 'fundo')),
 'encruzilhada': dict(colher=(1, 'colher'), deixar_ir=(0, 'deixar_ir'), passar=(0, 'passar')),
 'terceiro': dict(bater=(1, 'bater'), escutar=(1, 'escutar'), largar=(0, 'largar'), metade=(0, 'metade boca|bancada')),
 'boca': dict(descer=(1, 'descer'), deixar=(0, 'deixar'), subir=(1, 'subir'), buscar=(1, 'buscar [PESSOA]'), devolver=(0, 'devolver PESSOA [N]'), vender=(0, 'vender PESSOA [N]')),
 'casal': dict(calar=(0, 'calar'), contar=(0, 'contar'), cobrar=(0, 'cobrar pena|paga'), esconder=(0, 'esconder PID'), trocar=(0, 'trocar BEM N')),
 'mar': {},
}
TIRAM = ('caldeiras', 'lingua', 'colo', 'mata', 'vela', 'calada', 'cratera', 'campo', 'passo', 'lenta')      # onde há veio na pedra, na planta ou no chão: `faz K tirar MATÉRIA`
SEM_ESPERA = ('mar', 'encruzilhada', 'fundo')
DE_FORA = (('fundo', 'ir'), ('lingua', 'entrega'), ('mata', 'dormir'), ('mata', 'deixar'), ('caldeiras', 'sair'), ('caldeiras', 'forja'), ('casal', 'contar'), ('casal', 'cobrar'), ('boca', 'devolver'), ('boca', 'vender'), ('boca', 'buscar'))      # o que se diz ou faz sem estar lá dentro
def _atos(k, t=None):
    """o que cabe num lugar, como se escreve; com a ida `t` aberta, menos o que ela ainda não deixa (o lado, antes de alguém o perguntar)"""
    return [v[1] for a, v in ATOS[k].items() if not (t is not None and (k, a) == ('campo', 'lado') and not t.get('perg')) and not (k == 'posto' and (t or {}).get('aberta')) and (k, a) not in (('fundo', 'ir'), ('lingua', 'entrega'), ('caldeiras', 'sair'), ('casal', 'contar'), ('casal', 'cobrar'), ('boca', 'devolver'), ('boca', 'vender'), ('mata', 'dormir'))] + (['tirar MATÉRIA'] if k in TIRAM else []) + (['espera'] if k not in SEM_ESPERA and k != 'passo' else [])


FEITO = {}
def _faz(k, *atos):
    def deco(f): [FEITO.__setitem__((k, a), f) for a in atos]; return f
    return deco
def _marca_t(E, pid, texto, **mais):
    t = dict(_t(E, pid) or {}); [t.pop(x, None) if y is None else t.__setitem__(x, y) for x, y in mais.items()]; _ap(E, _tipo(E, pid), [['pessoa', pid, 'marca.terra', 'poe', t]], texto, t.get('lid') if t.get('lid') in E['lugares'] else None, [pid]); return t
def _vivo_la(E, pid): return _p(E, pid)['estado'] == 'vivo' and bool(_t(E, pid))


def _bloco_la(E, pid, n, texto, fazendo=None, esforco='leve'):
    """n blocos lá dentro: na masmorra, pelo bloco dela (a luz, o alarme e quem vagueia contam); fora, pelo relógio, e a comida da carga"""
    import estado, caca
    L = []
    for _ in range(n):
        if estado.descida(E, pid):
            import masmorra
            if fazendo: _marca_t(E, pid, texto, fazendo=fazendo)
            R = masmorra._bloco(E, pid, L)
            if R: return [R.get('texto', '')] if isinstance(R, dict) else L + [str(R)]
        else: _passa(E, pid, 1, texto, esforco=esforco); caca.merenda(E, [c for c in _companhia(E, pid) if c != pid], L)
        if _p(E, pid)['estado'] != 'vivo': return L
    return L


def nome_mat(E, pid, m):
    """como esta pessoa chama a matéria: o nome, se já o sabe; senão o que se vê"""
    import estado, itens, tabelas as TB_
    b = _bem(E, m)
    if not b: return m
    n = estado.nome_bem(b, _p(E, pid)).split(' (')[0]; a, _, z = n.rpartition(' '); return a if a and z in (*TB_.CATS, *itens.FEM) else n      # sem a categoria, que ali não se pesa
def _a_mao(E, pid, t):
    """o que se tira por aqui: o que o lugar dá, e o que ele já viu ali"""
    l = t['lid']; V = (E['lugares'].get(l) or {}).get('veios') or {}; da = T_[t['k']]['da']; c = getattr(parte('veios'), 'conhece', None)
    return [y for y in dict.fromkeys([*V, *da]) if y in da or c and c(E, pid, l, y)]
def _qual(E, pid, t, x):
    """a matéria que as palavras dizem, pelo nome que ele conhece ou pelo que se vê"""
    L = _a_mao(E, pid, t); M = _mod('materiais_mundo')
    if not x: return None
    return next((y for y in L if _raso(y) == _raso(x)), None) or (M._acha_nome(E, _p(E, pid), x, [y for y in L if y in M.TM.MATERIAL]) if M else None)


def tirar(E, pid, t, x):
    """um bloco tirando o que o lugar dá: o número da categoria, e a conta do lugar anda (enquanto a área 1 não traz o ofício dela, é por aqui)"""
    import estado, teste
    k = t['k']; V = (E['lugares'].get(t['lid']) or {}).get('veios') or {}; m = _qual(E, pid, t, x)
    if k == 'colo' and not _noite(E): _nao('Só há neve. O que se vem buscar aqui abre uma noite por inverno.')
    if k == 'colo': _nao('Com os outros em volta, é pela mão ou pelo grito: `terras.py faz colo gestos | gritar`.')
    if not m: q = list(dict.fromkeys(nome_mat(E, pid, y) for y in _a_mao(E, pid, t) if V.get(y, 0) >= 1)); _nao(f'Diga o que tira: `terras.py faz {k} tirar MATÉRIA`.' + (f' À vista: {_e(q)}.' if q else ''))
    nm = nome_mat(E, pid, m)
    if V.get(m, 0) < 1: return ['Não há disso ali, ou não há mais.']
    if k == 'cratera' and (x := _lei_nao(E, pid)): _nao(x)
    if (x := _ano_nao(E, pid, m, k)): _nao(x)
    if not _bem(E, m): _nao(NAO_SABE)
    if k == 'vela' and not any('jarro' in str(i.get('nome', '')).lower() for i in _itens(E, [pid])) and not any(b.startswith('barro') and n >= 1 for b, n in (_p(E, pid).get('carga') or {}).items()): return ['Escorre entre os dedos: só fica em jarro de barro.']
    L = _bloco_la(E, pid, 1, f"{_nm(E, pid)} tira matéria {T_[k]['em']}", fazendo='trabalho', esforco='pesado')
    if not _vivo_la(E, pid): return L
    p = _p(E, pid); atr, contra, mao = _tira_conta(E, pid, m); r = teste.rola(E, f'tirar {nm}', atr, contra, mais=mao, quem=pid, oculto=not _sabe_cat(E, pid, m)); L.append(teste.diz(E, r))
    if r['passou']:
        ef, d = _tira_ef(E, pid, t['lid'], m); L.append(d); r_ = lugar(E, k); lend = {'lend': r_.get('lend', 0) + 1} if k == 'cratera' and _tudo_dele(E, pid) and _cat(m) == TT.LENDARIA['cat'] else {}
        if ef: _ap(E, _tipo(E, pid), ef + (_reg_ef(E, k, levou=(r_.get('levou') or []) + [pid], **lend) if k == 'cratera' else []), f"{p['nome']} tira {nm}", t['lid'], [pid]); L += [y for y in disputa(E, t['lid'], m) or [] if isinstance(y, str)]
    else: L.append('Sai lasca, e mais nada.')
    if estado.descida(E, pid): return L
    C = _cena(E, pid, _t(E, pid), picareta=any(i.get('forma') == 'picareta' for i in _itens(E, [pid]))); passo(C, 'arranca' if k == 'mata' else 'bloco'); return L + _grava(E, pid, C, f"tirou matéria {T_[k]['em']}")


def faz(E, pid, pos, op):
    """`faz K ATO [...]`: o que se faz dentro de um lugar"""
    import estado
    k = achado(E, pid, pos[0] if pos else None)
    if not k: _nao(f'"{pos[0] if pos else ""}"? Ele não conhece nenhum lugar com esse nome (`terras.py` mostra os que conhece).')
    a = (pos[1] if len(pos) > 1 else '').lower().replace('-', '_'); a = dict(voltar='volta', esperar='espera', quem_ganhou='quem_venceu').get(a, a); a = 'esperar' if (k, a) == ('passo', 'espera') else a; r = list(pos[2:])
    if not a:
        t = _viva(E, pid) or {}; x = '' if t.get('k') != k else _passagem(E, t['aberta'] == 'pedir') if k == 'posto' and t.get('aberta') else chances(E, pid)
        return f"{_cap(T_[k]['nome'])}: `terras.py faz {k} {' | '.join(_atos(k, _t(E, pid) or {}))}`" + (' | buscar PID' if any(v['k'] == k for v in ficou(E).values()) else '') + (f'\n{x}' if x else '')
    if a == 'buscar' and r and r[0] in ficou(E): return buscar(E, pid, k, r[0])
    A = ATOS[k].get(a) or ((1, a) if a == 'espera' and k not in SEM_ESPERA else (0, 'tirar MATÉRIA') if a == 'tirar' and k in TIRAM else None)
    if not A: _nao(f'"{a}" não se faz {T_[k]["em"]}: {" | ".join(_atos(k, _t(E, pid) or {}))}.')
    if len(r) > (2 if a in ('trocar', 'devolver', 'vender') else 1 if ' ' in A[1] else 0): _nao(f'não entendi "{" ".join(r)}": `terras.py faz {k} {A[1]}`.')
    if op and (k, a) != ('fundo', 'ir'): _nao(f'não entendi "{" ".join(f"{x}={y}" for x, y in op.items())}": `terras.py faz {k} {A[1]}`.')
    t = _viva(E, pid)
    if (k, a) not in DE_FORA and (not t or t['k'] != k): _nao(f"Ele não está {T_[k]['em']}. " + _como_ir(E, k))
    estado.sem_luta(E); s = _saida(E, pid)
    if t and s and s.get('fase') not in (None, 'procura'): _nao('Há um bicho à frente: `caca.py atacar`, `deixar` ou `fugir`.')
    if t and a not in ('buscar', 'cavar', 'descer', 'arrastar', 'puxar') and pid in (t.get('fora') or {}): _nao('Ele não se mexe dali assim.')
    if t and estado.descida(E, pid): __import__('masmorra')._minha(E, pid, fases=('anda',))
    if a == 'tirar': return '\n'.join(tirar(E, pid, t, r[0] if r else None))
    if t and t['k'] == k and (x := _em_vao(k, a, t)): _nao(x)
    f = FEITO.get((k, a))
    if f: L = f(E, pid, t, a, r, op); return '\n'.join(L if isinstance(L, list) else [L])
    L = _bloco_la(E, pid, A[0], f"{_nm(E, pid)}: {a} {T_[k]['em']}", fazendo=a if a in ('ventilar', 'arrastar', 'abafar') else None)
    if not _vivo_la(E, pid) or estado.descida(E, pid): return '\n'.join(L or ['Mais um bloco.'])
    if k == 'lenta': _um_dia_fora(E, pid, 5)
    if not _vivo_la(E, pid): return '\n'.join(L)
    C = _cena(E, pid, _t(E, pid)); passo(C, ('bloco' if a == 'espera' else a) + (':' + r[0] if r else '')); L += _grava(E, pid, C, f"{a} {T_[k]['em']}")
    return '\n'.join(L or [f"Mais um bloco {T_[k]['em']}. Nada mudou à vista." if A[0] else 'Nada mudou à vista.'])


def _em_vao(k, a, t):
    """o ato que não teria efeito nenhum agora: o porquê (e nenhum bloco se gasta), ou None"""
    fora = {v[0] for v in (t.get('fora') or {}).values()}; pat = t.get('pat', 0)
    if k == 'fundo':
        if a == 'buscar' and 'fundo' not in fora: return 'Não há ninguém lá embaixo.'
        if a == 'descer' and 'fundo' in fora: return 'Ele está lá embaixo, e acha isso razoável: `terras.py faz fundo buscar`.'
        if a in ('descer', 'puxar') and t.get('fim'): return 'Este ano, chega: `terras.py faz fundo subir`, e o barco volta.'
    if (k, a) == ('colo', 'cavar') and 'enterrado' not in fora: return 'Não há ninguém debaixo da neve.'
    if (k, a) == ('lingua', 'descer') and 'preso' not in fora: return 'Não há ninguém na fenda.'
    if (k, a) == ('vela', 'arrastar') and 'caido' not in fora: return 'Não há ninguém caído para arrastar.'
    if (k, a) == ('boca', 'descer') and (t.get('subiu') or pat >= 4): return 'As mãos não aguentam outra descida hoje.' if t.get('subiu') else 'A corda acaba aqui.'
    if (k, a) == ('boca', 'subir') and not pat: return 'Já está em cima.'
    if (k, a) == ('terceiro', 'escutar') and t.get('caiu'): return 'A galeria caiu: não há o que escutar.'
    if (k, a) == ('areia', 'espera') and t.get('faixa'): return 'Na areia não se espera: `terras.py faz areia volta` ou `largar`.'
    return None


def _como_ir(E, k):
    import estado
    r = lugar(E, k); l = r.get('lid')
    if (x := fim_diz(E, k)): return x
    if k == 'fundo': return 'Vai-se de barco: `terras.py faz fundo ir com=ID,ID preparo=a,b,c`.'
    if l not in E['lugares']: return ''
    if E['lugares'][l].get('tipo') == 'sala': return f"Fica {estado.em(E, l)}: vai-se por dentro, com `masmorra.py`."
    v = [E['lugares'][x]['nome'] for x in E['lugares'][l].get('vizinhos') or [] if (E['lugares'].get(x) or {}).get('pop')]
    return (f"Vai-se de {' ou de '.join(v)}: " if v else '') + f"`caca.py sair {l}{' recanto=' + k if recanto(k) else ''} preparo=a,b,c blocos=1`."


# ---------- 1. Caldeiras ----------
TRABALHA = set()
@_faz('caldeiras', 'forja')
def _forja(E, pid, t, a, r, op):
    """o fogo do chão: ele fica na serra, e a obra anda lá, bloco a bloco, com o metal dela na conta"""
    import oficio
    if r and not (r[0].isdigit() and int(r[0]) > 0): _nao('Diga quantos blocos: `terras.py faz caldeiras forja 3`.')
    p = _p(E, pid); l = lid(E, 'caldeiras')
    if not l or not regra(E, l): _nao('A pedra esfriou: ali não se forja mais.')
    if p['lugar'] != l:
        s = _saida(E, pid)
        if not t or t['k'] != 'caldeiras' or not s: _nao('Ele não está nas Caldeiras. ' + _como_ir(E, 'caldeiras'))
        com = list(s.get('com') or []); g = [pid] + com; _ap(E, 'viagem', [['pessoa', q, 'marca.caca', 'poe', None] for q in g] + [['pessoa', q, 'lugar', 'poe', l] for q in g] + [['pessoa', pid, 'marca.terra', 'poe', dict(t, mora=s['casa'])]], f"{p['nome']} arma a bancada nas Caldeiras Mansas", l, g)
        return ['Arma a bancada na pedra quente. O chão é forno até o Único, sem gastar carvão; a bigorna alcança o que alcança.', 'Abra a obra com `oficio.py forjar PEÇA CATEGORIA blocos=0`, e trabalhe com `terras.py faz caldeiras forja N`. `terras.py faz caldeiras sair` desce a serra.']
    O = [k for k, o in (E['itens'].get('obras') or {}).items() if o.get('quem') == pid and o.get('lugar') == l and (o['blocos'] < o['pede'] or o.get('forca'))]      # (variedade) a obra que fecha como está (a vigília perdida) já não pede bloco, e ainda sai do fogo aqui
    if not O: return ['Não há obra dele aberta aqui: `oficio.py forjar PEÇA CATEGORIA blocos=0` abre uma.']
    L = []; n = int(r[0]) if r else 1
    if not t: _ap(E, 'viagem', [['pessoa', pid, 'marca.terra', 'poe', dict(k='caldeiras', lid=l, conta=0, folga=0, blocos=0, preparo='', com=[], limpa=1, fora={}, mora=next(iter(E['lugares'][l].get('vizinhos') or []), None))]], 'volta ao calor', l, [pid])
    for _ in range(n):
        t0 = _t(E, pid); TRABALHA.add(pid)
        try: R = oficio.continua(E, pid, O[0], blocos=1)
        finally: TRABALHA.discard(pid)
        L.append(R['texto'])
        if not _vivo_la(E, pid): return L
        C = _cena(E, pid, _t(E, pid)); passo(C); L += _grava(E, pid, C, 'um bloco de forja nas Caldeiras Mansas'); iid = R.get('item')
        if iid and (E['itens']['itens'].get(iid) or {}).get('cat', 0) >= segredo('CALDEIRAS')['cat'] and (f := getattr(_mod('nucleos'), 'desperta_ef', None)): _ap(E, 'variedade', f(E, 'nasce/' + iid, segredo('CALDEIRAS')['obra']), '(segredo do Mestre) uma obra alta saiu do fogo do chão')
        n -= 1
        if R.get('fim') or R.get('parou') or not R.get('feitos', 1) or not _vivo_la(E, pid): break
        o = (E['itens'].get('obras') or {}).get(O[0]) or {}; m = min(n, math.ceil(max(0, o.get('pede', 0) - o.get('blocos', 0))))      # o que faltava do que ele pediu, e a obra ainda quer
        if m and (x := _falou(t0, _t(E, pid))): L.append(f"PAROU: {x}; {'restava' if m == 1 else 'restavam'} {_bl(m)}."); break
    return L
def _falou(a, b):
    """entre a marca `a` e a `b`, o lugar falou? (o porquê de parar um ato de muitos blocos: ninguém passa por cima do aviso, nem de um golpe, sem o ler)"""
    return 'o lugar bateu' if (b or {}).get('golpes', 0) > (a or {}).get('golpes', 0) else 'o lugar avisou' if (b or {}).get('aviso') and not (a or {}).get('aviso') else None
@G.em('bloco.passou')
def _calor_conta(E, pid, esforco, dorme, para_):
    """com a bancada armada, todo bloco que ele passa nas Caldeiras é um bloco do lugar: dormir, esperar, treinar, tratar ferida. O ato para no aviso e em cada golpe; o que não sabe parar (cair no sono) não passa do aviso. A cena sai no fim do comando"""
    import estado
    k = eu(E) if vale(E) else None; t = _t(E, k) if k else None
    if not t or t['k'] != 'caldeiras' or _p(E, k)['lugar'] != t['lid'] or estado.fora(E, k) or not regra(E, t['lid']) or k in TRABALHA and not dorme or t.get('aviso') and not para_: return []
    C = _cena(E, k, t); passo(C); E.setdefault('_disse', []).extend(_grava(E, k, C, 'um bloco nas Caldeiras Mansas')); x = _falou(t, _t(E, k)) if _p(E, k)['estado'] == 'vivo' else None
    return [f'{x}: `terras.py faz caldeiras sair` desce a serra'] if x else []
@G.em('obra.recusa')
def _la_em_cima(E, pid, o):
    l = lid(E, 'caldeiras') if vale(E) else None
    if l and _p(E, pid)['lugar'] == l and o.get('id') in (E['itens'].get('obras') or {}) and pid not in TRABALHA and o['blocos'] < o['pede']: return 'Nas Caldeiras a obra se abre com `blocos=0`, e anda com `terras.py faz caldeiras forja N`: o lugar conta cada bloco. Nada mudou.'      # (variedade) a que só falta tirar do fogo não gasta bloco
    return None
@_faz('caldeiras', 'sair')
def _desce(E, pid, t, a, r, op):
    import ato, estado
    p = _p(E, pid); l = lid(E, 'caldeiras')
    if p['lugar'] != l: _nao('Ele não armou bancada nas Caldeiras: volta-se com `caca.py volta`.')
    com = [k for k, x in sorted(E['gente'].items()) if x['lugar'] == l and k != pid and x['estado'] == 'vivo' and not estado.fora(E, k)]; v = (t or {}).get('mora') or next(x for x in E['lugares'][l]['vizinhos'] if E['lugares'][x].get('pop')); R = sai(E, pid, l) or dict(L=[])
    if R.get('fica'): return R['L']
    ato.passa(E, pid, E['lugares'][l].get('longe', 2), 'viagem', esforco='leve', texto=f"{p['nome']} desce a serra", para=False, com=com)
    if _p(E, pid)['estado'] != 'vivo': return R['L'] + [f"{p['nome']} não chegou."]
    _ap(E, 'viagem', [['pessoa', q, 'lugar', 'poe', v] for q in [pid] + com if _p(E, q)['estado'] == 'vivo'], f"{p['nome']} desce da serra", v, [pid] + com); return R['L'] + [f'Desce a serra. Está {estado.em(E, v)}.']


# ---------- 2. Língua: o morto do gelo ----------
def _morto_do_gelo(E, pid, dado):
    """um por verão, inteiro, com um nome que uma família ainda diz: (efeitos, linhas)"""
    import estado
    ano = (_dia(E) - 1) // 364; r = lugar(E, 'lingua')
    if estado.estacao(E) != 'verão' or (r.get('gelo') or {}).get('ano') == ano or (r.get('gelo') or {}).get('com') or not dado.um(1 / 3, 'gelo'): return [], []
    s = estado.sorte_fixa(E, f'terras|gelo|{ano}'); primeiro = not r.get('gelo'); Q = sorted(k for k, p in E['gente'].items() if p['estado'] == 'vivo' and not p.get('jogador') and p.get('casa') in E['mundo'].get('casas', {}) and (E['lugares'].get(p['lugar']) or {}).get('pop'))
    if not primeiro and not Q: return [], []
    q = None if primeiro else s.choice(Q); S = segredo('GELO'); nome = S['nome'] if primeiro else f"alguém d{E['mundo']['casas'][_p(E, q)['casa']]['nome']}"
    return _reg_ef(E, 'lingua', gelo=dict(ano=ano, nome=nome, dono=q, com=pid)), [f"No gelo, um homem inteiro, de pé, com neve de outro ano no cabelo: {nome}. " + (f"Traz {S['traz']}." if primeiro else f"{_nm(E, q)} ainda pergunta por ele, {estado.em(E, _p(E, q)['lugar'])}.") + ' Só vocês sabem que o acharam. `terras.py faz lingua entrega`, diante de quem é dele.']
@_faz('lingua', 'entrega')
def _entrega_morto(E, pid, t, a, r, op):
    import gente, noticias, estado
    x = lugar(E, 'lingua'); g = x.get('gelo') or {}; q = g.get('dono'); p = _p(E, pid); R = _mod('reinos')
    if g.get('com') != pid: _nao('Ele não traz ninguém do gelo.')
    if estado.fora(E, pid): _nao('Ainda está longe de quem o espera.')
    if not q:
        if not R or R.reino_de(E, p['lugar']) != 'r_grundar': _nao('Este é de Grundar: lá alguém sabe o que fazer da metade de uma carta.')
        ef = noticias.nova(E, p['lugar'], f"{p['nome']} trouxe do gelo um carteiro que não chegou, e a carta que ele levava", 2, ('feito',), quem=pid)
    elif _p(E, q)['estado'] == 'vivo':
        if _p(E, q)['lugar'] != p['lugar']: _nao(f"Quem é dele está {estado.em(E, _p(E, q)['lugar'])}.")
        ef = gente.lembra(E, q, pid, 'trouxe do gelo um dos nossos, inteiro', 5); ef += noticias.nova(E, p['lugar'], f"{p['nome']} trouxe do gelo um morto da casa de {_nm(E, q)}", 1, ('feito',), quem=pid, ja=ef)
    else: ef = []
    _ap(E, 'investigar', ef + _reg_ef(E, 'lingua', gelo=dict(g, com=None)), f"{p['nome']} entrega o morto do gelo", p['lugar'], [pid] + ([q] if ef and q else [])); return [f"{_nm(E, q) if q else 'O escrivão'} não diz nada por um bom tempo. Depois tira o gorro do morto, com cuidado, e o guarda."]


# ---------- 3. Colo: a noite da flor ----------
def _noite(E):
    """é a noite da flor? Uma por inverno, num dia que só o ano sabe, no escuro"""
    import estado
    d = _dia(E); return estado.estacao(E) == 'inverno' and (d - 1) % 91 == estado.sorte_fixa(E, f'terras|flor|{(d - 1) // 364}').randrange(20, 70) and E['relogio']['bloco'] in ESC
def _flores(E, pid, t, n, L):
    V = (E['lugares'][t['lid']].get('veios') or {}).get('flor-da-geada', 0)
    if V < n: L.append('Os brotos estão fechados: este ano não abrem mais.'); return []
    e, d = _tira_ef(E, pid, t['lid'], 'flor-da-geada', n); L.append(d); return e
@_faz('colo', 'gestos', 'gritar')
def _flor(E, pid, t, a, r, op):
    import teste, estado, gente
    if not _noite(E): _nao('Não há ninguém com quem falar, nem flor: abrem numa noite só, no inverno.')
    if t.get('flor') == _dia(E): _nao('Isso já se decidiu esta noite.')
    q = (r or ['vez'])[0]
    if a == 'gestos' and q not in ('vez', 'metade'): _nao('Os gestos são dois: `vez` (uma para cada, e alguém fica sem) ou `metade` (corta-se o que há).')
    N = TT.COLO; n = estado.sorte_fixa(E, f'terras|rivais|{_dia(E)}').randint(*N['rivais']); L = [f"{n} vulto{'s' if n > 1 else ''} na neve, e nenhum fala. Três flores."]; p = _p(E, pid); C = _cena(E, pid, t); ef = []
    if a == 'gestos':
        x = teste.rola(E, 'dizer com a mão', 'Empatia', N['gestos'] - C.desc - (4 if q == 'metade' else 0), quem=pid); L.append(teste.diz(E, x)); passo(C, 'gestos')
        if x['passou']: ef = _flores(E, pid, t, 1 if q == 'metade' or n >= 3 else min(2, 4 - n), L)
        else: L.append('Ninguém entende, e a mão mais rápida leva a última. Fica sem.')
    else:
        x = teste.rola(E, 'fazê-los crer que ele grita', 'Vontade', N['gestos'] + 2 * n, quem=pid); L.append(teste.diz(E, x)); passo(C, 'gritar')
        if x['passou']: L.append('Enche o peito, e todos recuam, de mãos abertas.'); ef = _flores(E, pid, t, 3, L)
        else: L.append('Olham para ele, e para a neve. Ninguém acredita.')
        ef += [y for k in [k for k, z in sorted(E['gente'].items()) if z['estado'] == 'vivo' and z.get('papel') in ('curandeiro', 'caçador') and z['lugar'] in (E['lugares'][t['lid']].get('vizinhos') or [])][:n] for y in gente.lembra(E, k, pid, 'quis derrubar a neve em cima de todos', -2)]
    C.t['flor'] = _dia(E); L += _grava(E, pid, C, 'a noite da flor'); _ap(E, 'cacar', ef, f"{p['nome']} na noite da flor", t['lid'], [pid]); return L


# ---------- 4. Mata ----------
def _paga_mata(E, pid, x):
    """(quanto paga, efeitos, nome) do que se deixa no chão: peça, núcleo ou matéria de nome valem duas vezes a categoria"""
    import estado
    it = E['itens']['itens'].get(x); c = _p(E, pid).get('carga') or {}
    if it and it.get('dono') == pid: return 2 * it.get('cat', 0), ([['item', x, 'uso', 'poe', None]] if it.get('uso') else []) + [['item', x, 'dono', 'poe', None], ['item', x, 'onde', 'poe', lid(E, 'mata')], ['item', x, 'historia', 'junta', f"Dia {_dia(E)}: ficou na mata, em paga"]], it['nome']
    b = x if x in c else next((y for y in sorted(c) if y.partition(':')[0] == x), None)
    if not b or c.get(b, 0) < 1: _nao(f'"{x}"? Ele não leva isso.')
    n = 2 * int(b[-1]) if b[-1:].isdigit() else 0; return n, [['pessoa', pid, 'carga.' + b, 'soma', -1]], estado.nome_bem(b, _p(E, pid))
@_faz('mata', 'deixar')
def _deixa(E, pid, t, a, r, op):
    if not r: _nao('Diga o que deixa: uma peça (o id) ou um bem da carga.')
    f = {k: v for k, v in ficou(E).items() if v['k'] == 'mata'}; q = pid if pid in f else next(iter(sorted(f)), None)
    if q != pid and (not t or t['k'] != 'mata'): _nao(f"Ele não está {T_['mata']['em']}. " + _como_ir(E, 'mata'))
    n, ef, nome = _paga_mata(E, pid, r[0]); l = lid(E, 'mata')
    if n <= 0: _nao(f'{_cap(nome)}? Continuaria no chão: isso aqui não vale nada.')
    L = [f'Deixa {nome} no chão. Quando olha de novo, não está mais lá.']
    if q:
        v = f[q]; falta = v['paga'] - n; ef += _solta_ef(E, q) if falta <= 0 else [oc_ef('fica/' + q, dict(v, paga=falta))]
        if falta > 0: L.append('A raiz afrouxa, e não solta. Ainda se deve' + (' muito.' if falta > n else ' um tanto.'))
        elif q == pid: L.append('A raiz se desfaz como barro. Ele se levanta. `caca.py volta`.'); ef.append(['pessoa', pid, 'marca.terra', 'poe', None])
        else: L.append(f'{_nm(E, q)} abre os olhos, e diz um nome que ninguém aqui conhece.'); ef += _entra(E, pid, q)
        _ap(E, 'cacar', ef, f'{_nm(E, pid)} paga à mata', l, [pid] + ([q] if q != pid else [])); return L
    _ap(E, 'cacar', ef, f'{_nm(E, pid)} deixa {nome} na mata', l, [pid]); C = _cena(E, pid, _t(E, pid)); passo(C, f'deixar:{n}'); C.L = []; return L + _grava(E, pid, C, 'a mata recebe')
def _entra(E, pid, q):
    """quem estava preso entra na companhia de quem o buscou"""
    s = _saida(E, pid); return [['pessoa', pid, 'marca.caca', 'poe', dict(s, com=list(s.get('com') or []) + [q])], ['pessoa', q, 'marca.caca', 'poe', dict(de=pid, ermo=s['ermo'])], ['pessoa', q, 'lugar', 'poe', _p(E, pid)['lugar']]] if s else [['pessoa', q, 'lugar', 'poe', _p(E, pid)['lugar']]]
def _na_mata(E, pid, ato, texto, blocos, esforco='leve'):
    L = _bloco_la(E, pid, blocos, texto, esforco=esforco)
    if not _vivo_la(E, pid): return L
    C = _cena(E, pid, _t(E, pid)); passo(C, ato); return L + _grava(E, pid, C, texto)
@_faz('mata', 'plantar')
def _planta(E, pid, t, a, r, op):
    b = next((x for x in ('erva:0', 'erva:1', 'madeira:0') if (_p(E, pid).get('carga') or {}).get(x, 0) >= 1), None) or _nao('Não leva nada que pegue de raiz: 1 de erva, ou 1 de madeira verde.')
    _ap(E, 'cacar', [['pessoa', pid, 'carga.' + b, 'soma', -1]], 'uma muda para a mata', t['lid'], [pid]); return _na_mata(E, pid, 'plantar', f'{_nm(E, pid)} planta uma muda', 1)
@_faz('mata', 'enterrar')
def _enterra(E, pid, t, a, r, op):
    x = lugar(E, 'mata'); Q = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'morto' and (p.get('morte') or {}).get('onde') == t['lid'] and k not in (x.get('covas') or []) and k not in (t.get('com') or [])]
    if not Q: _nao('Não há morto alheio para enterrar aqui.')
    _ap(E, 'cacar', _reg_ef(E, 'mata', covas=(x.get('covas') or []) + [Q[0]]), f'uma cova para {_nm(E, Q[0])}', t['lid'], [pid]); return _na_mata(E, pid, 'enterrar', f'{_nm(E, pid)} abre uma cova', 1, 'pesado')
@_faz('mata', 'apagar')
def _apaga(E, pid, t, a, r, op):
    f = lugar(E, 'mata').get('forno')
    if f != 'quente': _nao('Não há fogo nenhum à vista.' if not f else 'Já está frio.')
    _ap(E, 'cacar', _reg_ef(E, 'mata', forno='frio'), 'água e terra num fogo velho', t['lid'], [pid]); return _na_mata(E, pid, 'apagar', f'{_nm(E, pid)} apaga um fogo muito velho', segredo('MATA')['blocos'], 'pesado')
@_faz('mata', 'atalho')
def _atalho(E, pid, t, a, r, op):
    import viagem, estado
    s = _saida(E, pid); x = lugar(E, 'mata')
    if not s: _nao('Ele não está numa saída.')
    if pid in (x.get('atalho') or []): _nao('Uma vez só, e já foi.')
    if -_liq(t) < TT.MATA['credito']: _nao('A trilha dá sempre no mesmo tronco. A mata não lhe deve nada.')
    con = viagem.conhecidos(E, pid); W = [y for y, l in sorted(E['lugares'].items()) if l.get('habitat') == 'floresta' and l.get('tipo') == 'ermo' and y != t['lid'] and not (isinstance(l.get('regra'), dict) and not grau(E, pid, l['regra'].get('k'))) and any(v in con and E['lugares'][v].get('pop') for v in l.get('vizinhos') or [] if v in E['lugares'])]
    y = next((y for y in W if r and _raso(r[0]) in (y, _raso(E['lugares'][y]['nome']), _raso(E['lugares'][y]['nome'].split(' ', 1)[-1]))), None) or _nao('Ela o deixa sair por outra floresta que ele conheça: ' + (', '.join(E['lugares'][y]['nome'] for y in W) or 'não conhece nenhuma') + '.')
    casa = next(v for v in E['lugares'][y]['vizinhos'] if v in con and (E['lugares'].get(v) or {}).get('pop')); com = list(s.get('com') or []); g = [pid] + com
    _ap(E, 'viagem', [['pessoa', q, 'lugar', 'poe', casa] for q in g] + [['pessoa', pid, 'marca.caca', 'poe', dict(s, ermo=y, casa=casa, recanto=None)]] + [['pessoa', q, 'marca.caca', 'poe', dict(de=pid, ermo=y)] for q in com] + [['pessoa', pid, 'marca.terra', 'poe', None]] + _reg_ef(E, 'mata', atalho=(x.get('atalho') or []) + [pid]), f'{_nm(E, pid)} sai por outra mata', y, g)
    return [f"Anda cem passos para o lado de sempre, e as árvores são outras: {E['lugares'][y]['nome']}. `caca.py volta` chega {estado.em(E, casa)}."]
@_faz('mata', 'dormir')
def _dorme_preso(E, pid, t, a, r, op):
    """o próprio jogador é o refém: alguém que o queira vem, ou passam os trinta dias, e a mata leva o que ele tem"""
    import gente, estado
    v = ficou(E).get(pid)
    if not v or v['k'] != 'mata': _nao('Ele não está preso.')
    Q = sorted((-gente.afeto(E, k, pid)[0], k) for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid and not estado.fora(E, k) and gente.afeto(E, k, pid)[0] >= 40); n = estado.sorte(E, f'terras|refem|{pid}').randint(4, 12) if Q else TT.MATA['dias']
    _parado(E, pid, n * 6, 'dorme com raiz no pulso')
    if _p(E, pid)['estado'] != 'vivo': return ['Não acorda.']
    ef = _solta_ef(E, pid) + [['pessoa', pid, 'marca.terra', 'poe', None]]
    if Q: ef += gente.lembra(E, Q[0][1], pid, 'fui buscá-lo à mata, e paguei por ele', 1); x = f'Passam {n} dias. Quem lhe corta a raiz é {_nm(E, Q[0][1])}, com terra até os cotovelos. Não diz o que deixou lá.'
    else: ef += [['pessoa', pid, 'carga.' + b, 'soma', -q] for b, q in (_p(E, pid).get('carga') or {}).items() if q]; x = f'Passam {n} dias. Acorda sozinho, e não leva mais nada na carga: a mata cobrou o que havia.'
    _ap(E, 'cacar', ef, f'{_nm(E, pid)} acorda na mata', lid(E, 'mata'), [pid]); return [x, '`caca.py volta` leva-o para casa.' if _saida(E, pid) else '']


# ---------- 5. Vela ----------
@_faz('vela', 'preparo')
def _prep_vela(E, pid, t, a, r, op):
    import estado
    if t.get('blocos'): _nao('O preparo se faz na boca, antes do primeiro bloco: saia da sala e entre de novo.')
    _ap(E, 'masmorra', [['pessoa', pid, 'marca.terra', 'poe', None]], 'arruma-se na boca', t['lid'], [pid]); return _abre(E, pid, 'vela', t['lid'], ''.join(r).replace(',', ''), (estado.descida(E, pid) or {}).get('com') or [])
@_faz('vela', 'escorar')
def _escora(E, pid, t, a, r, op):
    """a obra que acaba com a regra: tantos blocos de homem, contados no lugar (o que já se escorou fica), com 2 de madeira no começo"""
    import estado
    feito = lugar(E, 'vela').get('escora') or 0; pede = TT.VELA['escora']; L = []
    if not feito:
        if (_p(E, pid).get('carga') or {}).get('madeira:1', 0) < 2: _nao('Pede 2 de madeira Incomum na carga dele.')
        _ap(E, 'masmorra', [['pessoa', pid, 'carga.madeira:1', 'soma', -2]], 'a madeira da segunda boca', t['lid'], [pid])
    while feito < pede:
        n = len([q for q in _companhia(E, pid) if q not in (t.get('fora') or {})]); L += _bloco_la(E, pid, 1, 'escora a segunda boca', fazendo='trabalho')
        if _p(E, pid)['estado'] != 'vivo': return L
        feito += n; _ap(E, 'masmorra', _reg_ef(E, 'vela', escora=feito), 'escora a segunda boca', lid(E, 'vela'), [pid]); t = _t(E, pid)
        if feito < pede and (not t or t.get('aviso') or t.get('fora') or (estado.descida(E, pid) or {}).get('fase') != 'anda'): return L + [f'A escora vai a {feito} de {pede}: o que se fez fica.']
    _ap(E, 'masmorra', _reg_ef(E, 'vela', fim=_dia(E)) + [['pessoa', pid, 'marca.terra', 'poe', None]], 'a galeria tem duas bocas', lid(E, 'vela'), [pid]); return L + ['A segunda boca abre, e o vento passa de uma à outra. Esta galeria não mata mais ninguém. Também não assusta mais ninguém.']


# ---------- 6. Calada ----------
@_faz('calada', 'costurar')
def _costura(E, pid, t, a, r, op):
    import teste, estado
    if (_p(E, pid).get('carga') or {}).get('remédio', 0) < 1: _nao('Pede 1 de remédio.')
    q = next((x for x in _companhia(E, pid) if any(f.get('grave') for f in _p(E, x).get('feridas') or [])), None) or _nao('Não há ferida aberta para costurar.')
    _ap(E, 'cura', [['pessoa', pid, 'carga.remédio', 'soma', -1]], 'linha e remédio', t['lid'], [pid]); L = _bloco_la(E, pid, 1, f'costura {_nm(E, q)}')
    if not _vivo_la(E, pid): return L
    x = teste.rola(E, f'costurar {_nm(E, q)}', 'Inteligência', TT.CALADA['costura'], quem=pid); L.append(teste.diz(E, x))
    if not x['passou']: return L + ['A linha rasga. Dá para tentar de novo.']
    n = max(1, round(estado.pv_max(_p(E, q)) * .10)); _ap(E, 'cura', [['pessoa', q, 'pv', 'soma', n], ['pessoa', q, 'marca.curado', 'poe', None]], f'a costura segura em {_nm(E, q)}', t['lid'], [pid, q]); return L + [f'A linha segura: {n} de PV de volta. O que a mão fecha, este chão não abre.']
@_faz('calada', 'desfazer', 'quebrar', 'enterrar', 'desenterrar')
def _peca_calada(E, pid, t, a, r, op):
    import maldicao
    it = E['itens']['itens'].get(r[0] if r else ''); g = _companhia(E, pid); l = t['lid']; tem = lugar(E, 'calada').get('covas') or {}; aplica = lambda ef, x, tipo='investigar': _ap(E, tipo, ef, x, l, [pid]); tira = [['item', it['id'], 'uso', 'poe', None]] if it and it.get('uso') else []
    if a == 'desenterrar':
        if not it or tem.get(it['id']) != pid: _nao('Ele não enterrou isso aqui.')
        L = _bloco_la(E, pid, 1, 'cava'); aplica([['item', it['id'], 'dono', 'poe', pid]] + _reg_ef(E, 'calada', covas={k: v for k, v in tem.items() if k != it['id']}), f"desenterra {it['nome']}"); return L + [f"{it['nome']} está como ficou, sem um risco a mais."]
    if not it or it.get('dono') not in g: _nao('Diga a peça (o id dela), das que a companhia leva.')
    if a == 'enterrar': L = _bloco_la(E, pid, 1, 'enterra uma peça'); aplica(tira + [['item', it['id'], 'dono', 'poe', None], ['item', it['id'], 'onde', 'poe', l]] + _reg_ef(E, 'calada', covas={**tem, it['id']: pid}), f"enterra {it['nome']}"); return L + ['Terra em cima. Feitiço nenhum a acha ali, e só ele sabe onde é.']
    if a == 'desfazer':
        if not it.get('encanto'): _nao('Não há encantamento nela para desfazer.')
        L = _bloco_la(E, pid, 1, 'desfaz um encantamento'); aplica([['item', it['id'], 'encanto', 'poe', None], ['item', it['id'], 'historia', 'junta', f'Dia {_dia(E)}: o encantamento se desfez na Terra Calada']], f"o encantamento de {it['nome']} se desfaz", 'mestre'); return L + ['Sai como poeira, e não queima a mão de ninguém. A essência também se foi.']
    M_ = [(q, m) for q in g for m in maldicao.minhas(_p(E, q)) if it['id'] in (m.get('item'), m.get('peca'), (m.get('condicao') or {}).get('item'))]
    if (x := __import__('forja_alta').ocupada_nao(E, it['id'])): sys.exit(x)      # numa obra, ou na bancada de outro
    if not (it.get('maldita') or M_): _nao('Essa peça não está amaldiçoada: quebrar por quebrar, qualquer pedra serve.')
    L = _bloco_la(E, pid, 1, 'quebra uma peça', esforco='pesado'); aplica([y for q, m in M_ for y in maldicao.quebra(E, q, m['id'], 'a peça se quebrou na Terra Calada')] + [['item', it['id'], 'some']], f"{it['nome']} se quebra na Terra Calada", 'mestre'); return L + [f"{it['nome']} parte em duas, e é só matéria. Ninguém grita."]


# ---------- 7. Areia ----------
def _mare(E):
    """quanto falta para a areia aparecer"""
    n = min((j - E['relogio']['bloco']) % 6 for j in TT.AREIA['janela']); return f'A maré está alta, e baixa daqui a {_bl(n)}: `terras.py faz areia espera` passa 1.' if n else 'A maré está baixa agora: `terras.py faz areia ir perto|meio|longe`.'
@_faz('areia', 'espera')
def _espera_mare(E, pid, t, a, r, op):
    L = _bloco_la(E, pid, 1, 'espera a maré')
    if not _vivo_la(E, pid): return L
    C = _cena(E, pid, _t(E, pid)); passo(C); return L + _grava(E, pid, C, 'espera a maré') + [y for y in (_mare(E), chances(E, pid)) if y]
@_faz('areia', 'ir')
def _vai_areia(E, pid, t, a, r, op):
    N = TT.AREIA; f = (r or [''])[0]; cheia = _lua(E) == 'cheia'
    if f not in N['faixas']: _nao('Escolha a faixa: perto, meio, longe' + (', quarta' if cheia else '') + '.')
    if f == 'quarta' and not cheia: _nao('Essa areia hoje é mar.')
    if f == 'quarta' and (x := ano_cheio(E, 'âmbar-de-véspera')) is not None: _nao(ano_diz(x) + ' Essa faixa hoje é só areia.')
    if t.get('faixa'): _nao('Já está na areia: `terras.py faz areia volta` ou `largar`.')
    if E['relogio']['bloco'] not in N['janela']: _nao('Desce-se na alvorada e ao entardecer. ' + _mare(E))
    L = _bloco_la(E, pid, 1, 'desce à areia')
    if not _vivo_la(E, pid): return L
    C = _cena(E, pid, _t(E, pid)); passo(C, 'ir:' + f); return L + _grava(E, pid, C, 'na Areia do Avesso') + ['`terras.py faz areia volta` corre com o que tem; `terras.py faz areia largar` larga tudo, e chega.']


@_faz('areia', 'largar', 'volta')
def _corre_areia(E, pid, t, a, r, op):
    if not t.get('faixa'): _nao('Ele não está na areia: o mar ainda não lhe pede nada.')
    C = _cena(E, pid, t); passo(C, a); return _grava(E, pid, C, f"{a}, na Areia do Avesso")


# ---------- 8. Fundo do Sino ----------
@_faz('fundo', 'ir')
def _vai_fundo(E, pid, t, a, r, op):
    import estado, ato
    if t: _nao('Ele já está num lugar com regra.')
    if (x := nao_parte(E, pid)): _nao(x)
    p = estado.presente(E, pid, 'embarcar'); O = [x for x in segredo('ONDE')['fundo']['rota'].split('>') if x in E['lugares']]
    if lugar(E, 'fundo').get('fim'): _nao('Naquele mar não toca mais nada.')
    if p['lugar'] not in O: _nao('O barco sai dos portos que ficam de cada lado daquele mar: ' + _e(E['lugares'][x]['nome'] for x in O) + '.')
    if [x for x in op if x not in ('com', 'preparo')]: _nao('`terras.py faz fundo ir com=ID,ID preparo=a,b,c`.')
    com = [c for c in op.get('com', '').split(',') if c]; ano = (lugar(E, 'fundo').get('desceu') or {}).get(pid)
    if ano is not None and _dia(E) - ano < 364: _nao('Uma vez por ano. O corpo sabe por quê.')
    for c in com:
        if c == pid or c not in E['gente'] or _p(E, c)['estado'] != 'vivo' or _p(E, c)['lugar'] != p['lugar'] or estado.fora(E, c): _nao(f'{_nm(E, c)} não pode ir.')
    L = _abre(E, pid, 'fundo', p['lugar'], op.get('preparo', '').replace(',', ''), com); ato.passa(E, pid, 1, 'viagem', texto=f"{p['nome']} vai de barco ao Fundo do Sino", para=False, com=com); x = ano_cheio(E, 'bronze-da-maré')
    return L + ([ano_diz(x) + ' Quem descer agora só traz o que ouvir.'] if x is not None else [])
@_faz('fundo', 'subir')
def _sobe_barco(E, pid, t, a, r, op):
    import ato
    R = sai(E, pid, t['lid']) or dict(L=[])
    if R.get('fica'): return R['L']
    if t.get('toque') or t.get('falhou'): _ap(E, 'viagem', _reg_ef(E, 'fundo', desceu={**(lugar(E, 'fundo').get('desceu') or {}), pid: _dia(E)}), 'o mergulho deste ano', t['lid'], [pid])
    ato.passa(E, pid, 1, 'viagem', texto='o barco volta', para=False, com=[c for c in t.get('com') or [] if _p(E, c)['estado'] == 'vivo' and c not in ficou(E)]); return R['L'] + ['O barco volta ao porto.']
def _sino(E, pid, cera):
    """o que o sino diz a quem desceu sem cera: um pouco mais a cada ano. Quem está no barco também o fica sabendo"""
    x = segredo('SINO'); r = lugar(E, 'fundo'); com = [q for q in _companhia(E, pid) if q != pid]; o = r.get('ouviu') or []
    if cera or not x: return ['Com a cera, não ouviu o que o sino diz.']
    _ap(E, 'viagem', _reg_ef(E, 'fundo', ouviu=(o + [_dia(E)])[-3:]), 'o que o sino disse', _t(E, pid)['lid'], [pid]); return [f'O sino diz nomes: {x[min(len(x) - 1, len(o))]}.' + (f' Na volta, {_nm(E, com[0])} pergunta, e ele conta.' if com else '')]


# ---------- 10. Posto ----------
def _posto_vazio(E, como):
    l = lid(E, 'posto'); p = (E['lugares'].get(l) or {}).get('perigo', 1); return _reg_ef(E, 'posto', vazio=_dia(E), aberta=como, fim=_dia(E)) + ([['lugar', l, 'perigo', 'poe', p + 1]] if l and p < 3 else [])
@_faz('posto', 'render')
def _rende(E, pid, t, a, r, op):
    q = r[0] if r else None
    if lugar(E, 'posto').get('vazio'): _nao('Não há ninguém para render.')
    if t.get('aberta') or lugar(E, 'posto').get('aberta'): _nao('A porta já está aberta. ' + _passagem(E))
    if q not in _companhia(E, pid) or q == pid: _nao('Diga quem dos seus fica no lugar dele.')
    s = _saida(E, pid); ef = [['pessoa', q, 'marca.caca', 'poe', None]] + _fica_ef(E, q, 'posto', t['lid'], 'guarda', TT.POSTO['dias']) + [oc_ef('rendido', _dia(E)), ['pessoa', pid, 'marca.terra', 'poe', dict(t, aberta='render')]] + ([['pessoa', pid, 'marca.caca', 'poe', dict(s, com=[c for c in s.get('com') or [] if c != q])]] if s else [])
    _ap(E, 'cacar', ef + _reg_ef(E, 'posto', aberta='render'), f'{_nm(E, q)} rende o guarda', t['lid'], [pid, q]); return [f'{_nm(E, q)} pega a lança. O velho olha a mão vazia, deita-se ali mesmo no chão, e dorme. A porta está aberta. `terras.py faz posto buscar {q}`, antes de {TT.POSTO["dias"]} dias.', _passagem(E)]
@_faz('posto', 'senha', 'verdade', 'enganar', 'pedir')
def _fala_posto(E, pid, t, a, r, op):
    if t.get('aberta') or lugar(E, 'posto').get('aberta'): _nao('A porta já está aberta. ' + _passagem(E))
    L = _bloco_la(E, pid, ATOS['posto'][a][0], 'lê os papéis da casa') if ATOS['posto'][a][0] else []
    if not _vivo_la(E, pid): return L
    C = _cena(E, pid, _t(E, pid)); passo(C, a); como = C.t.get('aberta'); L += _grava(E, pid, C, f'{a}, no Posto do Último Guarda')
    if como:
        if como != 'pedir': _ap(E, 'cacar', _reg_ef(E, 'posto', aberta=como), 'o guarda abre', t['lid'], [pid])      # quem pediu passa só nesta ida
        L += _abriu(E, pid, como) + [_passagem(E, como == 'pedir')]
    return L
def _porta_dele(E):
    """(a masmorra, a boca) para onde a porta do posto dá, ou None se o mundo não a tem"""
    mid, k = (segredo('ONDE').get('posto') or {}).get('boca') or (None, None); return (mid, k) if k in ((E['lugares'].get(mid) or {}).get('bocas') or {}) else None
def _passagem(E, so=False):
    x = _porta_dele(E); k = _mod('estado').eu(E); s = _saida(E, k) if k else None; com = (s or {}).get('com') or []      # quem veio na saída vai, se ele o disser
    return f"Por ali se passa: `masmorra.py descer {x[0]} boca={x[1]}{' com=' + ','.join(com) if com else ''}`" + (', só nesta ida: depois de `caca.py volta`, a porta torna a fechar.' if so else '.') if x else ''
def pelo_posto(E, pid, mid, boca):
    """ele está no posto, na saída, com a porta aberta, e é por ela que quer descer: desce dali mesmo"""
    t = _t(E, pid); s = _saida(E, pid)
    return bool(t and t['k'] == 'posto' and s and s['ermo'] == t['lid'] and s.get('fase') in (None, 'procura') and (t.get('aberta') or lugar(E, 'posto').get('aberta')) and (mid, boca) == _porta_dele(E))
def deixa_o_posto(E, pid):
    """fecha a ida e a saída sem o caminho de volta: passou pela porta"""
    import caca
    s = _saida(E, pid); sai(E, pid, s['ermo']); s = _saida(E, pid) or s
    _ap(E, 'cacar', [['pessoa', pid, 'marca.caca', 'poe', None]] + caca._soltam(E, s), f'{_nm(E, pid)} passa pela porta do posto', s['ermo'], [pid])
def _abriu(E, pid, como):
    """o que a palavra faz dele: com a verdade (ou a senha) acabou o posto, e ele vai a pé ver quem deixou; enganado, fica"""
    import gente
    c = segredo('CUSTODIO'); k = c.get('pid'); q = E['gente'].get(k)
    if not q or q['estado'] != 'vivo': return []
    if como == 'enganar': return ['Ele fica no posto dele, contente. Um dia há de saber.']
    if como == 'pedir': return ['Fica de lado, só desta vez, e olha para outro lugar.']
    v = c['filha'] if c['filha'] in E['lugares'] else c['povoado']; _ap(E, 'variedade', [['pessoa', k, 'marca.some', 'poe', None], ['pessoa', k, 'lugar', 'poe', v]] + gente.lembra(E, k, pid, 'disse-lhe a verdade, e ele largou o posto', 4) + _posto_vazio(E, como), 'o guarda larga o posto', v, [k]); return ['Encosta a lança à parede, direita. "Então posso ir", ele diz. E vai, a pé, sem perguntar o caminho.']


# ---------- 11. Cratera ----------
@_faz('cratera', 'lei')
def _lei(E, pid, t, a, r, op):
    q = (r or [''])[0].replace('quinhao', 'quinhão'); x = lugar(E, 'cratera'); n = len(_companhia(E, pid))
    if q not in ('aberta', 'quinhão', 'fechada'): _nao('A lei é uma de três: `aberta` (uma unidade por grupo), `quinhão` (uma dele, e um favor de cada um), `fechada` (todas).')
    if x.get('lei'): _nao(f"Já há lei: {x['lei'][0]}. Só quem fizer a conta em voz alta (`dividir`) a quebra.")
    if n < TT.CRATERA['tres'] or q == 'quinhão' and n < 4: _nao('Lei é de quem tem gente para a dizer: três, e quatro para o quinhão.')
    _ap(E, 'cacar', _reg_ef(E, 'cratera', lei=[q, pid], chegou=None), f'{_nm(E, pid)} dita a lei do buraco: {q}', t['lid'], [pid])
    return [f'Ele diz a lei em voz alta, e ninguém tem mais gente para dizer outra: {q}.', dict(aberta='Uma por grupo, a dele também. Quem chega tira a sua e senta-se longe: há menos mão no cabo.', fechada=f'É tudo dele, enquanto lá estiver. Cada grupo que chega vai olhá-lo na cara: recua, ou briga. Se ele não estiver, em {TT.CRATERA["espera"]} dias servem-se.')
            .get(q, 'Uma dele, uma de cada grupo que chega, e cada um fica a dever-lhe a parte que levou em paz.')] + [y for y in [chances(E, pid)] if y]
@_faz('cratera', 'dividir')
def _divide(E, pid, t, a, r, op): C = _cena(E, pid, t); passo(C, 'dividir'); L = ['Conta as unidades em voz alta. Faz-se silêncio, e depois todos falam ao mesmo tempo. Não há mais lei.'] + _grava(E, pid, C, 'a conta em voz alta'); _ap(E, 'cacar', _reg_ef(E, 'cratera', lei=None), 'a lei do buraco se quebra', t['lid'], [pid]); return L
@_faz('cratera', 'palavra')
def _palavra(E, pid, t, a, r, op):
    x = lugar(E, 'cratera'); v = next((y for y in E['lugares'][x['lid']].get('vizinhos') or [] if (E['lugares'].get(y) or {}).get('pop')), None)
    if x.get('palavra') or not x.get('lei') or x['lei'][1] != pid or not v: _nao('O dono do pasto olha para quem dita a lei. Não é ele.')
    if _p(E, pid)['moedas'] < 10: _nao('O dono do pasto perdeu dez de prata em capim: comece por aí.')
    _ap(E, 'servico', [['pessoa', pid, 'moedas', 'soma', -10], ['estoque', v, 'prata', 'soma', 10]] + _reg_ef(E, 'cratera', palavra=1, ate=x.get('ate', _dia(E)) + 7), 'paga o capim ao dono do pasto', v, [pid]); return ['Foi o primeiro a perguntar de quem era o chão. O dono aperta-lhe a mão, e diz aos outros que ali manda quem o ouviu.']


# ---------- 12. Campo ----------
@_faz('campo', 'lado')
def _toma_lado(E, pid, t, a, r, op):
    """tomar um lado: só a quem perguntou, no escuro ou na neblina; da primeira vez a tela diz o que isso é, e a luta fica para o comando seguinte"""
    q = (r or [''])[0]; C = _cena(E, pid, t); ca = segredo('CAMPO')['casas']; nome = lambda c: f" ({(E['mundo'].get('casas') or {}).get(c, {}).get('nome', 'os outros')})" if 'a' in (t.get('preparo') or '') else ''
    if C.t.get('calmo'): _nao('Os mortos já se deitaram: não há a quem dizer.')
    if not C.t.get('perg'): _nao('Ninguém lhe perguntou de que lado ele é.')
    if not C.esc: _nao('De dia não há a quem dizer.')
    if q not in ('a', 'b'): _nao(f'Diga de que lado: `terras.py faz campo lado a`{nome(ca[0])} ou `lado b`{nome(ca[1])}.')
    passo(C, 'lado:' + q); return _grava(E, pid, C, f'de que lado, {T_["campo"]["em"]}')
@_faz('campo', 'quem_venceu')
def _venceu(E, pid, t, a, r, op):
    """uma das duas casas, ou o empate: a verdade do livro acaba com a guerra de uma, e a manda atrás da outra; a mentira segura enquanto ninguém contar"""
    import teste
    q = (r or [''])[0]; x = lugar(E, 'campo'); S = segredo('CAMPO'); ca = S['casas']; L = []; nome = lambda c: (E['mundo'].get('casas') or {}).get(c, {}).get('nome', 'os outros'); sabe = 'a' in (t.get('preparo') or '')
    if x.get('contado'): _nao('Já ouviram isso, e foram-se deitar.')
    if q not in ('a', 'b', 'empate'): _nao(f"Diga quem venceu: `a`{' (' + nome(ca[0]) + ')' if sabe else ''}, `b`{' (' + nome(ca[1]) + ')' if sabe else ''} ou `empate`.")
    if E['relogio']['bloco'] not in ESC and not t.get('perg'): _nao('De dia não há a quem dizer.')
    if q == 'empate':
        z = teste.rola(E, 'dizer aos mortos que empataram', 'Carisma', TT.CAMPO['mente'] - TT.DESCONTO * sabe, quem=pid); L.append(teste.diz(E, z))
        if not z['passou']: C = _cena(E, pid, t); passo(C); return L + ['Ninguém se deita.'] + _grava(E, pid, C, 'mentiu mal aos mortos')
        _ap(E, 'cacar', _reg_ef(E, 'campo', contado='empate') + [['pessoa', pid, 'marca.terra', 'poe', dict(t, calmo=1)]], 'disse que empataram', t['lid'], [pid]); return L + ['Olham uns para os outros. O mais velho dos dois lados encolhe os ombros, e deita-se. Descansam enquanto ninguém da companhia contar.']
    c = ca['ab'.index(q)]
    if c != S['venceu']: C = _cena(E, pid, t); passo(C); return ['"Não", diz um deles, sem raiva. "Eu estava lá."'] + _grava(E, pid, C, 'disse a casa errada')
    _ap(E, 'cacar', _reg_ef(E, 'campo', contado=q, sai=[_dia(E) + 3, c], volta=[_dia(E) + S['volta'], c]) + [['pessoa', pid, 'marca.terra', 'poe', dict(t, calmo=1)]], 'disse quem venceu', t['lid'], [pid]); return [f'A metade que venceu tira o elmo. A outra não discute: vira-se, e começa a andar para as terras {__import__('estado').de_nome(nome(c))}. Ninguém olha para trás.']
@_faz('campo', 'paz')
def _paz(E, pid, t, a, r, op):
    S = segredo('CAMPO'); g = _companhia(E, pid); a_, b_ = S['casas']
    if not any(_p(E, q).get('casa') == a_ for q in g) or not (S['vivo'] in g or any(_p(E, q).get('casa') == b_ for q in g)): _nao('Pede um vivo de cada uma das duas casas, juntos, ali. De uma, há muitos. A outra já não usa o nome.')
    L = _bloco_la(E, pid, TT.CAMPO['enterra'], 'enterram as bandeiras', esforco='pesado')
    if not _vivo_la(E, pid): return L
    V = dict(E['lugares'][t['lid']].get('veios') or {}); V['ferro-de-ceifa'] = V.get('ferro-de-ceifa', 0) + 4; _ap(E, 'cacar', _reg_ef(E, 'campo', fim=_dia(E), paz=1) + [['lugar', t['lid'], 'veios', 'poe', V], ['pessoa', pid, 'marca.terra', 'poe', None]], 'as bandeiras na mesma cova', t['lid'], g); return L + ['Quatro blocos de pá, e duas bandeiras na mesma cova. De noite vem a neblina, e passa. O ferro dali fica manso.']


# ---------- 13. Passo ----------
@_faz('passo', 'cruzar')
def _cruzar(E, pid, t, a, r, op):
    B = _mod('elementos')
    if B and hasattr(B, 'fechado') and B.fechado(E, t['lid']): _nao('A boca está fechada: a luz do fundo é parede.')
    vem = t.get('vem')
    if not (vem or set('ac') & set(t.get('preparo') or '') or _contrapeso(E, pid)): _nao('Nada pesa do outro lado: o corredor dá em pedra. Só cruza quem encontra peso igual vindo de lá.')
    L = _bloco_la(E, pid, 1, 'entra no corredor')
    if not _vivo_la(E, pid): return L
    C = _cena(E, pid, _t(E, pid), peso_igual=_contrapeso(E, pid)); C.t['vem'] = vem; passo(C, 'cruzar'); return L + _grava(E, pid, C, 'cruza o Passo')
def _contrapeso(E, pid):
    """o corpo de quem já ia por ali, levado pela companhia, serve de peso uma vez (o Mestre o diz em `oculto['terras/contrapeso'] = PID`)"""
    return oc(E, 'contrapeso') == pid
def _cruza(E, pid, certo):
    """saem na outra boca: a companhia muda de vale, e a saída continua do lado de lá"""
    import estado
    t = _t(E, pid); s = _saida(E, pid); o = _outra(E, t['lid']) if t else None; casa = next((v for v in (E['lugares'].get(o) or {}).get('vizinhos') or [] if (E['lugares'].get(v) or {}).get('pop')), None)
    if not s or not casa: return []
    com = list(s.get('com') or []); g = [pid] + com; r = lugar(E, 'passo'); sabem = sorted(set((r.get('sabem') or []) + g))
    _ap(E, 'viagem', [['pessoa', q, 'lugar', 'poe', casa] for q in g] + [['pessoa', pid, 'marca.caca', 'poe', dict(s, ermo=o, casa=casa, recanto=None)], ['pessoa', pid, 'marca.terra', 'poe', None]] + [['pessoa', q, 'marca.caca', 'poe', dict(de=pid, ermo=o)] for q in com] + _reg_ef(E, 'passo', sabem=sabem) + ([oc_ef('contrapeso', None)] if oc(E, 'contrapeso') == pid else []), f'{_nm(E, pid)} sai na outra boca', o, g)
    return [f"Do outro lado {_vb(E['lugares'][o]['nome'], 'é', 'são')} {E['lugares'][o]['nome']}, e a hora é a mesma. `caca.py volta` chega {estado.em(E, casa)}."] + ([] if certo else ['O que ele levava na carga não saiu com ele.']) + (['Já são muitos a saber deste caminho. Uma guerra também saberia usá-lo.'] if len(sabem) >= TT.PASSO['sabem'] and len(sabem) > len(r.get('sabem') or []) else [])
@_faz('passo', 'murar')
def _mura(E, pid, t, a, r, op):
    L = _bloco_la(E, pid, 2, 'levanta um muro', esforco='pesado')
    if not _vivo_la(E, pid): return L
    ef = [['lugar', x, 'veios', 'poe', {m: n for m, n in E['lugares'][x]['veios'].items() if m != 'ferro-da-outra-margem'}] for x in (t['lid'], _outra(E, t['lid'])) if (E['lugares'].get(x) or {}).get('veios')]; _ap(E, 'cacar', _reg_ef(E, 'passo', fim=_dia(E)) + ef + [['pessoa', pid, 'marca.terra', 'poe', None]], 'mura o Passo', t['lid'], [pid]); return L + ['Pedra sobre pedra, até o vento parar. Do outro lado, alguém bate duas vezes, e desiste.']


# ---------- 14. Lenta ----------
_QUIETO = set()
@G.em('bloco', ordem=81)
def _corpo_quieto(E, pid, esforco, dorme):
    """o tempo que só passa lá fora: o corpo de quem está na sala (ou enraizado) não o sente"""
    if pid not in _QUIETO: return []
    import corpo
    return [[y[0], y[1], y[2], y[3], -y[4]] for y in corpo.bloco(E, pid, esforco, dorme) if len(y) == 5 and y[2] in ('fome', 'sono', 'cansaco') and y[3] == 'soma']
def _parado(E, pid, n, texto):
    import ato
    g = _companhia(E, pid); _QUIETO.update(g)
    try: return ato.passa(E, pid, n, _tipo(E, pid), texto=texto, para=False, com=[c for c in g if c != pid])
    finally: _QUIETO.clear()
def _um_dia_fora(E, pid, n): return _parado(E, pid, n, 'lá fora o dia corre')
def _saudade(E, pid, d0):
    """quem volta depois de dez dias perde 1 de laço com cada um que o esperava, por dezena"""
    import gente
    n = (_dia(E) - d0) // TT.LENTA['laco']; Q = [k for k, p in sorted(E['gente'].items()) if n > 0 and p['estado'] == 'vivo' and k != pid and k not in _companhia(E, pid) and gente.afeto(E, k, pid)[0] >= 40][:12]; return [y for k in Q for y in gente.lembra(E, k, pid, f'sumiu {n * 10} dias, e não mandou dizer', -1)]
def _dorme(E, pid, n):
    """adormeceu na areia lenta: um mês lá fora; com alguém na boca que o chame, um dia"""
    t = _t(E, pid); d0 = _dia(E); n = 1 if t and 'a' in (t.get('preparo') or '') else n; _parado(E, pid, n * 6, 'dorme na areia lenta')
    if _p(E, pid)['estado'] != 'vivo': return []
    _ap(E, _tipo(E, pid), [['pessoa', q, 'sono', 'soma', -_p(E, q)['corpo']['sono']] for q in _companhia(E, pid) if _p(E, q)['corpo'].get('sono')] + _saudade(E, pid, d0), 'acorda na sala', None, [pid]); return ['Alguém grita o nome dele da boca, e ele acorda: foi um dia.' if n == 1 else f'Lá fora passaram {_dia(E) - d0} dias.']
def devagar(E, q):
    """quantas vezes mais devagar corre o tempo de quem está deitado na Sala da Areia Lenta (1 = o de todos): quem conta um prazo no corpo de alguém pergunta aqui"""
    v = ficou(E).get(q) if vale(E) else None; return TT.LENTA['vezes'] if v and v['como'] == 'deitado' else 1
def _deitados(E):
    """os relógios que já existem no mundo, para quem está deitado: a maldição só anda um dia em seis"""
    d = _dia(E)
    for q, v in sorted(ficou(E).items()):
        M_ = [m for m in _p(E, q).get('maldicoes') or [] if isinstance(m, dict)] if q in E['gente'] and v['como'] == 'deitado' else []
        if M_ and (d - v['desde']) % devagar(E, q): _ap(E, 'maldicao', [['maldicao', q, m['id'], 'suspensa', d] for m in M_ if (m.get('suspensa') or -1) < d], '(segredo do Mestre) na areia lenta, o mal também dorme', v['lid'], [q])
@_faz('lenta', 'deixar')
def _deita(E, pid, t, a, r, op): return _larga_la(E, pid, t, r, 'lenta', 'deitado', 'Diga quem fica deitado ali, dos que vieram.', '{q} fecha os olhos, e o peito demora a subir. Seis dias cá fora são um dele, para tudo: a praga que lhe corre no sangue anda seis vezes mais devagar, e a cura também: seis noites ali valem uma. `terras.py faz lenta buscar {k}` o levanta.')
def _larga_la(E, pid, t, r, k, como, falta, diz):
    q = r[0] if r else None
    if q not in _companhia(E, pid) or q == pid: _nao(falta)
    s = _saida(E, pid); _ap(E, 'cacar', [['pessoa', q, 'marca.caca', 'poe', None]] + _fica_ef(E, q, k, t['lid'], como, 99999) + ([['pessoa', pid, 'marca.caca', 'poe', dict(s, com=[c for c in s.get('com') or [] if c != q])]] if s else []), f"{_nm(E, q)} fica {T_[k]['em']}", t['lid'], [pid, q]); return [diz.format(q=_nm(E, q), k=q)]
@_faz('lenta', 'fundo')
def _fundo_lenta(E, pid, t, a, r, op):
    S = segredo('LENTA'); x = lugar(E, 'lenta')
    if x.get('fundo') != 'gente': _nao('A sala acaba numa parede de areia. Mais para dentro, só deitado, e ninguém voltou para dizer quanto custa.' if not x.get('fundo') else 'Não há mais ninguém lá.')
    d0 = _dia(E); _parado(E, pid, S['fundo'] * S['dias'] * 6, 'arrasta-se até o fundo da sala')
    if not _vivo_la(E, pid): return []
    q = _gente(E, S['quem'], 'Lourenço', 'nobre', S['idade'], 6, 'humano', t['lid'], S['sobre'], casa='c_terigar' if 'c_terigar' in (E['mundo'].get('casas') or {}) else None); _ap(E, 'cacar', _reg_ef(E, 'lenta', fundo='vazio') + _saudade(E, pid, d0) + [['ferida', q, 'abre', 'tronco', True]] + _entra(E, pid, q), 'levanta quem estava deitado', t['lid'], [pid, q]); return [f'Dois blocos de braço, no escuro. Lá fora passaram {_dia(E) - d0} dias. No fundo há um rapaz com um ferro de lança no lado, e a roupa é de outro tempo. Abre os olhos e pergunta quem ganhou. Sem cura de verdade, não dura.']


# ---------- 15. Encruzilhada ----------
@G.em('viagem.bloco', ordem=60)
def _falta_uma(E, pid, v):
    """de noite, uma vez em muitas: onde o mapa tem três caminhos há quatro"""
    import estado, caixa
    if not vale(E) or pid != eu(E) or _viva(E, pid) or E['relogio']['bloco'] not in ESC or oc(E, 'achado_em'): return []
    N = TT.ENCRUZILHADA; r = lugar(E, 'encruzilhada')
    if sum(1 for k in T_ if lugar(E, k).get('aberto') and k not in ('mar', 'encruzilhada')) < N['lugares'] or _dia(E) - (r.get('ult') or -999) < N['espera'] or v.get('feitos', 0) >= v.get('longe', 0): return []
    prazo = bool(caixa.abertos(E)) or any(pid in (m.get('tomou'), m.get('quem'), m.get('de_quem')) and not m.get('fim') for m in (E['mundo'].get('missoes') or {}).values() if isinstance(m, dict))
    if estado.sorte(E, f'terras|quatro|{pid}').random() >= 1 / (N['chance'] if prazo else N['sem_prazo']): return []
    n = 5 if _despertar(E) > segredo('CORVO').get('encruzilhada', 999) and not r.get('quinto') else 4
    _ap(E, 'viagem', [['pessoa', pid, 'marca.terra', 'poe', dict(k='encruzilhada', lid=v['estrada'], conta=0, blocos=0, com=list(v.get('com') or []), fora={}, limpa=1)]] + _reg_ef(E, 'encruzilhada', ult=_dia(E), aberto=r.get('aberto') or _dia(E), **({'quinto': _dia(E)} if n == 5 else {})) + pagina_ef(E, pid, 'encruzilhada', 'visto'), 'quatro caminhos onde havia três', v['estrada'], [pid])
    return [f"{'Cinco' if n == 5 else 'Quatro'} caminhos, onde o mapa tem três. Uma placa com o nome dele, e a letra ainda molhada." + (' O quinto desce.' if n == 5 else ''), 'Junto ao poste, uma erva que não estava lá quando olhou da primeira vez.', '`terras.py faz encruzilhada colher` (1 bloco) · `deixar_ir` (segue a placa, e não chega aonde ia) · `passar`.']
@G.em('viagem.segura', ordem=60)
def _placa(E, pid, v):
    t = _t(E, pid) if vale(E) else None; return 'A encruzilhada espera: `terras.py faz encruzilhada colher | deixar_ir | passar`.' if t and t['k'] == 'encruzilhada' else None
def _onde_falta(E, v):
    """o povoado em que uma frente está a um passo do fim, a até quatro dias dele"""
    import frentes, regiao
    L = []
    for k, f in frentes.ativas(E).items():
        n = len(f['passos']) if isinstance(f.get('passos'), list) else f.get('passos', 6); falta = n - f.get('passo', 0)
        if falta != 1 or f.get('onde') in (v['sai'], v['para']) or not (E['lugares'].get(f.get('onde')) or {}).get('pop'): continue
        c = regiao.caminho(E, v['sai'], f['onde']); b = sum(E['lugares'][e].get('longe') or 1 for e, _ in c) if c else 999
        if b <= TT.ENCRUZILHADA['dias'] * 6: L.append((b, f['onde'], k))
    return min(L)[1] if L else None
@_faz('encruzilhada', 'colher', 'deixar_ir', 'passar')
def _escolhe(E, pid, t, a, r, op):
    import viagem, estado
    if a == 'deixar_ir' and perdeu(E, pid, 'letra'): _nao('A placa é traço, e o nome dele também: não há o que seguir.')
    v = estado.viagem(E, pid); fecha = [['pessoa', pid, 'marca.terra', 'poe', None]]; fim = 'Quando se vira, os caminhos são três. `viagem.py segue`.'
    if a == 'colher':
        L = _bloco_la(E, pid, 1, 'cava devagar em volta da raiz'); b = _bem(E, 'erva-andeja'); _ap(E, 'viagem', ([['pessoa', pid, 'carga.' + b, 'soma', 1]] if b else []) + fecha, 'a erva da encruzilhada', t['lid'], [pid]); return L + ['Vem com raiz e tudo, e anda na mão.' if b else 'Quando fecha a mão, ela já está dois passos adiante. Ninguém lhe ensinou ainda como se pega.', fim]
    x = _onde_falta(E, v) if a == 'deixar_ir' and v else None
    if not x: _ap(E, 'viagem', fecha, 'passa pela placa', t['lid'], [pid]); return [('Segue a placa cem passos, e ela dá na mesma moita. ' if a == 'deixar_ir' else 'Não olha para a placa. ') + fim]
    n = max(0, v['longe'] - v['feitos']); _passa(E, pid, n, 'segue a placa')
    if _p(E, pid)['estado'] != 'vivo': return ['Não chegou.']
    v = dict(estado.viagem(E, pid)); era = v['para']; v.update(para=x, feitos=v['longe']); _ap(E, 'viagem', [['pessoa', pid, 'marca.viagem', 'poe', v]] + fecha, 'a placa o leva', t['lid'], [pid]); return [viagem.chega(E, pid, [f"Não é {E['lugares'][era]['nome']}. E ele chega à hora de uma coisa que não esperava por ninguém."])]


# ---------- 16. Terceiro Sino ----------
@_faz('terceiro', 'bater')
def _bate(E, pid, t, a, r, op):
    x = lugar(E, 'terceiro'); L = []
    if t.get('caiu'): _nao('A galeria caiu: não há onde bater.')
    if not t.get('n'):
        u = (x.get('foi') or {}).get(pid)
        if u is not None and _dia(E) - u < TT.TERCEIRO['dias']: _nao('Uma ida a cada trinta dias: a galeria tem de assentar.')
        L += _licenca(E, pid)                                # primeiro a licença (ou a lei de Grundar, com tudo o que ela grava); só depois a galeria conta esta ida
        if not _vivo_la(E, pid): return L
        x = lugar(E, 'terceiro'); t = _marca_t(E, pid, 'começa a bater', mais=x.get('mais') or None); _ap(E, 'cacar', _reg_ef(E, 'terceiro', foi={**(x.get('foi') or {}), pid: _dia(E)}, mais=0), 'o primeiro golpe', t['lid'], [pid])
    n = t.get('n', 0); C = _cena(E, pid, t, mais=t.get('mais', 0)); passo(C, 'bater'); L += _grava(E, pid, C, 'bate abaixo do Terceiro Sino')
    if (n + 1) % TT.TERCEIRO['bloco'] == 0 and _vivo_la(E, pid): L += _bloco_la(E, pid, 1, 'bate abaixo do Terceiro Sino', esforco='pesado')
    t = _t(E, pid) or {}; return L + [f"{n + 1} golpe{'s' if n else ''}; {t.get('tirado', 0)} de metal." + (' Na saída, `terras.py faz terceiro metade boca|bancada`.' if t.get('tirado', 0) >= 2 else '')]
def _bancada(E, pid):
    """quem pode responder por ele: gente de Grundar, que vive em Grundar e lhe quer bem. Quem veio com ele, ou é de outra terra, não senta na Bancada"""
    import gente, estado
    R = _mod('reinos'); G_ = _companhia(E, pid)
    return [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and k not in G_ and (p.get('marca') or {}).get('de_reino') == 'r_grundar' and R.reino_de(E, p['lugar']) == 'r_grundar' and not estado.fora(E, k) and gente.afeto(E, k, pid)[0] >= TT.TERCEIRO['laco']] if R else []
def _licenca(E, pid):
    """dois da Bancada que lhe queiram bem deixam-no bater; sem isso é crime de Grundar, e a pena é da área das leis (ela confere, pune e grava: aqui só se lê o que ela diz)"""
    import estado
    R = _mod('reinos')
    if R is None: return []
    Q = _bancada(E, pid)
    if len(Q) >= 2: return [f'{_nm(E, Q[0])} e {_nm(E, Q[1])} respondem por ele na Bancada: tem licença, e metade é dela.']
    f = getattr(R, 'crime', None); L = [x for x in (f(E, pid, 'terceiro_sino') or [] if f else []) if isinstance(x, str)]
    x = (_p(E, pid).get('marca') or {}).get('detido') or {}; preso = [y for y in L if y.startswith('Fica detido')]; L = [y for y in L if y not in preso]; pena = bool(preso or len(L) > 1 and any(z in y for y in L for z in ('procurado', 'acusado')))
    if pena: L = [y.replace('Foi a primeira vez: aviso', 'Foi a primeira vez: a pena é a menor') for y in L]
    if preso and x.get('desde') is not None and x.get('ate') and 'viu' not in x and x.get('onde') in E['lugares']:      # a cela é em cima: a pena fica guardada na ida, e começa quando ele sobe
        _ap(E, 'cacar', [['pessoa', pid, 'marca.detido', 'poe', None], ['pessoa', pid, 'marca.terra', 'poe', dict(_t(E, pid), pena=x)]], 'a pena espera em cima', _t(E, pid)['lid'], [pid])
        return ['Ninguém da Bancada respondeu por ele: isto, em Grundar, é crime.'] + L + [f"A pena começa quando ele subir: {_un(x['ate'] - x['desde'], 'dia')} detido {estado.em(E, x['onde'])} (`reinos.py solta`: por fiador, por fuga ou pela pena)."]
    return ['Ninguém da Bancada respondeu por ele: isto, em Grundar, é crime.'] + L + (['O martelo ainda está na mão dele. A pena espera-o em cima.'] if pena else [])
@_faz('terceiro', 'largar')
def _larga_metal(E, pid, t, a, r, op):
    c = {b: n for b, n in (_p(E, pid).get('carga') or {}).items() if b.startswith('metal') and n}; pr = t.get('preparo') or ''; _ap(E, 'cacar', [['pessoa', pid, 'carga.' + b, 'soma', -n] for b, n in c.items()] + [['pessoa', pid, 'marca.terra', 'poe', dict(t, tirado=0, preparo=pr + ('' if 'c' in pr else 'c'))]], 'larga o metal', t['lid'], [pid]); return ['Larga o metal no chão da galeria. A saída fica livre.']
@_faz('terceiro', 'metade')
def _metade(E, pid, t, a, r, op):
    q = (r or [''])[0]; c = {b: x for b, x in (_p(E, pid).get('carga') or {}).items() if b in ('metal:1', 'metal:2') and x}; m = min(t.get('tirado', 0) // 2, sum(c.values())); f = m; ef = []; l = (E['lugares'][t['lid']].get('vizinhos') or [None])[0]
    if q not in ('boca', 'bancada'): _nao('Metade para quem: `boca` (deixa ali, como os velhos fazem) ou `bancada`.')
    if m < 1: _nao('Não tirou o bastante para repartir.')
    for b in sorted(c):
        k = min(f, c[b]); f -= k
        if k: ef += [['pessoa', pid, 'carga.' + b, 'soma', -k]] + ([['estoque', l, b, 'soma', k]] if q == 'bancada' and l else [])
    _ap(E, 'cacar', ef + [['pessoa', pid, 'marca.terra', 'poe', dict(t, tirado=0)]] + (_reg_ef(E, 'terceiro', mais=segredo('TERCEIRO')['sobe']) if q == 'boca' else []), 'reparte o metal', t['lid'], [pid]); return [f'Deixa {m} de metal na boca da galeria, onde há marca de prato velho.' if q == 'boca' else f'Separa {m} de metal para a Bancada.']


# ---------- 17. Boca do Eco ----------
def _troca_poco(E, pid, n):
    """fica no patamar o que o poço lhe tirou, e a coisa dali sobe com ele: uma por ida"""
    if not n: return ['Ainda não desceu patamar nenhum.']
    B = TT.BOCA[n - 1]; r = lugar(E, 'boca'); foi = r.get('foi') or []; t = _t(E, pid); m = _p(E, pid).get('marca') or {}
    if n in foi or t.get('subiu') or t.get('trocou'): return ['Já não há nada neste patamar: alguém levou.' if n in foi else 'Uma coisa por ida: a mão não segura a segunda.']
    X = segredo('POCO')[n - 1]; f = dict(m.get('terra_fica') or {}); ef = _reg_ef(E, 'boca', foi=foi + [n]) + [['pessoa', pid, 'marca.terra', 'poe', dict(t, trocou=n)], ['pessoa', pid, 'marca.terra_leva', 'poe', list(m.get('terra_leva') or []) + [n]]] * bool(X.get('dono')); L = [f"Larga ali {B['nome']}, e pega {X['n']}, {X['t']}." + (f" {_cap(_dica(E, X))}." if X.get('dono') else '')]
    if B['dias']: f[B['k']] = _dia(E) + B['dias']; ef.append(['pessoa', pid, 'marca.terra_fica', 'poe', f]); L.append(f"Quando subir, {B['nome']} fica{'m' if ' e ' in B['nome'] else ''} lá: {B['dias']} dias.")
    else: ef += _esquece(E, pid, L)
    _ap(E, 'investigar', ef, f"deixa {B['nome']} na Boca do Eco", t['lid'], [pid])
    if X.get('dono'): return L + ['Em cima, a coisa se devolve (`terras.py faz boca devolver PESSOA`) ou se vende (`terras.py faz boca vender PESSOA`).']
    return L + [X['diz']] + (acha(E, pid) or ['Depois a corda para, e do outro lado ninguém puxa mais.'])      # o que não sobe usa-se ali mesmo


def _praca_do_poco(E, X):
    """a terra de onde a coisa é: a escrita na tabela, ou uma que a semente do mundo escolhe entre as de casa"""
    import estado
    D = X['dono']
    if D.get('onde'): return D['onde']
    R = _mod('reinos'); V = sorted(k for k, l in E['lugares'].items() if l.get('pop') and l.get('tipo') in ('vila', 'aldeia') and (not R or R.reino_de(E, k) == R.HOJE)); return (estado.sorte_fixa(E, 'terras|poco|terra').choice(V),) if V else ()
def _dica(E, X):
    O = [E['lugares'][x]['nome'] for x in _praca_do_poco(E, X) if x in E['lugares']]; return X['dica'].format(onde=_e(O[:1]) or 'uma terra que ninguém daqui conhece')
def _e_dono(E, X, q):
    """a coisa é desta pessoa? (a que a perdeu; ou, sem ela no mundo, quem guarda o que é da casa dela)"""
    D = X['dono']; p = _p(E, q); vivo = [x for x in D.get('ids') or () if (E['gente'].get(x) or {}).get('estado') == 'vivo']
    return q in vivo if vivo else p['lugar'] in _praca_do_poco(E, X) and p.get('papel') in D['papel']
@_faz('boca', 'devolver', 'vender')
def _do_poco(E, pid, t, a, r, op):
    """a coisa que subiu com ele: volta a quem é dela, e essa pessoa conta o que sabe; ou vira prata na mão de quem compra, e acabou"""
    import estado, gente
    T0 = list((_p(E, pid).get('marca') or {}).get('terra_leva') or []); P = segredo('POCO'); q = r[0] if r else None
    if not T0: _nao('Ele não traz nada do poço.')
    p = estado.presente(E, pid, 'mostrar a coisa')
    if len(r) > 1 and not (r[1].isdigit() and int(r[1]) in T0): _nao(f"Qual delas? {' · '.join(f'{n}) {P[n - 1]['n']}' for n in T0)}.")
    if q not in E['gente'] or q == pid or _p(E, q)['estado'] != 'vivo' or _p(E, q)['lugar'] != p['lugar'] or estado.fora(E, q): _nao('Diga a quem, entre quem está aqui: `terras.py faz boca devolver PESSOA`, ou `vender PESSOA`.')
    n = int(r[1]) if len(r) > 1 else next((x for x in T0 if a == 'devolver' and _e_dono(E, P[x - 1], q)), T0[0]); X = P[n - 1]; sobra = [x for x in T0 if x != n] or None; larga = [['pessoa', pid, 'marca.terra_leva', 'poe', sobra]]
    if a == 'vender':
        v = min(X['vale'], _p(E, q).get('moedas') or 0)
        if _p(E, q).get('papel') not in ('mercador', 'escriba', 'nobre', 'senhor'): _nao(f'{_nm(E, q)} não compra uma coisa dessas (o mercador, o escriba e o senhor compram).')
        if v < 1: _nao(f'{_nm(E, q)} não tem prata para isso.')
        _ap(E, 'venda', larga + [['pessoa', q, 'moedas', 'soma', -v], ['pessoa', pid, 'moedas', 'soma', v]], f"{p['nome']} vende {X['n']} a {_nm(E, q)}", p['lugar'], [pid, q]); return [f"{_nm(E, q)} vira {X['n']} na mão, paga {v} de prata, e guarda depressa. O que aquilo tinha a dizer foi junto."]
    if not _e_dono(E, X, q): return [f"{_nm(E, q)} vira {X['n']} na mão, e devolve: não é seu, nem sabe de quem. {_cap(_dica(E, X))}."]
    _ap(E, 'fala', larga + gente.lembra(E, q, pid, f"trouxe-lhe {X['n']}, que ninguém esperava ver outra vez", 5), f"{p['nome']} devolve {X['n']} a {_nm(E, q)}", p['lugar'], [pid, q]); L = [f"{_nm(E, q)} segura {X['n']} com as duas mãos. {X['diz']}"]
    k = next((x[2] for x in _perto_de(E, p['lugar'])), None); f = [x for x in TT.PISTAS if x not in (lugar(E, k).get('pistas') or [])] if k else []
    return L + (_pista(E, pid, k, f[0], f'Depois, já à porta, {_nm(E, q)} diz outra coisa: "{_cap(T_[k]["sinais"][min(TT.PISTAS.index(f[0]), len(T_[k]["sinais"]) - 1)])}. Para os lados {__import__("estado").de_nome(E["lugares"][_hosp(E, k)]["nome"]) if _hosp(E, k) in E["lugares"] else "de lá"}."', p['lugar']) if f else acha(E, pid, k) if k else [])
def _sem_nome(E, pid, L):
    """subiu sozinho, e o nome ficou lá: por uns dias a Mana e as passivas dormem; e alguém que o ama esquece-o. Volta com o prazo, ou quando alguém que o quer lhe diz o nome"""
    d = _dia(E) + TT.BOCA[3]['perde']; L.append(f'O nome fica no poço até o Dia {d}: a Mana e as passivas dormem. `terras.py faz boca buscar PESSOA`, com alguém que o queira bem: quem lhe diz o nome acaba com isso.')
    return [['pessoa', pid, 'marca.terra_fica', 'poe', {**((_p(E, pid).get('marca') or {}).get('terra_fica') or {}), 'nome': d}]] + _esquece(E, pid, L)
@_faz('boca', 'buscar')
def _diz_o_nome(E, pid, t, a, r, op):
    """no poço, quem está em cima desce por ele; fora dali, quem o quer bem diz-lhe o nome que o poço guardou"""
    import estado, gente, ato
    if t and t['k'] == 'boca' and not r:
        if pid not in t['fora']: _nao('Não há ninguém lá embaixo.')
        L = _bloco_la(E, pid, 1, f'descem por {_nm(E, pid)}')
        if not _vivo_la(E, pid): return L
        C = _cena(E, pid, _t(E, pid)); passo(C, 'buscar'); return L + _grava(E, pid, C, 'dizem-lhe o nome')
    if t and t['k'] == 'boca' and pid in t['fora']:          # com gente na corda, é essa pessoa quem desce: o nome dela também serve
        q = _na_corda(_cena(E, pid, t)); n = _raso(q['nome']) if q else ''
        if q and _raso(r[0]) not in (_raso(q['id']), n, n.split(' ', 1)[0]): _nao(f"Quem segura a corda é {q['nome']}, e é quem desce por ele: `terras.py faz boca buscar`, sem nome.")
        return _diz_o_nome(E, pid, t, a, [], op)
    if not perdeu(E, pid, 'nome'): _nao('O nome dele está com ele.')
    if not r: _nao('Diga quem lhe diz o nome: `terras.py faz boca buscar PESSOA`')
    if t or estado.descida(E, pid): _nao('Aqui não há sossego para isso: saia primeiro.')
    q = r[0]; N = TT.BOCA[3]['laco']; junto = _companhia(E, pid)
    if q not in E['gente'] or q == pid or _p(E, q)['estado'] != 'vivo' or q not in junto and (estado.fora(E, pid) or _p(E, q)['lugar'] != _p(E, pid)['lugar'] or estado.fora(E, q)): _nao('Diga quem, entre quem está com ele: `terras.py faz boca buscar PESSOA`')
    if gente.afeto(E, q, pid)[0] < N: _nao(f'{_nm(E, q)} sabe como o chamam, e não é a mesma coisa: pede quem o queira bem (afeto {N} ou mais).')
    f = {x: d for x, d in _p(E, pid)['marca']['terra_fica'].items() if x != 'nome'}
    _passa(E, pid, 1, f'{_nm(E, q)} diz-lhe o nome')
    if _p(E, pid)['estado'] != 'vivo': return []
    _ap(E, _tipo(E, pid), [['pessoa', pid, 'marca.terra_fica', 'poe', f or None]], f'{_nm(E, q)} diz a {_nm(E, pid)} o nome dele', None, [pid, q]); return [f'{_nm(E, q)} diz-lhe o nome, devagar, até ele responder. A Mana e as passivas acordam.']
def _esquece(E, pid, L):
    """alguém que o ama deixa de saber quem ele é: o laço volta a zero, e recomeça"""
    import gente
    A = sorted((-gente.afeto(E, k, pid)[0], k) for k, p in E['gente'].items() if p['estado'] == 'vivo' and k != pid and gente.afeto(E, k, pid)[0] > 0)
    if not A: L.append('Não havia ninguém para esquecer.'); return []
    k = A[0][1]; L.append('Em algum lugar, alguém para no meio de uma frase, e não sabe mais de quem falava.'); return [['pessoa', k, 'afeto.' + pid, 'poe', dict(_p(E, k)['afeto'][pid], a=0, r=0)]]


# ---------- 18. Casal ----------
def _rastro(E, n, reg):
    """o rastro que ele deixou: três, e em vinte dias alguém vem cobrar o dízimo de todos os anos"""
    reg['rastros'] = reg.get('rastros', 0) + n
    if reg['rastros'] >= TT.CASAL['rastros'] and not reg.get('coroa'): reg['coroa'] = _dia(E) + TT.CASAL['dias']
    return _reg_ef(E, 'casal', reg)
def rastro_ef(E, n=1): r = lugar(E, 'casal'); return _rastro(E, n, dict(r)) if vale(E) and r.get('aberto') and not r.get('fim') else []
@_faz('casal', 'calar')
def _cala(E, pid, t, a, r, op):
    J = lugar(E, 'casal').get('jurou') or []; G_ = _companhia(E, pid)
    if all(q in J for q in G_): _nao('Já o prometeram, todos eles.')
    _ap(E, 'cacar', _reg_ef(E, 'casal', jurou=sorted(set(J + G_))), 'promete calar o Casal', t['lid'], [pid]); return ['Dizem que não viram nada. A velha põe mais um prato, e não pergunta o nome de ninguém.', 'Quem prometeu não conta. Quem vier sem prometer pode contar, e quem contar depois de prometer perde os que prometeram com ele.']
def _alguem_conta(E, pid, C, L):
    """na saída: quem foi e não prometeu calar pode contar numa taverna (mais um rastro). O que faria o terceiro só vem com o aviso já dado"""
    r = lugar(E, 'casal'); J = r.get('jurou') or []; Q = [q for q in _companhia(E, pid) if q != pid and q not in J]
    if not Q or not C.t.get('blocos') or r.get('fim') or r.get('coroa') or r.get('rastros', 0) + 1 >= TT.CASAL['rastros'] and not C.lei() or not C.um(TT.CASAL['conta'], 'conta'): return []
    L.append(f"{_nm(E, C.dado._r('quem conta').choice(Q))} não prometeu nada a ninguém, e na primeira taverna conta o que comeu lá: mais um rastro."); return _rastro(E, 1, dict(r))
@_faz('casal', 'contar')
def _conta_casal(E, pid, t, a, r, op):
    import estado, gente
    x = lugar(E, 'casal'); p = _p(E, pid); J = x.get('jurou') or []; Q = [q for q in J if q != pid and (E['gente'].get(q) or {}).get('estado') == 'vivo'] if pid in J else []
    if x.get('coroa') or x.get('fim'): _nao('A coroa já sabe.')
    R = _mod('reinos')
    if estado.fora(E, pid) or E['lugares'][p['lugar']].get('tipo') not in ('capital', 'cidade') or R and R.reino_de(E, p['lugar']) != R.HOJE: _nao('Conta-se a quem cobra: numa cidade de Belogar, ou na capital.')
    _ap(E, 'servico', _reg_ef(E, 'casal', coroa=_dia(E) + TT.CASAL['dias'], contou=pid) + [['pessoa', pid, 'marca.favor_coroa', 'poe', _dia(E)]] + [y for q in Q for y in gente.lembra(E, q, pid, 'prometeu comigo calar o Casal, e contou', TT.CASAL['jura'])], f"{p['nome']} conta à coroa onde fica o Casal", p['lugar'], [pid])
    return ['O escrivão molha a pena duas vezes. "A coroa não esquece quem a ajuda." Em vinte dias sobem. Eles vão saber quem foi.', 'A coroa deve-lhe um favor, uma vez: `terras.py faz casal cobrar pena` (uma pena de Belogar que ela esquece) ou `cobrar paga` (em prata).'] + ([f"{_e(_nm(E, q) for q in Q)} {'prometeu' if len(Q) == 1 else 'prometeram'} calar com ele, e já {'sabe' if len(Q) == 1 else 'sabem'} que ele contou."] if Q else [])
@_faz('casal', 'cobrar')
def _cobra_coroa(E, pid, t, a, r, op):
    """o favor da coroa de Belogar, uma vez só: uma pena que ela esquece (a área dos reinos diz qual), ou prata do cofre da cidade"""
    import estado
    p = estado.presente(E, pid, 'cobrar o favor'); q = (r or [''])[0]; l = p['lugar']; R = _mod('reinos'); ef = []
    if not (p.get('marca') or {}).get('favor_coroa'): _nao('A coroa não lhe deve nada.')
    if E['lugares'][l].get('tipo') not in ('capital', 'cidade') or R and R.reino_de(E, l) != R.HOJE: _nao('Cobra-se onde a coroa tem escrivão: numa cidade de Belogar, ou na capital.')
    if q not in ('pena', 'paga'): _nao('Cobra-se de um jeito: `pena` (uma pena de Belogar esquecida) ou `paga` (em prata).')
    if q == 'pena':
        V = R.parte('vida') if R else None; ef = V.perdoa(E, pid, R.HOJE) if V and hasattr(V, 'perdoa') else []
        if not ef: _nao('Não há pena nenhuma dele em Belogar para esquecer: o favor fica guardado.')
        L = ['O escrivão procura o nome dele no livro das penas, molha a pena, e risca' + (' metade da linha: a pena desce um grau.' if (((p.get('marca') or {}).get('procurado') or {}).get(R.HOJE) or {}).get('g', 0) > 1 else '.') + ' "A coroa não esquece. Às vezes, desaprende."']
    else:
        n = min(TT.CASAL['paga'], (E['lugares'][l].get('estoque') or {}).get('prata', 0))
        if n < 1: _nao('O cofre daqui está vazio: o favor fica guardado.')
        ef = [['estoque', l, 'prata', 'soma', -n], ['pessoa', pid, 'moedas', 'soma', n]]; L = [f'Contam-lhe {n} de prata numa mesa de canto, sem recibo.']
    _ap(E, 'servico', ef + [['pessoa', pid, 'marca.favor_coroa', 'poe', None]], f"{p['nome']} cobra o favor da coroa: {q}", l, [pid]); return L + ['Está pago. A coroa não deve mais nada a ele.']
@_faz('casal', 'esconder')
def _esconde(E, pid, t, a, r, op): return _larga_la(E, pid, t, r, 'casal', 'escondido', 'Diga quem fica no Casal, dos que vieram.', '{q} fica. Ali ninguém o acha, nem com feitiço; se o acharem, acham os trinta. `terras.py faz casal buscar {k}`.') + _pisa(E, pid)
def _pisa(E, pid):
    """um bloco no Casal: o rastro que se deixa"""
    L = _bloco_la(E, pid, 1, 'um bloco no Casal')
    if not _vivo_la(E, pid): return L
    C = _cena(E, pid, _t(E, pid)); passo(C); return L + _grava(E, pid, C, 'um bloco no Casal')
@_faz('casal', 'trocar')
def _troca(E, pid, t, a, r, op):
    import mercado, estado
    b = (r or [''])[0].replace('remedio', 'remédio')
    if len(r) != 2 or b not in ('comida', 'pano', 'remédio') or not r[1].isdigit() or int(r[1]) < 1: _nao('`terras.py faz casal trocar comida|pano|remédio N`.')
    n = int(r[1]); v = next(x for x in E['lugares'][t['lid']]['vizinhos'] if (E['lugares'].get(x) or {}).get('pop')); x = lugar(E, 'casal'); est = str((_dia(E) - 1) // 91); foi = (x.get('troca') or {}).get(est, 0); teto = TT.CASAL['gente'] // TT.CASAL['decimo']; p = _p(E, pid)
    if foi + n > teto: _nao(f'Têm para eles, e um pouco: ainda saem {teto - foi} até a estação virar.')
    pr = max(1, math.ceil(mercado.preco(E, v, b) * n * TT.CASAL['parte']))
    if p['moedas'] < pr: _nao(f'Pedem {pr} de prata, e ele tem {p["moedas"]}.')
    if E['lugares'][v]['estoque'].get(b, 0) < n: _nao('Este mês não têm.')
    _ap(E, 'compra', [['pessoa', pid, 'moedas', 'soma', -pr], ['estoque', v, 'prata', 'soma', pr], ['estoque', v, b, 'soma', -n], ['pessoa', pid, 'carga.' + b, 'soma', n]] + _reg_ef(E, 'casal', troca={est: foi + n}), f"{p['nome']} troca no Casal: {n} de {b}", t['lid'], [pid]); return _pisa(E, pid) + [f'{n} de {estado.nome_bem(b)}, por {pr} de prata. Ali ninguém soube da alta.']


# ---------- quem ficou para trás ----------
def buscar(E, pid, k, q):
    """tira do lugar quem lá ficou: é preciso estar lá (de volta, ou ainda)"""
    import estado
    v = ficou(E)[q]; t = _viva(E, pid)
    if v['k'] != k or not t or t['k'] != k: _nao(f"{_nm(E, q)} ficou {T_[v['k']]['em']}: é preciso ir até lá. " + _como_ir(E, v['k']))
    if v['como'] == 'refem': _nao(f'{_nm(E, q)} tem raiz no pulso: `terras.py faz mata deixar PEÇA|BEM` paga por essa vida.')
    L = _bloco_la(E, pid, 1, f'busca {_nm(E, q)}')
    if q not in ficou(E) or not _vivo_la(E, pid): return '\n'.join(L + ['Chegou tarde.'])
    lento = [['pessoa', q, 'marca.cena', 'poe', estado.agora(E) - max(0, _dia(E) - v['desde']) * 6 // devagar(E, q)]] if devagar(E, q) > 1 else []      # dormiu e sarou só o que o tempo de lá deixou
    _ap(E, _tipo(E, pid), _solta_ef(E, q) + lento + _entra(E, pid, q), f'{_nm(E, pid)} busca {_nm(E, q)}', t['lid'], [pid, q]); return '\n'.join(L + [f'{_nm(E, q)} vem com eles.'])


def olha(E, pid, pos, op):
    """`olha K`: na boca do lugar, 1 bloco e um teste: a página sobe a `regra` sem correr risco. De longe, mostra a página"""
    import teste
    if op or len(pos) > 1: _nao('`terras.py olha LUGAR`.')
    k = achado(E, pid, pos[0] if pos else None) or next((x for x in conhece(E, pid) if pos and pos[0] == x), None)
    if not k:
        c = (getattr(parte('passado'), 'COMANDOS', None) or {}).get('olha')
        if c: return c[0](E, pid, pos, op)
        _nao(f'"{pos[0] if pos else ""}"? Ele não conhece nenhum lugar com esse nome.')
    t = _viva(E, pid); g = grau(E, pid, k); x = lugar(E, k)
    if not t or t['k'] != k or t.get('blocos') or k in ('mar', 'encruzilhada'): return pagina(E, pid, k)
    if g in ('regra', 'senhor') and not (k == 'mata' and not x.get('forno') or k == 'lenta' and not x.get('fundo')): return pagina(E, pid, k)
    p = _p(E, pid); a, mao = _olha_conta(E, pid); L = []; _passa(E, pid, 1, f"{p['nome']} fica na boca, olhando")
    if not _vivo_la(E, pid): return '\n'.join(L)
    r = teste.rola(E, f"entender {T_[k]['nome']}", a, TT.OLHA, mais=mao, quem=pid); L.append(teste.diz(E, r))
    if not r['passou']: return '\n'.join(L + ['Vê o que já via. Outro bloco pode mostrar mais.'])
    ef = pagina_ef(E, pid, k, 'regra')
    if k == 'mata' and g in ('regra', 'senhor'): ef += _reg_ef(E, k, forno='quente'); L.append('Debaixo de uma raiz grossa o chão está quente, e há tijolo: um forno, coberto há muito, e ainda aceso. `terras.py faz mata apagar`: 3 blocos de água e terra.')
    if k == 'lenta' and g in ('regra', 'senhor'): ef += _reg_ef(E, k, fundo='gente'); L.append('No fundo, onde só se passa deitado, há uma bota. Dentro da bota há um pé, e o pé está quente. `terras.py faz lenta fundo`: lá dentro, cada bloco vale dois meses cá fora.')
    _ap(E, _tipo(E, pid), ef, f"{p['nome']} entende {T_[k]['nome']}", t['lid'] if t['lid'] in E['lugares'] else None, [pid]); return '\n'.join(L + [pagina(E, pid, k)])


def pagina(E, pid, k):
    """a página do lugar, no grau que ele tem: o que falta é ?"""
    import estado
    g = grau(E, pid, k); R = T_[k]; r = lugar(E, k); onde = r.get('lid'); L = [_cap(R['nome']) + (f' ({estado.em(E, onde)})' if r.get('aberto') and onde in E['lugares'] and E['lugares'][onde]['nome'] != R['nome'] else '') + f": {g or '?'}"]
    if (x := fim_diz(E, k)): return '\n'.join(L + ['  ' + x] + (['  Ficaram lá: ' + ', '.join(f'{n} (Dia {d})' for n, d in r['mortos'][-3:]) + '.'] if r.get('mortos') else []))
    if g in ('', 'boato'): return '\n'.join(L + [f"  Dizem: {R['sinais'][0]}.", '  Mede: ? · Cobra: ? · Preparo: ?'])
    L.append(f'  {_cap(TT.MEDE[k])}. Cobra sempre: {TT.CUSTA[k]}.')
    if g == 'visto': return '\n'.join(L + ['  Preparo: ? · O aviso: ?' + (f' (`terras.py olha {k}`, na boca)' if k not in ('mar', 'encruzilhada') else '')])
    L += [f"  Preparo: {' · '.join(f'{x}) {y}' + (f' ({_custo(k, i)})' if _custo(k, i) else '') for i, (x, y) in enumerate(zip('abc', R['prep']))) or 'nenhum'}.", f"  {_cap(TT.RESPOSTA[k])}. O aviso: {R['aviso']}."]
    if R['resp']: L.append(f"  Ajuda: ferramenta de {' ou '.join(R['resp'])}" + (f' · roupa contra {TT.VESTE[k]}.' if k in TT.VESTE else '.'))
    if k not in ('mar', 'encruzilhada'): L.append('  Senhor do lugar.' if g == 'senhor' else f"  Idas inteiras, sem golpe: {(r.get('idas') or {}).get(pid, 0)} de {TT.SENHOR}.")
    if r.get('mortos'): L.append('  Ficaram lá: ' + ', '.join(f'{n} (Dia {d})' for n, d in r['mortos'][-3:]) + '.')
    return '\n'.join(L)


def _quadro(t):
    k = t['k']; x = 'o aviso já foi dado: sair não custa nada, ficar custa' if t.get('aviso') else 'o lugar já deu sinal' if t.get('conta', 0) >= 1 or t.get('s1') else 'nada fora do lugar'
    if k == 'vela' and 'ar' in t: x = ('a vela arde direita' if t['ar'] > TT.VELA['baixa'] else 'a vela arde baixa e azul' if t['ar'] > TT.VELA['apaga'] else 'falta ar') + ('; ' + x if t.get('aviso') else '')
    return x + (f"; presos lá dentro: {len(t['fora'])}" if t.get('fora') else '')
def ver(E, pid, pos=(), op=None):
    """o que ele conhece dos lugares, e onde está agora"""
    t = _t(E, pid); K = conhece(E, pid); L = [f"AGORA, {T_[t['k']]['em']}: {_quadro(t)}."] if t else []; x = oc(E, 'recado')
    if t and t.get('golpes') and t['k'] in MATA_O_SEGUNDO and (y := _por_um_fio(_cena(E, pid, t))): L.append(y)
    if x: L += x[1].splitlines()
    L += [pagina(E, pid, k) for k in K] + [f"{_nm(E, q)} ficou {T_[v['k']]['em']}" + (f", até o Dia {v['ate']}." if v['ate'] < 9000 else '.') for q, v in sorted(ficou(E).items())]
    L += [f"Traz do poço, e não pesa: {n}) {X['n']}. {_cap(_dica(E, X))}. (`terras.py faz boca devolver PESSOA {n}` · `vender PESSOA {n}`)" for n in (_p(E, pid).get('marca') or {}).get('terra_leva') or [] for X in [segredo('POCO')[n - 1]]]
    if (_p(E, pid).get('marca') or {}).get('favor_coroa'): L.append('A coroa deve-lhe um favor, uma vez: `terras.py faz casal cobrar pena|paga`, numa cidade.')
    L += [f"O poço ainda guarda {dict(voz='a voz', letra='a cor e a letra', calor='o calor', nome='o nome')[x]} dele, até o Dia {d}." for x, d in ((_p(E, pid).get('marca') or {}).get('terra_fica') or {}).items() if d >= _dia(E)]
    return '\n'.join(L + ([] if K else ['Ele ainda não conhece nenhum lugar com regra.']) + ['Há mais lugares assim: ?'])


# ==================== O MAR ABERTO (seção 4) ====================
@G.em('mar.bloco')
def _mar(E, pid, destino, i, n, puxa, diz):
    """(reinos_leis.navega) um bloco de mar passou, e faltam: talvez alguma coisa pare o barco. Devolve o texto que o segura, ou None"""
    import estado, ceu
    if not vale(E) or pid != eu(E) or _viva(E, pid): return None
    v = (_p(E, pid).get('marca') or {}).get('mar_n') or [0, 0]; a = estado.agora(E) - i; v = v if v[0] == a or i > 1 and abs(v[0] - a) <= 24 else [a, 0]; s = estado.sorte(E, f'terras|mar|{pid}')
    if v[1] >= (1 if n <= TT.MAR_CURTA else 2) or s.random() >= (TT.MAR_VENTO if ceu.nome(E, _p(E, pid)['lugar']) == 'vento' else TT.MAR_CHANCE): return None
    r = lugar(E, 'mar'); foi = r.get('foi') or []; k = s.choice([k for k in TT.MAR if k not in foi[-3:]] or list(TT.MAR)); x = TT.MAR[k]
    t = dict(k='mar', lid=destino, com=[], conta=0, blocos=0, fora={}, que=k, i=i, n=n, puxa=bool(puxa), diz=diz); _ap(E, 'viagem', [['pessoa', pid, 'marca.terra', 'poe', t], ['pessoa', pid, 'marca.mar_n', 'poe', [v[0], v[1] + 1]]] + _reg_ef(E, 'mar', foi=(foi + [k])[-6:], aberto=r.get('aberto') or _dia(E)) + pagina_ef(E, pid, 'mar', 'visto'), f'no mar: {x[0]}', None, [pid])
    return '\n'.join([f'No mar, {_bl(i)} de {n}. {_cap(x[0])}.'] + [f'  {l}) {a}: {b}' + _mar_pct(E, pid, k, l) for l, (a, b) in x[1].items()] + ['`terras.py responde ' + '|'.join(x[1]) + '`'])
def _mar_pct(E, pid, q, l):
    c = {('vaga_mae', 'b'): ('Força', TT.MAR_CONTA['vaga'], 0), ('baixio', 'b'): ('Percepção', TT.MAR_CONTA['piloto'], MAR_PILOTO)}.get((q, l)); return f' (chance: {_pct(E, pid, *c)}%)' if c else ''
MAR_PILOTO = 4      # o que o piloto soma à vista dele
MEU = [0]
@G.em('ato.tranca', ordem=40)
def _no_barco(E):
    if not vale(E) or MEU[0]: return None
    k = eu(E); t = _t(E, k) if k else None
    if t and t['k'] == 'mar': return f"O barco espera a resposta dele: {TT.MAR[t['que']][0]}. `terras.py responde {'|'.join(TT.MAR[t['que']][1])}`"
    if t and t['k'] == 'fundo' and _em_curso(E, k, t): return 'O barco está no mar, por cima do sino: `terras.py faz fundo descer | puxar | buscar`; `terras.py faz fundo subir` volta ao porto (1 bloco), e só de lá se vai a outro lado'
    v = ficou(E).get(k) if k else None
    return 'Ele tem raiz no pulso, e não sai dali: `terras.py faz mata deixar PEÇA|BEM`, ou `terras.py faz mata dormir`.' if v and v['k'] == 'mata' else None


def _alivia(E, pid, f, ordem):
    """efeitos: tira f unidades da carga, na ordem dada"""
    c = {b: n for b, n in (_p(E, pid).get('carga') or {}).items() if n}; ef = []
    for b in sorted(c, key=ordem(c)):
        k = min(f, c[b]); f -= k
        if k: ef.append(['pessoa', pid, 'carga.' + b, 'soma', -k])
    return ef
def responde_mar(E, pid, l):
    import estado, teste, ato, reinos_leis
    t = _t(E, pid); q = t['que']; O = TT.MAR[q][1]; N = TT.MAR_CONTA; p = _p(E, pid); L = []; ef = []; s = estado.sorte(E, f'terras|mar|{q}|{pid}')
    if l not in O: _nao(f"As respostas são {', '.join(O)}.")
    carga = {b: n for b, n in (p.get('carga') or {}).items() if n}; peso = sum(carga.values()); mais = 0; pv = lambda f: [['pessoa', pid, 'pv', 'soma', -x]] if (x := min(_p(E, pid)['pv'] - 1, round(estado.pv_max(p) * f))) > 0 else []; pesado = lambda c: lambda b: (b.startswith('comida'), -c[b], b)
    if q == 'calmaria':
        n = s.randint(*N['calmaria'])
        if l == 'b': ato.passa(E, pid, 1, 'viagem', texto='rema', para=False); ef.append(['pessoa', pid, 'cansaco', 'soma', N['rema']]); L.append('Rema até as mãos abrirem, e o vento aparece como quem chega atrasado.')
        else:
            ato.passa(E, pid, n, 'viagem', texto='o barco parado', para=False); L.append(f'{_bl(n)} sem uma onda.'); tem = min((_p(E, pid).get('carga') or {}).get('comida', 0), math.ceil(n / 6))
            if l == 'c': ef += _reg_ef(E, 'mar', deve=(lugar(E, 'mar').get('deve') or 0) + 1); L.append('O barril estava contado. Ninguém diz nada até o porto; depois, dizem.')
            elif tem: ef.append(['pessoa', pid, 'carga.comida', 'soma', -tem]); L.append('Beberam o que ele levou.')
            else: ef.append(['pessoa', pid, 'cansaco', 'soma', 2]); L.append('Sem água sua, a boca racha. Aguenta.')
    elif q == 'vaga_mae':
        if l == 'a': ef += _alivia(E, pid, math.ceil(peso / 2), pesado); L.append('Metade vai pela borda, e o casco sobe como rolha.' if peso else 'Não há o que lançar: o barco sobe leve, e desce inteiro.')
        else:
            r = teste.rola(E, 'segurar o barco', 'Força', N['vaga'], quem=pid); L.append(teste.diz(E, r))
            if r['passou']: L.append('Passa por baixo. Ninguém respira até ela ir embora.')
            else: ef += pv(N['vaga_pv']) + _alivia(E, pid, peso, pesado); L.append('O mar passa por cima. O que não estava atado foi-se.')
    elif q == 'sem_gente':
        if l == 'a': mais = N['reboca']; t = dict(t, paga=min(N['reboque'], (E['lugares'].get(t['lid']) or {}).get('estoque', {}).get('prata', 0))); L.append('Passam o cabo. Dois blocos a mais, com aquela mesa posta atrás deles.')
        elif l == 'c': L.append('Ninguém fala disso no porto. Um tripulante benze-se.')
        elif s.random() < 1 / N['peste']: ef += [['pessoa', pid, 'cansaco', 'soma', 3]] + pv(.15); L.append('Volta com sede. De noite, treme. Passa antes do porto, e deixa-o fraco.')
        elif perdeu(E, pid, 'letra'): L.append('Há seis pratos, e um papel dobrado debaixo do sétimo. Ele abre o papel, e é traço. Fica lá.')
        else: L.append('Há seis pratos, e uma carta dobrada debaixo do sétimo. Pede a um porto que os deixe encostar. Traz um nome de barco que nenhum rol tem.' if not lugar(E, 'mar').get('carta') else 'Pratos, e nada escrito.'); ef += _reg_ef(E, 'mar', carta=_dia(E))
    elif q == 'baixio':
        if l == 'a': mais = N['baixio']; L.append('Dão a volta larga.')
        else:
            r = teste.rola(E, 'confiar na vista do piloto', 'Percepção', N['piloto'], quem=pid, mais=MAR_PILOTO); L.append(teste.diz(E, r))
            if r['passou']: L.append('Passa com a areia a um palmo.')
            else: mais = 1; ef += pv(N['casco_pv']) + _alivia(E, pid, math.ceil(peso / 2), pesado); L.append('O casco abre num sopro. Tapam com o que há, e metade da carga fica na areia.')
    elif q == 'homem_na_agua':
        if l == 'a': mais = N['homem']; L += _salvo(E, pid, t)
        else: ef += _reg_ef(E, 'mar', calou=(lugar(E, 'mar').get('calou') or 0) + 1); L.append('A mão fica para trás. O piloto olha para a frente com muita atenção.')
    else:
        proib = [b for b in carga if b.partition(':')[0] in ('sal', 'lírio-cego', 'azougue-velho', 'bronze-da-maré', 'chumbo-mudo')]; fora = [['pessoa', pid, 'carga.' + b, 'soma', -carga[b]] for b in proib]
        if l == 'a': ef += fora; L.append('Olham tudo, e escrevem o nome dele.' + (' O que não podia passar fica com eles.' if proib else ''))
        elif l == 'b': ef += _alivia(E, pid, math.ceil(peso / N['decimo']), lambda c: lambda b: (-c[b], b)); L.append('Um décimo, sem abrir. Tocam no gorro.')
        else: ef += fora; L.append('Vai pela borda antes que a lanterna deles chegue.' if proib else 'Não havia nada a esconder, e agora eles pensam que havia.')
    _ap(E, 'viagem', ef + [['pessoa', pid, 'marca.terra', 'poe', None]], f'no mar: {O[l][0]}', None, [pid])
    if mais and _p(E, pid)['estado'] == 'vivo': ato.passa(E, pid, mais, 'viagem', texto='o mar, mais comprido', para=False)
    if _p(E, pid)['estado'] != 'vivo': return '\n'.join(L + [f"{p['nome']} não chegou."])
    if t.get('paga'): _ap(E, 'servico', [['estoque', t['lid'], 'prata', 'soma', -t['paga']], ['pessoa', pid, 'moedas', 'soma', t['paga']]], 'a Mesa paga o reboque', t['lid'], [pid]); L.append(f"A Mesa paga {t['paga']} de prata pelo casco, e não pergunta onde foi.")
    return '\n'.join(L + [reinos_leis.navega(E, pid, t['lid'], t['i'], t['n'], t.get('puxa'), t['diz'])])
@G.em('viagem.chega', ordem=61)
def _cais_cobra(E, pid):
    """o que ficou por pagar no mar, cobrado uma vez, no primeiro cais: o barril que ele bebeu fora da conta, e a mão que ele viu e não disse"""
    import gente, noticias, estado
    r = lugar(E, 'mar') if vale(E) and pid == eu(E) else {}; n = r.get('deve') or 0; c = r.get('calou') or 0; l = _p(E, pid)['lugar']
    if not n and not c or not _pop(E, l): return []
    Q = [k for k, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == l and k != pid and not estado.fora(E, k)]; s = estado.sorte(E, f'terras|cais|{pid}'); L = []; ef = _reg_ef(E, 'mar', deve=None, calou=None)
    if n:
        v = min(TT.MAR_CONTA['barril'] * n, _p(E, pid)['moedas']); k = next((q for q in Q if _e_gente(_p(E, q), 'barqueiro') or _p(E, q).get('papel') in ('mercador', 'taverneiro')), Q[0] if Q else None)
        ef += [['pessoa', pid, 'moedas', 'soma', -v], ['estoque', l, 'prata', 'soma', v]] if v else []; L.append(f"No cais contam os barris em voz alta. {f'Paga {v} de prata' if v else 'Não tem com que pagar'}" + (', e falta: ficam a olhar para ele.' if v < TT.MAR_CONTA['barril'] * n else ' pelo que bebeu.'))
        if v < TT.MAR_CONTA['barril'] * n and k: ef += gente.lembra(E, k, pid, 'bebeu o barril dos outros no mar, e não pagou', -2)
    if c and Q:
        k = s.choice(Q); ef += gente.lembra(E, k, pid, 'viu uma mão na água, e mandou seguir', -4) + noticias.nova(E, l, f'um barco passou por um homem na água e não parou, e {_nm(E, pid)} vinha nele', 2, ('morte', 'mar'), quem=pid, ja=ef); L.append(f'{_nm(E, k)} pergunta a cada um que desce se viram alguém na água: esperava um irmão. O piloto olha para ele antes de responder, e basta.')
    _ap(E, 'viagem', ef, 'o que o mar deixou por pagar', l, [pid]); return L


def _salvo(E, pid, t):
    """o salvo tem nome, dono e motivo: alguém do porto aonde vão, que ninguém esperava mais"""
    import estado, gente
    Q = sorted(k for k, p in E['gente'].items() if p['estado'] == 'vivo' and p['lugar'] == t['lid'] and not p.get('jogador') and not estado.fora(E, k))
    if not Q: return ['Puxam-no para dentro. Não diz de onde é, e no porto some entre as pernas dos outros.']
    s = estado.sorte(E, f'terras|salvo|{pid}'); k = s.choice(Q); m = s.choice(['Caiu, diz. Ninguém cai de costas', 'Devia prata a quem ia no mesmo barco', 'Saltou, e arrependeu-se a meio']); _ap(E, 'viagem', gente.lembra(E, k, pid, 'tirou-o do mar', 5), f'tira {_nm(E, k)} do mar', None, [pid, k]); return [f"É {_nm(E, k)}, {estado.de(E, t['lid'])}. {m}. O vento se perdeu, e quem vinha atrás ganhou um bloco."]


# ==================== COMO SE DESCOBRE (seção 11) E COMO NASCE ====================
def _gente(E, pid, nome, papel, idade, nivel, povo, l, sobre, casa=None, preso=None):
    """alguém que só agora entra na história: por `gera`, com o que tem no corpo, e sem prata"""
    import gera, nomes, estado
    if pid in E['gente']: return pid
    g = object.__new__(gera.Gerador); g.E = E; g.r = estado.sorte_fixa(E, f'terras|gente|{pid}'); g.s = E['relogio']['semente']; g.L = []; g.N = nomes.Nomes(g.r, usados=[p['nome'] for p in E['gente'].values()])
    reg, pecas = g._registro(pid, nome, papel, l, povo, nivel=nivel, idade=idade, extra=dict(sobre=sobre, marca=dict(some=dict(onde=l, terra=preso)) if preso else {})); reg['moedas'] = 0
    if casa: reg['casa'] = casa
    _ap(E, 'gera', [['pessoa', 'nasce', pid, reg]], f'(segredo do Mestre) {nome} entra na história', l); _ap(E, 'gera', g._pecas(pid, nome, povo, pecas), f'(segredo do Mestre) o que {nome} traz', l); return pid


def _pop(E, l): return bool((E['lugares'].get(l) or {}).get('pop'))
def _povoados(E, l):
    """os povoados de onde se vai a este lugar: ele mesmo, os vizinhos dele, ou os da masmorra em que a sala fica"""
    x = E['lugares'].get(l) or {}
    if x.get('pop'): return [l]
    if x.get('tipo') == 'sala':
        V = (E['lugares'].get(x.get('masmorra') or l.rsplit('_', 1)[0]) or {}).get('vizinhos') or []; return list(dict.fromkeys(y for v in V for y in ([v] if _pop(E, v) else (E['lugares'].get(v) or {}).get('vizinhos') or []) if _pop(E, y)))      # a masmorra no meio de um ermo: os povoados daquele ermo
    return [v for v in x.get('vizinhos') or [] if _pop(E, v)]
def _vizinhos(E, k): return [v for v in (segredo('ONDE').get(k) or {}).get('vizinhos', []) if _pop(E, v)]
def _hosp(E, k):
    """o lugar onde a boca deste fica (o hospedeiro, ou o povoado de onde se sai), se já existe; senão None"""
    O = segredo('ONDE').get(k) or {}
    if O.get('host'): return O['host'] if O['host'] in E['lugares'] else None
    if O.get('rota') and O['rota'] != '*': return next((x for x in O['rota'].split('>') if _pop(E, x)), None)
    return next(iter(_vizinhos(E, k)), None)
def _pode_abrir(E, k):
    """o lugar já pode ser achado? (a ponte do reino dele passada, o hospedeiro no mapa, a época)"""
    r = lugar(E, k); D = (segredo('ONDE').get(k) or {}).get('depois'); R = _mod('reinos')
    if r.get('aberto') or r.get('fim') or k in ('mar', 'encruzilhada', 'cratera') or not _hosp(E, k) or D and (not R or R.ponte(D) not in E['lugares']): return False
    return not (k == 'colo' and _dia(E) < segredo('COLO_DE'))
def _saltos(E, a, k):
    """estradas de `a` até o povoado mais perto da boca de k (99: não se chega)"""
    import regiao
    C = [(v, regiao.caminho(E, a, v)) for v in _povoados(E, _hosp(E, k))]; return min([0 if v == a else len(c) for v, c in C if v == a or c] or [99])
def _perto_de(E, a): F = segredo('FILA'); return [x for x in sorted((_saltos(E, a, k), (F + [k]).index(k), k) for k in T_ if _pode_abrir(E, k)) if x[0] < 99]


def abre(E, k, quem=None, como='', perto=None):
    """a boca do lugar se acha: o ermo nasce no mapa (ou o recanto, no hospedeiro), com os veios, a gente e a regra dele. Eventos `gera`. Devolve a chave, ou None"""
    import gera, caca, estado
    if not vale(E) or lugar(E, k).get('aberto'): return None
    R = T_[k]; O = segredo('ONDE').get(k) or {}; V = {m: (x[0] if isinstance(x, (list, tuple)) else x) for m, x in _chama('veios', 'veios_de', {}, k).items()}; d = _dia(E); nota = f"(segredo do Mestre) {R['nome']} entra no mundo" + (f': {como}' if como else '')
    if k in ('mar', 'encruzilhada'): _ap(E, 'gera', _reg_ef(E, k, aberto=d), nota); return k
    if R['forma'] != 'ermo':
        l = _hosp(E, k)
        if not l: return None
        ef = [['lugar', x, 'recantos', 'poe', sorted(set(E['lugares'][x].get('recantos') or []) | {k})] for x in dict.fromkeys([l, O.get('outra')]) if x in E['lugares'] and k != 'fundo']
        if V: ef.append(['lugar', l, 'veios', 'poe', {**V, **(E['lugares'][l].get('veios') or {})}])
        _ap(E, 'gera', ef + _reg_ef(E, k, aberto=d, lid=l, quem=quem), nota, l)
    else:
        W = [perto] if perto else _vizinhos(E, k)
        if not W: return None
        v = W[0]; a = E['lugares'][v]; l = gera.slug(R['nome'].split(' ', 1)[-1], set(E['lugares'])); reg = dict(nome=R['nome'], em=R['em'], tipo='ermo', estoque={}, regra=dict(k=k)); C = segredo('CALDEIRAS')
        if O.get('mapa', k == 'cratera') and a.get('x') is not None: an = estado.sorte_fixa(E, f'terras|xy|{k}').random() * 6.283; reg.update(x=round(a['x'] + 1.1 * math.cos(an), 2), y=round(a['y'] + 1.1 * math.sin(an), 2))
        if V: reg['veios'] = V
        if k == 'caldeiras': reg.update(oficina=0, preparo=dict(fogo=C['fogo5'] if _despertar(E) >= C['fogo'] else TT.CALDEIRAS['fogo'], bigorna=TT.CALDEIRAS['bigorna']))
        _ap(E, 'gera', [['lugar', 'nasce', l, reg]] + _reg_ef(E, k, aberto=d, lid=l, quem=quem, **(dict(ate=d + TT.CRATERA['dias']) if k == 'cratera' else {})), nota, v)
        caca.povoa(E, l, R['habitat'], perigo=R['perigo'], vizinho=v, longe_=O.get('longe') or max(1, R['longe']), cheio=.6, como='(segredo do Mestre)')
        for w in W[1:]: _ap(E, 'gera', [['lugar', l, 'vizinhos', 'poe', (E['lugares'][l].get('vizinhos') or []) + [w]], ['lugar', w, 'vizinhos', 'poe', (E['lugares'][w].get('vizinhos') or []) + [l]]], '(segredo do Mestre) outra trilha', w)
    x = {'posto': segredo('CUSTODIO'), 'calada': segredo('CALADA')}.get(k)
    if x: _gente(E, x['pid'], x['nome'], x['papel'], x['idade'], x['nivel'], x['povo'], l, x['sobre'], preso=k)
    return k


def acha(E, pid, k=None):
    """abre a boca de `k` para esta pessoa (ou, sem `k`, a do lugar fechado mais perto): o bicho que leva a ele, o segredo que alguém lhe contou. Linhas; [] se não há nenhum. Não ocupa a vez da fila"""
    if not vale(E) or pid not in E['gente'] or k is not None and k not in T_: return []
    if k is None:
        k = next((x[2] for x in _perto_de(E, _p(E, pid)['lugar'])), None)
        if not k: return []
    novo = not lugar(E, k).get('aberto')
    if novo and (not (_pode_abrir(E, k) or k in ('mar', 'encruzilhada')) or not abre(E, k, pid)): return []
    ef = pagina_ef(E, pid, k, 'visto')
    if ef: _ap(E, 'investigar', ef, f"{_nm(E, pid)} acha {T_[k]['nome']}", lid(E, k), [pid])
    return [f"A boca de um lugar: {T_[k]['nome']}. {_cap(TT.MEDE[k])}. {_como_ir(E, k)}"] if ef or novo else []


def _anda(E): return oc(E, 'pista') or {}
def _falso(E, k):
    """a boca do povo erra o lugar uma vez em quatro (nunca o perigo): outro ermo, ou None"""
    import estado
    s = estado.sorte_fixa(E, f'terras|engana|{k}'); Q = sorted(x for x, l in E['lugares'].items() if l.get('tipo') == 'ermo' and l.get('perigo') and x != _hosp(E, k)); return s.choice(Q) if Q and s.random() < 1 / TT.ENGANA else None
def pista_ef(E, pid, k, tipo):
    """os efeitos de uma pista do lugar k chegar a esta pessoa: a segunda põe o boato no caderno; com a terceira, quem chama faz `acha` depois"""
    r = lugar(E, k); P = list(r.get('pistas') or [])
    if tipo in P or r.get('aberto') or tipo not in TT.PISTAS or not vale(E): return []
    P.append(tipo); return _reg_ef(E, k, pistas=P) + (pagina_ef(E, pid, k, 'boato') if len(P) == 2 else [])
def _pista(E, pid, k, tipo, texto, onde):
    ef = pista_ef(E, pid, k, tipo)
    if not ef: return []
    _ap(E, 'investigar', ef + [oc_ef('pista', {**{x: y for x, y in _anda(E).items() if x != 'espera'}, 'dia': _dia(E)})], texto, onde, [pid]); return [texto] + (acha(E, pid, k) if len(lugar(E, k)['pistas']) >= len(TT.PISTAS) else [])


def _pista_do_dia(E):
    """uma novidade por vez: escolhe o lugar mais perto, espera a vez na fila, e diz qual pista está à espera de ser encontrada"""
    import estado
    k0 = eu(E); d = _dia(E)
    if not k0 or d < TT.PISTA_DE: return
    a = dict(_anda(E)); k = a.get('k')
    if k and (lugar(E, k).get('fim') or lugar(E, k).get('aberto') and grau(E, k0, k) in ('regra', 'senhor') or d - a.get('de', d) >= TT.PISTA_LARGA): k = None; a.pop('espera', None)
    if k and a.get('espera'):
        if a['espera'] != 'chao' and d % 2 == 0 and not estado.fora(E, k0): _boca_do_povo(E, k0, k, a['espera'])
        return
    if d - a.get('dia', -99) < TT.PISTA_CADA or k and lugar(E, k).get('aberto'): return
    if not k:
        L = [x for x in _perto_de(E, _p(E, k0)['lugar']) if x[0] <= TT.PISTA_ESTRADAS]; L = [x for x in L if x[2] != a.get('k')] or L
        if not L: return
        k = L[0][2]; a = dict(k=k, de=d, dia=a.get('dia', -99))
    falta = [x for x in TT.PISTAS if x not in (lugar(E, k).get('pistas') or [])]
    if not falta: acha(E, k0, k); return
    if not vez(E): _ap(E, 'variedade', espera_ef(E), '(segredo do Mestre) espera a vez'); return
    _ap(E, 'variedade', [oc_ef('pista', dict(a, espera=falta[0]))] + vez_ef(E, k), '(segredo do Mestre) há um sinal à espera de quem passe')


def _recado(E, L): _ap(E, 'variedade', [oc_ef('recado', [_dia(E), '\n'.join(L)])], '(segredo do Mestre) um recado para ele')
def _boca_do_povo(E, pid, k, tipo):
    """a segunda (a boca de quem sabe, falando de outra coisa) e a terceira (a coisa, na mão de alguém): chegam onde ele estiver com gente"""
    import estado
    l = _p(E, pid)['lugar']; R = T_[k]; s = estado.sorte_fixa(E, f'terras|quem|{k}|{tipo}'); G_ = [q for q, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] == l and q != pid and not estado.fora(E, q)]
    Q = [q for q in G_ if any(all(_e_gente(_p(E, q), w) for w in x.split()) for x in R['sabe'])] or [q for q in G_ if _p(E, q).get('idade', 0) >= 40]
    if not Q: return
    q = s.choice(Q); o = (_falso(E, k) if tipo == 'boca' else None) or _hosp(E, k); onde = E['lugares'][o]['nome'] if o in E['lugares'] else R['onde']; x = R['sinais']
    X = _pista(E, pid, k, tipo, f'{_nm(E, q)} falava de outra coisa: "{_cap(x[1])}. Para os lados {estado.de_nome(onde)}."' if tipo == 'boca' else f'{_nm(E, q)} voltou de lá, dos lados {estado.de_nome(onde)}, e conta: {x[-1]}.', l)
    if X: _recado(E, X)


@G.em('coleta.depois', ordem=70)
def _no_chao(E, pid, l):
    """a primeira pista está no chão: num ermo a até duas estradas da boca"""
    import estado
    a = _anda(E) if vale(E) and pid == eu(E) else {}; k = a.get('k')
    if a.get('espera') != 'chao' or not k or _saltos(E, _p(E, pid)['lugar'], k) > TT.PISTA_ESTRADAS or estado.sorte(E, f'terras|chao|{pid}').random() >= TT.PISTA_CHANCE * (3 if _hosp(E, k) == l else 1): return []
    return _pista(E, pid, k, 'chao', f"No chão, uma coisa que não é de bicho nem de caçador: {T_[k]['sinais'][0]}.", l)
@G.em('viagem.bloco', ordem=70)
def _no_caminho(E, pid, v):
    import estado
    a = _anda(E) if vale(E) and pid == eu(E) and not oc(E, 'achado_em') and not _t(E, pid) else {}
    if a.get('espera') != 'chao' or not a.get('k') or estado.sorte(E, f'terras|chao|{pid}').random() >= TT.PISTA_CHANCE: return []
    return _pista(E, pid, a['k'], 'chao', f"Da estrada, ao longe: {T_[a['k']]['sinais'][0]}.", v['estrada'])


# ==================== O MUNDO, SEM ELE ====================
def ida_npc(E, pids, k, blocos=3, preparos=0, sorte=None, sai_no_aviso=False):
    """a gente do mundo entra num lugar pela MESMA conta, sem tela: dict(golpe, morreu=[ids], L, ef, refem, conta, aviso). Quem chama aplica os efeitos (o PV e a morte vão neles)"""
    import estado
    r = sorte or estado.sorte(E, f"terras|ida|{k}|{'+'.join(pids)}"); g = ficha(E, pids); n = max(0, min(3, preparos)); pr = 'abc'[:n]; pr += ''.join(x for x in _de_graca(k, len(pids)) if x not in pr); t = dict(preparo=pr, folga=len(pr), lid=lid(E, k)); d = DadoMudo(r); out = []; P = PLANO.get(k)
    for i, a in enumerate(P if P is not None else ('bloco',) * max(1, blocos)):
        C = Cena(k, t, g, d, bl=(1 + i) % 6, c=dict(luz=1, peso=g[0]['peso'])); passo(C, a); out += C.out
        if t.get('aviso') and sai_no_aviso or para(C): break
    preso = [q for q, v in t['fora'].items() if v[0] != 'refem']; morto = list(dict.fromkeys([o[1] for o in out if o[0] == 'morre'] + (preso if len(preso) == len(pids) or k in ('fundo', 'boca') else []))); perde = {}
    for o in out:
        if o[0] == 'pv' and o[1] not in morto: perde[o[1]] = perde.get(o[1], 0) + o[2]
    ef = [['pessoa', q, 'pv', 'soma', -x] for q, f in perde.items() if (x := min(_p(E, q)['pv'] - 1, round(f * estado.pv_max(_p(E, q))))) > 0] + [['pessoa', q, 'estado', 'poe', 'morto'] for q in morto]
    return dict(golpe=t['golpes'], morreu=morto, L=[], ef=ef, refem=[q for q, v in t['fora'].items() if v[0] == 'refem' and q not in morto], conta=t.get('conta', 0), aviso=t.get('aviso', 0))


NAO_VAI = ('vela', 'posto', 'fundo', 'terceiro', 'casal', 'lenta', 'campo', 'boca')      # onde a gente do mundo não vai por acaso: tem dono, porta, barco ou segredo
def _npc_vai(E):
    """uma semana em doze, um a três do mundo vão a um lugar aberto. Quem volta traz; quem não volta vira nome"""
    import estado, noticias
    s = estado.sorte(E, 'terras|semana')
    if s.random() >= 1 / TT.IDA_MUNDO: return
    K = sorted(k for k in T_ if lid(E, k) and k not in NAO_VAI and regra(E, lid(E, k), k if recanto(k) else None))
    if not K: return
    k = s.choice(K); l = lid(E, k); V = _povoados(E, l); de = estado.de_nome(T_[k]['nome'])
    Q = [q for q, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] in V and not p.get('jogador') and p.get('papel') in ('caçador', 'aventureiro', 'mineiro', 'lenhador', 'ladino', 'druida') and not estado.fora(E, q)]
    if not Q: return
    g = s.sample(Q, min(len(Q), s.randint(1, 3))); R = ida_npc(E, g, k, 3, s.randint(0, 3), sai_no_aviso=s.random() < .7); v = _p(E, g[0])['lugar']; ef = list(R['ef']); W = E['lugares'][l].get('veios') or {}
    if R['morreu']: ef += _morto_ef(E, k, R['morreu'][0], l) + noticias.nova(E, v, f"{_e(_nm(E, q) for q in R['morreu'])} não {'voltaram' if len(R['morreu']) > 1 else 'voltou'} {de}", 2, ('morte', 'terras'), ja=ef)
    elif not R['golpe'] and (m := next((x for x in sorted(W) if W[x] > 1 and TT.CAT_DA.get(x, 9) <= 3 and x in T_[k]['da']), None)) and s.random() < .3: ef += [['lugar', l, 'veios.' + m, 'soma', -1]] + noticias.nova(E, v, f'{_nm(E, g[0])} trouxe {nome_mat(E, __import__('estado').eu(E) or g[0], m)} {de}, e não diz como', 1, ('terras',), ja=ef)
    _ap(E, 'variedade', ef, f"{_e(_nm(E, q) for q in g)}: a ida {T_[k]['em']}", l, g)


def _mundo_abre(E):
    """no primeiro ano o mundo acha dois lugares sozinho, com o nome de quem achou: ele chega em segundo"""
    import estado, noticias
    d = _dia(E); D0 = _oc(E).get('entrada/terras') or d; n, ult = oc(E, 'mundo') or [0, D0]
    if n >= TT.MUNDO_ABRE or d - D0 > 364 or d - ult < TT.MUNDO_CADA or estado.sorte(E, 'terras|mundo').random() > 1 / 4: return
    e = eu(E); aqui = _p(E, e)['lugar'] if e else None; K = [k for k in segredo('FILA') if _pode_abrir(E, k) and k not in (_anda(E).get('k'), 'casal', 'colo', 'vela')]
    for k in sorted(K, key=lambda k: -(_saltos(E, aqui, k) % 99) if aqui else 0):
        V = _povoados(E, _hosp(E, k)); Q = [q for q, p in sorted(E['gente'].items()) if p['estado'] == 'vivo' and p['lugar'] in V and not p.get('jogador') and p.get('idade', 0) >= 16 and not estado.fora(E, q)]
        if not Q: continue
        q = next((x for x in Q if _p(E, x).get('papel') in ('caçador', 'aventureiro', 'mineiro')), Q[0])
        if not abre(E, k, q, 'o mundo achou'): continue
        ef = [oc_ef('mundo', [n + 1, d])] + pagina_ef(E, q, k, 'visto') + (pagina_ef(E, e, k, 'boato') if e else []); _ap(E, 'variedade', ef + noticias.nova(E, _p(E, q)['lugar'], f"{_nm(E, q)} achou {T_[k]['nome']}: {T_[k]['sinais'][0]}", 2, ('terras',), ja=ef), f"{_nm(E, q)} acha {T_[k]['nome']}", lid(E, k), [q]); return


def _prazos(E):
    """quem ficou para trás, e o tempo dele"""
    import noticias, estado
    for q, v in sorted(ficou(E).items()):
        p = E['gente'].get(q)
        if not p or p['estado'] != 'vivo': _ap(E, 'variedade', [oc_ef('fica/' + q, None)], '(segredo do Mestre) já não espera'); continue
        if v['ate'] >= _dia(E) or p.get('jogador'): continue
        l = v['lid']; de = estado.de_nome(T_[v['k']]['nome'])
        if v['como'] == 'guarda': _ap(E, 'variedade', _solta_ef(E, q) + _posto_vazio(E, 'cansaço'), f"{p['nome']} abre a porta que guardava, e volta sozinho", l, [q]); continue
        ef = _solta_ef(E, q) + [['pessoa', q, 'estado', 'poe', 'morto']] + _morto_ef(E, v['k'], q, l); _ap(E, 'variedade', ef + noticias.nova(E, p['lugar'] if _pop(E, p['lugar']) else l, f"{p['nome']} ficou {T_[v['k']]['em']}, e ninguém foi buscar", 3, ('morte', 'terras'), ja=ef), f"{p['nome']} não volta {de}", l, [q])


def _calendario(E):
    """o que anda nos lugares abertos: o posto que alguém toma, os que chegam ao buraco, a coroa que sobe ao Casal, os mortos que saem atrás da casa que venceu, o sino que cala"""
    import noticias, estado
    d = _dia(E); r = lugar(E, 'posto'); c = segredo('CUSTODIO')
    if r.get('aberto') and not r.get('aberta') and d - r['aberto'] > TT.POSTO['dias']:
        q = E['gente'].get(c['pid']) or {}; ef = _posto_vazio(E, 'tomado') + ([['pessoa', c['pid'], 'estado', 'poe', 'morto']] if q.get('estado') == 'vivo' else []); _ap(E, 'variedade', ef + (noticias.nova(E, c['povoado'], 'quem levava sopa ao velho do posto voltou com a panela cheia: a porta estava aberta, e ele no chão', 3, ('morte', 'terras'), ja=ef) if _pop(E, c['povoado']) else []), 'o posto cai', r['lid'])
    r = lugar(E, 'cratera'); l = r.get('lid')
    if r.get('aberto') and not r.get('fim') and l in E['lugares']:
        n = d - r['aberto']; q = TT.CRATERA['chega'].get(n); v = next(iter(_povoados(E, l)), None)
        if q and v: _ap(E, 'variedade', noticias.nova(E, v, f"mais gente no buraco da estrela: {q}", 2, ('terras',)) + (_reg_ef(E, 'cratera', lei=['fechada', q]) if n >= 4 and not r.get('lei') else []), 'mais um grupo no buraco', l)
        _chegada(E, l)
        if d > r['ate']: _ap(E, 'variedade', _reg_ef(E, 'cratera', fim=d) + [['lugar', l, 'veios', 'poe', {}]], 'o buraco volta a ser pasto', l)
    r = lugar(E, 'casal')
    if r.get('coroa') and d >= r['coroa'] and not r.get('fim'): _casal_cai(E, r)
    for c in ('sai', 'volta'):
        r = lugar(E, 'campo')
        if r.get(c) and d >= r[c][0]:
            casa = r[c][1]; onde = next((p['lugar'] for _, p in sorted(E['gente'].items()) if p.get('casa') == casa and p['estado'] == 'vivo' and _pop(E, p['lugar'])), None); ef = _reg_ef(E, 'campo', {x: y for x, y in r.items() if x != c}) + _frente_mortos(E, onde)
            _ap(E, 'variedade', ef + (noticias.nova(E, onde, 'homens de elmo velho atravessaram o campo de noite, a caminho da casa do senhor, e não falaram com ninguém', 3, ('mortos', 'terras'), ja=ef) if onde else []), 'os mortos do Campo andam', onde)
    r = lugar(E, 'fundo'); l = r.get('lid')
    if r.get('aberto') and not r.get('fim') and ((E['lugares'].get(l) or {}).get('veios') or {}).get('bronze-da-maré', 1) < 1: _ap(E, 'variedade', _reg_ef(E, 'fundo', fim=d) + noticias.nova(E, l, 'o sino do fundo calou, e a maré subiu sem avisar', 3, ('terras',)), 'o sino cala', l)
def _chegada(E, l):
    """a lei que ELE escreveu, vivida pelos que chegam: na aberta, cada grupo tira uma e fica em paz; no quinhão, tira uma e fica a dever-lha; na fechada, espera por ele uns dias, e depois serve-se e não esquece. Um grupo por dia"""
    import gente, estado, noticias
    r = lugar(E, 'cratera'); lei = r.get('lei'); N = TT.CRATERA; e = eu(E); d = _dia(E)
    if not lei or not e or lei[1] != e: return
    levou = list(r.get('levou') or []); q, desde = r.get('chegou') or (None, 0)
    if not q: q = next((x for n, x in sorted(N['chega'].items()) if n <= d - r['aberto'] and x not in levou), None)
    if not q: return
    tem = ((E['lugares'][l].get('veios') or {}).get('ferro-de-estrela') or 0) >= 1; v = next(iter(_povoados(E, l)), None); tira = [['lugar', l, 'veios.ferro-de-estrela', 'soma', -1]] if tem else []
    Q = [k for k, p in sorted(E['gente'].items()) if v and p['estado'] == 'vivo' and p['lugar'] == v and k != e and not estado.fora(E, k)]; C_ = {}
    for x in [y for _, y in sorted(N['chega'].items())]:     # quem do povoado veio com cada grupo: um rosto para cada, enquanto houver gente
        W = [k for k in Q if k not in C_.values()] or Q; C_[x] = next((k for k in W if _p(E, k).get('papel') in N['cara'].get(x, ())), None) or (estado.sorte_fixa(E, f'terras|cara|{x}').choice(W) if W else None)
    cara = C_.get(q)
    if lei[0] == 'fechada':
        if not r.get('chegou'): _ap(E, 'variedade', _reg_ef(E, 'cratera', chegou=[q, d]), f'{q} espera na borda do buraco', l); return
        if d - desde < N['espera']: return
        ef = _reg_ef(E, 'cratera', chegou=None, levou=levou + [q]) + tira + (gente.lembra(E, cara, e, 'fechou o buraco da estrela, e nem lá ficou', -3) if cara else []); _ap(E, 'variedade', ef + (noticias.nova(E, v, f'{q} cansou de esperar por quem fechou o buraco da estrela, e serviu-se', 1, ('terras',), ja=ef) if tem and v else []), f'{q} serve-se no buraco', l, [cara] if cara else []); return
    ef = _reg_ef(E, 'cratera', levou=levou + [q]) + tira
    if lei[0] == 'quinhão' and cara: ef += gente.lembra(E, cara, e, f'deu a {q} a parte que era deles, no buraco da estrela, e não pediu nada na hora' if tem else f'recebeu {q} em paz no buraco da estrela, e não havia mais o que dar', 3 if tem else 1)
    _ap(E, 'variedade', ef, f'{q} tira a sua no buraco, pela lei {"do quinhão" if lei[0] == "quinhão" else "aberta"}' if tem else f'{q} chega ao buraco, e já não há', l, [cara] if cara else [])
def _frente_mortos(E, onde):
    """a frente de mortos que já anda naquelas terras ganha um passo (nenhuma nasce aqui: as frentes são de quem as faz)"""
    k, f = next(((k, f) for k, f in sorted((E['mundo'].get('frentes') or {}).items()) if not f.get('fim') and f.get('onde') == onde and any('mort' in str(x) for x in f.get('passos') or [])), (None, None))
    return [['mundo', 'frentes', f'{k}.passo', 'poe', f['passo'] + 1]] if k and f['passo'] < len(f['passos']) - 1 else []
def _casal_cai(E, r):
    """a coroa sobe: os trinta pagam, e a verdade que o velho guardava sai da arca"""
    import noticias, gente
    ef = _reg_ef(E, 'casal', fim=_dia(E), coroa=None); v = next(iter(_povoados(E, r['lid'])), None)
    for q, x in sorted(ficou(E).items()):
        if x['k'] == 'casal': ef += _solta_ef(E, q) + gente.lembra(E, q, r.get('contou') or eu(E), 'os homens da coroa acharam o Casal, e ele estava lá', -4)
    _ap(E, 'variedade', ef + (noticias.nova(E, v, 'a coroa achou trinta pessoas que não estavam em livro nenhum' + (', e um velho mostrou uma escritura' if segredo('CASAL').get('escritura') else ''), 3, ('terras', 'coroa'), ja=ef) if v else []), 'a coroa chega ao Casal', r['lid'])


def virada(E):
    """o dia virou: a minha parte (as pistas, os prazos, o calendário, o mundo que acha sozinho) e a das outras duas"""
    if not G.vale(E) or not vale(E): return
    if ef := [y for k, p in E['gente'].items() if (p.get('marca') or {}).get('terra_fica') for y in _guarda_ef(E, k)[1]]: _ap(E, 'variedade', ef, 'o que o poço guardava volta')
    _prazos(E); _calendario(E); _deitados(E); _pista_do_dia(E); d = _dia(E); x = oc(E, 'recado'); e = eu(E)
    if d % 7 == 2: _npc_vai(E); _mundo_abre(E)
    if x and d - x[0] > 2: _ap(E, 'variedade', [oc_ef('recado', None)], '(segredo do Mestre) o recado já é velho')
    v = _oc(E).get(f'alma/lugar/{e}') if e else None      # o lugar que alguém lhe contou por segredo (a 14): a boca se acha
    if isinstance(v, dict) and v.get('dia') == d - 1 and (L := acha(E, e, v['lugar'] if v.get('lugar') in T_ else None)): _recado(E, L)
    for n in ('veios', 'passado'): _chama(n, 'virada', None, E)


# ==================== A TELA ====================
def mesa_pedacos(E, pid):
    t = _t(E, pid); x = oc(E, 'recado'); L = [f"{T_[t['k']]['nome']}: {_quadro(t)}"] if t else [x[1].splitlines()[0]] if x else []
    return L + [f"{_nm(E, q)} ficou {T_[v['k']]['em']}, até o Dia {v['ate']}" for q, v in sorted(ficou(E).items(), key=lambda x: x[1]['ate']) if v['ate'] < 9000 and q != pid][:2]
def _corta(x, n):
    while len(x.encode()) > n: x = x[:-2].rsplit(' ', 1)[0] + '…'
    return x
def mesa(E):
    """uma linha só, até 250 bytes, com o que está vivo; sem nada, nenhuma"""
    pid = eu(E) if G.vale(E) and vale(E) else None
    if not pid: return []
    A = ' · '.join(mesa_pedacos(E, pid)); B = [x for n in ('veios', 'passado') for x in (_chama(n, 'mesa_pedacos', [], E, pid) or [])]; A = _corta(A, TT.MESA_PARTE if B else TT.MESA - 10); x = ' · '.join(y.rstrip('.') for y in [A] + B if y)
    return [_corta(f'Terra: {x}.', TT.MESA)] if x else []
def _dos(E, f): return [x for n in ('veios', 'passado') for x in (_chama(n, f, [], E) or [])]
def voce(E): return _dos(E, 'voce') if G.vale(E) and vale(E) else []
def retomar(E):
    if not G.vale(E) or not vale(E): return []
    pid = eu(E); t = _t(E, pid) if pid else None; return ([f"Está {T_[t['k']]['em']} (`terras.py`)."] if t else []) + _dos(E, 'retomar')
def so_mestre(E):
    """a verdade do lugar em que ele está, e a pista que o mundo tem pronta"""
    if not G.vale(E) or not vale(E): return []
    pid = eu(E); t = _t(E, pid) if pid else None; L = []; a = _anda(E); x = segredo('VERDADE').get(t['k']) if t else None
    if x: L.append(f"{_cap(T_[t['k']]['nome'])}: {x[0]}." + (f" Pistas para a cena: {'; '.join(x[1])}." if x[1] else ''))
    elif not t and a.get('espera') and a.get('k'): R = T_[a['k']]; L.append(f"Terra: a próxima pista é de {R['nome']} ({a['espera']}): {R['sinais'][min(TT.PISTAS.index(a['espera']), len(R['sinais']) - 1)]}.")
    return L + _dos(E, 'so_mestre')
def registra(E): [_chama(n, 'registra', None, E) for n in ('veios', 'passado')]
def efeitos_entrada(E):
    """a entrada: o registro dos dezoito, fechados. Nada nasce no mapa, nada muda no que ele conhece, nenhuma prata"""
    ef = [oc_ef(k, dict(pistas=[], aberto=0)) for k in T_ if not lugar(E, k)]; return ([('entrada', ef, '(segredo do Mestre) dezoito lugares com regra, ainda por achar', None)] if ef else []) + _dos(E, 'efeitos_entrada')
import caderno
@(lambda f: caderno.soma_total('lugar', f))
def _paginas(E): return len(T_) if vale(E) else 0


# ==================== A LINHA DE COMANDO ====================
def _responde(E, pid, pos, op):
    t = _t(E, pid); c = (getattr(parte('veios'), 'COMANDOS', None) or {}).get('responde')
    if t and t['k'] == 'mar': return responde_mar(E, pid, pos[0] if len(pos) == 1 and not op else '')
    return c[0](E, pid, pos, op) if c else _nao('Ninguém lhe perguntou nada.')
def _abre_mestre(E, pid, pos, op):
    """SÓ O MESTRE: a queda da estrela, ou a boca de um lugar que a história pede agora"""
    k = pos[0] if pos else None; p = op.get('perto')
    if k not in T_ or len(pos) > 1 or set(op) - {'perto'}: _nao('SÓ O MESTRE: `terras.py abre K [perto=POVOADO]`.')
    if p and not _pop(E, p): _nao(f'não há o povoado "{p}".')
    if not abre(E, k, None, 'a mão do Mestre', perto=p): _nao('Esse já está aberto, ou falta o lugar de onde se vai a ele (a cratera pede perto=POVOADO).')
    return f"(SÓ O MESTRE) {T_[k]['nome']} abre{' ' + __import__('estado').em(E, lid(E, k)) if lid(E, k) else ''}. O jogador ainda não sabe."
MEUS = {'ver': (ver, 'ver'), 'olha': (olha, 'olha LUGAR'), 'faz': (faz, 'faz LUGAR ATO'), 'responde': (_responde, 'responde a|b|c|d'), 'abre': (_abre_mestre, 'abre LUGAR [perto=POVOADO] (SÓ O MESTRE)')}
def comandos(): return {**{k: v for n in ('veios', 'passado') for k, v in (getattr(parte(n), 'COMANDOS', None) or {}).items()}, **MEUS}
def _acaba_ali(E, pid, t):
    """quem morreu num comando daqui com a saída ao ermo aberta: ela fecha pelo caminho da caça (quem foi junto fica solto), e a tela conta a morte"""
    import caca, estado
    p = _p(E, pid)
    if p['estado'] == 'vivo': return t
    L = [x for x in t.split('\n') if x.strip()]
    if _t(E, pid): _ap(E, 'variedade', _velha_ef(E, pid, _t(E, pid)), f"a ida de {p['nome']} acaba ali", quem=[pid])
    return caca._morreu(E, pid, L)['texto'] if caca.saida(p) else t if f"{p['nome']} morre" in t else '\n'.join(L + [f"{p['nome']} {estado.morte_diz(E, p)}: o que levava fica ali, com o corpo."])
def aberto_diz(E, pid):
    """(estado.o_aberto) o lugar em que ele está sem saída de caça nem descida, e como se sai de lá; ou None"""
    t = _t(E, pid) if vale(E) else None; return {'caldeiras': 'armou a bancada nas Caldeiras Mansas: `terras.py faz caldeiras sair` desce a serra', 'fundo': 'está no barco: `terras.py faz fundo subir` volta ao porto'}.get(t['k']) if t and not _saida(E, pid) and _em_curso(E, pid, t) else None
def comando(E, pid, a):
    """a linha de comando, sem ler nem gravar: (o texto, se mexeu no mundo)"""
    if not vale(E): sys.exit('este mundo ainda não tem os lugares com regra. Nada mudou.')
    C = comandos(); c = a[0] if a else 'ver'; uso = ' · '.join(v[1] for v in C.values() if 'MESTRE' not in v[1]); e_op = lambda x: '=' in x and ' ' not in x.split('=', 1)[0]
    if c == 'ajuda': return 'os comandos: ' + uso, False
    if c not in C: sys.exit(f'não entendi "{c}": {uso}. Nada mudou.')
    op = dict(x.split('=', 1) for x in a[1:] if e_op(x)); pos = [x for x in a[1:] if x.strip() and not e_op(x)]
    if _p(E, pid)['estado'] != 'vivo': sys.exit(f'{_nm(E, pid)} não pode mais nada')
    import sombra
    pos = sombra.palavras('terras', [c] + pos, op)[1:]      # a palavra e a opção que o comando não conhece recusam aqui (tabelas_palavras.py), antes de gastar bloco, prata ou dado
    n = len(E.get('_novos') or ()); MEU[0] = int(c in MEUS)
    try:
        if c != 'ver' and c in MEUS and c != 'responde' and (x := G.primeiro('ato.tranca', E)): sys.exit(x)
        t = C[c][0](E, pid, pos, op); t = _acaba_ali(E, pid, t if isinstance(t, str) else '\n'.join(t)); return t, len(E.get('_novos') or ()) != n
    finally: MEU[0] = 0
def _main(a):
    import estado
    G.carrega(); E = estado.carrega(); pid = estado.eu(E)
    if not pid: sys.exit('não há personagem neste mundo')
    t, mexe = comando(E, pid, [x for x in a if x.strip()])
    if mexe:
        import ato
        estado.grava(E); t += '\n' + ato.ultima_linha(E, pid)
    print(t)


import importlib
for _n in ('veios', 'passado'):                             # as outras duas partes: a que falta, cala
    try: importlib.import_module('terras_' + _n)
    except ModuleNotFoundError as _x:
        if _x.name != 'terras_' + _n: raise

