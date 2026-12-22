# MOTOR 10 — AS HABILIDADES ÚNICAS NA LUTA (a etapa 310, a parte 10): quem as faz. O núcleo (quem tem, o preço, o limite, o texto) é o unica.py; os números, dados/unicas.
"""O luta.py chama ESTAS portas, sempre atrás de `S.get('unicas')` (alguém nesta luta tem única): a luta de quem não tem classe fica igual, dado por dado.
Quem faz uma única registra UMA função por habilidade: `@unica.faz('convite', onde='luta')` `def _convite(S, f, k, n, quando, **x)`:
  k: a chave (a do trio traz o remate: tabelas_unicas.hab(k)['remate']) · n: os números do degrau (unica.luta_n) · quando: 'ordem' ou o gatilho (os 20 do vocabulário) · x: o que a porta traz.
  A ORDEM (`Nome: fazer PALAVRA [COMO] [em ALVO | em ALVO e ALVO | em si | casa N]`) já vem conferida pelo unica.luta_pode; o preço e o uso, a função os paga com unica.luta_gasta(S, f, k)
  quando a coisa acontece. O x da ordem: alvo (o lutador, ou None), alvos (a lista), casa (o número, ou None), como (a escolha: 'escudo', 'perna', a poção).
  O `acao` do número diz quanto do turno ela gasta: 1 ou mais, a ordem é o turno (a função pode devolver ações a mais que gastou); sem `acao`, ela acontece e a ordem de antes (o golpe) sai no mesmo turno.
  O que a função devolve depende da porta (abaixo): None não muda nada."""
import sys
import tabelas_unicas as U
import unica

L = None                    # o módulo luta (posto por ele na primeira porta)


def _luta():
    global L
    if L is None: import luta; L = luta
    return L


# ---------- quem ouve o quê ----------
def ouve(S, quando, f, **x):
    """o gatilho acontece para f: cada única armada nele responde, na ordem da ficha, até uma dizer algo. Devolve o que ela disse (None: nada)"""
    for k, u in (f.get('unicas') or {}).items():
        if quando not in u['gat']: continue
        fn = unica.feita(k, 'luta')
        if not fn or (f.get('unica_cala') or {}).get(k): continue      # (a mesa a desarmou: `sem PALAVRA`)
        r = fn(S, f, k, unica.luta_n(f, k), quando, **x)
        if r is not None: return r
    return None


def _todos(S, lado, quando, **x):
    """o gatilho que os do lado `lado` de pé ouvem (o aliado que caiu, o inimigo que chega): o primeiro que responde"""
    for o in _luta().de_pe(S, lado):
        if o.get('unicas'):
            r = ouve(S, quando, o, **x)
            if r is not None: return r
    return None


def _dicts(*rs):
    """junta o que duas respostas disseram ({acerto, defesa, alvo, nega...}): os números somam"""
    out = {}
    for r in rs:
        for k, v in (r or {}).items() if isinstance(r, dict) else (): out[k] = out.get(k, 0) + v if isinstance(v, (int, float)) and not isinstance(v, bool) else v
    return out


# ---------- AS PORTAS (quem chama: luta.py) ----------
def prepara(S, f):
    """a luta abre (ou alguém entra nela)"""
    f.setdefault('unica_usos', {})


def rodada(S):
    """a rodada abre: 'luta_comeca' na primeira, 'rodada_vira' nas outras"""
    for f in _luta().de_pe(S):
        if f.get('unicas'): ouve(S, 'luta_comeca' if S['r'] == 1 else 'rodada_vira', f)


def fim_rodada(S):
    """a rodada fecha: o que vencia nela"""


def comeco(S, f):
    """o turno de f começa"""


def passo(S, f, n, recuo): return n                          # quantas casas anda
def fixo(S, f, qual, w=None, alvo=None, livre=''): return 0      # o número fixo ('acerto', 'defesa', 'coragem', 'resistencia'), dentro do teto do luta._fixo (+8)
def tecnica(S, a, e, w): return 0                             # o dano fixo, no grupo TÉCNICA da pilha (o teto de +40% é o de lá)
def protecao(S, a, e, w, prot, pc, vestida): return prot      # a proteção da peça atingida (nunca abaixo de um terço)
def dano(S, a, e, w, d, j): return d                          # o dano pronto, antes de sair do PV


def vai_golpear(S, a, e, w, livre):
    """antes do dado do golpe: 'primeiro_golpe' (de quem bate) e 'inimigo_golpeia' (de quem o espera). → {acerto, defesa (somam neste golpe), alvo (outro leva), nega (o golpe não sai)}"""
    r1 = ouve(S, 'primeiro_golpe', a, alvo=e, w=w, livre=livre) if a.get('unicas') and not a.get('classe_bateu') else None
    r2 = ouve(S, 'inimigo_golpeia', e, de=a, w=w, livre=livre) if e.get('unicas') else None
    return _dicts(r1, r2)


def dado(S, a, e, w, j, df, bon):
    """o dado caiu, antes de se ler: quem o rola de novo devolve o novo (um dado só se rola de novo uma vez)"""
    return j


def errou(S, a, e, w, j, df, livre):
    """'errei' e 'erraram_em_mim'"""
    if a.get('unicas'): ouve(S, 'errei', a, alvo=e, w=w, j=j, df=df, livre=livre)
    if e.get('unicas') and e['estado'] == 'pe': ouve(S, 'erraram_em_mim', e, de=a, w=w, j=j, df=df, livre=livre)


def acertou(S, a, e, w, j, d, parte, livre):
    """'acertei' e 'levei_golpe' (d: o dano; 0 é o golpe que a armadura comeu); 'derrubei' é da porta `caiu`"""
    if a.get('unicas') and a['estado'] == 'pe': ouve(S, 'acertei', a, alvo=e, w=w, j=j, dano=d, parte=parte, livre=livre)
    if e.get('unicas') and e['estado'] == 'pe': ouve(S, 'levei_golpe', e, de=a, w=w, j=j, dano=d, parte=parte, livre=livre)


def vai_cair(S, e, d): return bool(e.get('unicas') and ouve(S, 'eu_cai', e, dano=d))      # 'eu_cai', antes de cair → True: não cai


def caiu(S, e):
    """alguém caiu: 'aliado_caiu' (os dele) e 'derrubei' (quem o derrubou) → True: a única de um dos seus o pôs de pé na hora"""
    antes = e['estado']; _todos(S, e['lado'], 'aliado_caiu', quem=e)
    if antes != 'pe' and e['estado'] == 'pe': return True
    a = _luta().por_nome(S, e.get('agressor') or '')
    if a and a.get('unicas') and a['lado'] != e['lado'] and a['estado'] == 'pe': ouve(S, 'derrubei', a, quem=e)
    return False


def fraquejou(S, f, motivo, t, cd): return bool(_todos(S, f['lado'], 'falhou_a_coragem', quem=f, motivo=motivo, t=t, cd=cd))      # 'falhou_a_coragem' dele ou de um dos seus → True: o susto não pega


def chega(S, f, de):
    """f deu um passo para a frente (de: a casa de onde veio): 'inimigo_chega' → True: para ali"""
    return bool(_todos(S, _luta().outro(f['lado']), 'inimigo_chega', quem=f, de=de))


def recua(S, f, como):
    """f vai recuar ('recuo') ou fugiu ('foge'): 'inimigo_recua' → True: não sai do lugar"""
    return bool(_todos(S, _luta().outro(f['lado']), 'inimigo_recua', quem=f, como=como))


def vai_lancar(S, f, ac):
    """f vai lançar: 'inimigo_lanca' → True: o feitiço não sai (a ação vai junto)"""
    return bool(_todos(S, _luta().outro(f['lado']), 'inimigo_lanca', quem=f, ac=ac))


# ---------- A ORDEM: `Nome: fazer PALAVRA [COMO] [em ALVO | em ALVO e ALVO | casa N]` (o COMO: `chama escudo`, `troco junta`, `frasco POÇÃO`; o que cada uma aceita: tabelas_unicas.formas) ----------
def _da_palavra(f, palavra):
    w = U.sem_acento(palavra); return next((k for k, u in (f.get('unicas') or {}).items() if w in u['pal'] or w == k), None)


def _le(S, f, o, pal, r):
    """o resto da ordem → (o COMO, os alvos (um, ou dois: `em A e B`), a casa). Recusa o que não se lê, com a forma certa"""
    i = next((i for i, w in enumerate(r) if U.sem_acento(w) in U.LIGA and not (U.sem_acento(w) == 'de' and 'em' in r[i:])), len(r)); como = ' '.join(r[:i]) or None; r = r[i:]; fixas, solta = U.formas(o)
    forma = f"a ordem é `{f['nome']}: fazer {pal}" + (f" {'|'.join(fixas + (('NOME',) if solta else ()))}" if fixas or solta else '') + ' [em ALVO | casa N]`'
    if como:
        fixa = next((x for x in fixas if U.sem_acento(x) == U.sem_acento(como)), None)
        if not fixa and not solta: sys.exit(f'{o["nome"]}: não entendi "{como}": {forma}')
        como = fixa or como
    if r and U.sem_acento(r[0]) != 'casa': r = r[1:]; r = r or sys.exit(f'{o["nome"]}: falta o alvo: {forma}')
    if not r: return como, [], None
    if U.sem_acento(r[0]) == 'casa' or len(r) == 1 and r[0].lstrip('-').isdigit():
        if not r[-1].lstrip('-').isdigit() or len(r) > 2: sys.exit(f'{o["nome"]}: qual casa? {forma}')
        return como, [], int(r[-1])
    vivos = [x for x in S['L'] if x['estado'] in ('pe', 'caido')]; acha = lambda t: f if U.sem_acento(t) == 'si' else next((x for x in vivos if x['nome'].lower() == t.lower()), None)
    t = ' '.join(r); g = acha(t)
    if g: return como, [g], None
    for j in range(1, len(r) - 1):                          # dois alvos: `em Rui e Ana`
        if r[j] == 'e' and acha(' '.join(r[:j])) and acha(' '.join(r[j + 1:])): return como, [acha(' '.join(r[:j])), acha(' '.join(r[j + 1:]))], None
    sys.exit(f'{o["nome"]} em quem? Não há "{t}" na luta: {", ".join(x["nome"] for x in vivos if x["estado"] == "pe")}')


def ordem(S, f, resto):
    """a ordem do jogador é de uma única dele? True: é, e está dada (conferida inteira, antes de qualquer dado). False: não é (segue o habilidade.ordem)"""
    pal = resto.split()
    if len(pal) < 2 or pal[0] != 'fazer': return False
    k = _da_palavra(f, pal[1])
    if not k: return False
    o = U.hab(k); como, alvos, casa = _le(S, f, o, pal[1], pal[2:]); g = alvos[0] if alvos else None
    m = unica.luta_pode(S, f, k, alvo=g)
    if m: sys.exit(m + '. Nada rolou.')
    antes = S['ordens'].get(f['nome']); antes = antes.get('antes') if antes and antes.get('acao') in ('fazer', 'unica', 'atar', 'animar', 'sede', 'dobrar', 'puxar') else antes
    f['controla'] = True; f['acuado'] = False; S['ordens'][f['nome']] = dict(acao='unica', unica=k, como=como, alvos=[x['nome'] for x in alvos], casa=casa, antes=antes); return True


def decide(S, f, o, pagou):
    """a ação de f é uma única? ('unica', chave, [alvos], casa, como) ou None. A ordem do jogador; e a escolha de quem ele não comanda (o robô, o rival, a gente do mundo: a do domínio).
    A que NÃO GASTA AÇÃO (sem `acao` no degrau, ou 0) acontece aqui mesmo, e ele segue para a ação de sempre: é assim que ela vai junto da ordem de golpe (a de antes, que volta a valer)"""
    if not f.get('controla'): return None
    if o.get('acao') != 'unica': return None
    ant = o.get('antes'); k = o['unica']
    if ant: S['ordens'][f['nome']] = ant
    else: S['ordens'].pop(f['nome'], None)
    als = [x for x in (_luta().por_nome(S, nm) for nm in o.get('alvos') or []) if x]; m = unica.luta_pode(S, f, k, alvo=als[0] if als else None)
    if m: _luta().diz(S, f"  {f['nome']}: {m}"); return None
    ac = ('unica', k, o.get('alvos') or [], o.get('casa'), o.get('como'))
    if not unica.luta_n(f, k).get('acao'): faz(S, f, ac); return None
    return ac


def faz(S, f, ac):
    """a única acontece. Devolve as ações A MAIS que ela gastou (as do número `acao` além da deste passo, e as que a função disser). A função recebe quando='ordem' e x: alvo (o lutador ou None), alvos
    (todos), casa, como"""
    k = ac[1]; n = unica.luta_n(f, k); fn = unica.feita(k, 'luta'); als = [x for x in (_luta().por_nome(S, nm) for nm in ac[2]) if x]
    r = fn(S, f, k, n, 'ordem', alvo=als[0] if als else None, alvos=als, casa=ac[3], como=ac[4]) if fn else 0
    return max(0, (n.get('acao') or 0) - 1) + (r if isinstance(r, int) and not isinstance(r, bool) else 0)


def linha(S, f):
    """na linha do lutador, no quadro da parada: as únicas de quem o jogador comanda, prontas ou gastas (só as que o motor faz)"""
    if not f.get('unicas') or not f.get('controla'): return ''
    out = []
    for k, u in f['unicas'].items():
        if u['q'] == 'passiva' or not unica.feita(k, 'luta'): continue
        o = U.hab(k); m = unica.luta_pode(S, f, k); out.append(o['nome'] + (f" (`fazer {u['pal'][0]}`)" if u['q'] == 'ativa' and u['pal'] and not m else ' (armada)' if not m else ' (não agora)'))
    return ' · única: ' + ', '.join(out) if out else ''


# ---------- O FIM ----------
def volta(E, S, f, pid, ja=()):
    """(ato.luta_fecha) a luta volta ao estado: a conta dos usos cujo limite é maior que a luta (o preço em cansaço e em dívida já vai pelos campos de sempre: cansa_mais, divida)"""
    return unica.da_luta(E, f)
