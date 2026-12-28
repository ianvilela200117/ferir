#!/usr/bin/env python3
"""caderno.py — MOTOR 10, A ETAPA DA VARIEDADE: O CADERNO DO QUE JÁ SE DESCOBRIU (o contrato: projeto/etapa_variedade/CONTRATO.md, seção 2).

O que o personagem aprendeu sobre o mundo novo: materiais, essências, bichos, ligas, lugares, reinos. O que não está no caderno aparece como "?" na tela.
Mora em `marca.caderno = {chave: {'d': dia, 't': texto}}`; morre com a pessoa, e o herdeiro recebe a parte escrita (oficina_viva).

  python3 caderno.py ver [PID]                  o que está escrito, por capítulo, e quantas páginas ainda são "?"
  python3 caderno.py escreve PID CHAVE "TEXTO"  o Mestre escreve uma página à mão (o que se aprendeu em cena)
"""
import sys

CAPITULOS = [('mat', 'OS MATERIAIS'), ('ess', 'AS ESSÊNCIAS'), ('seg', 'O QUE SE ESCONDE'), ('liga', 'AS LIGAS'), ('comb', 'O QUE COMBINA'), ('esp', 'OS BICHOS'), ('chefe', 'OS QUE TÊM NOME'),
             ('nuc', 'OS NÚCLEOS'), ('lugar', 'OS LUGARES'), ('reino', 'AS TERRAS DE FORA'), ('hab', 'O QUE SE FAZ COM AS MÃOS'), ('gente', 'AS PESSOAS'), ('obra', 'AS OBRAS'), ('lado', 'OS CAMINHOS'),
             ('apuro', 'O QUE A OBRA PERGUNTA'), ('falha', 'AS OBRAS FALHADAS'), ('jeito', 'OS JEITOS DELE'), ('fogo', 'OS FOGOS'), ('mao', 'AS OUTRAS MÃOS')]      # (variedade)
TOTAL = {}          # {capítulo: [função(E) → quantas páginas há]}: cada módulo põe a sua com `soma_total`, para o "faltam N"


def soma_total(cap, fn):
    """a conta das páginas DESTA área num capítulo (módulo relido troca a função, não a repete)"""
    L = TOTAL.setdefault(cap, []); L[:] = [f for f in L if (f.__module__, f.__qualname__) != (fn.__module__, fn.__qualname__)] + [fn]; return fn


def _livro(p): return {k: v for k, v in (((p or {}).get('marca') or {}).get('caderno') or {}).items() if v}      # a página arrancada fica None
def sabe(p, chave): return chave in _livro(p)


def _erro(chave):
    c, _, r = chave.partition('/')
    if c not in dict(CAPITULOS) or not r or '.' in chave: return f'página torta: "{chave}" (CAPÍTULO/NOME, sem ponto; os capítulos: {", ".join(k for k, _ in CAPITULOS)})'


def aprende(E, pid, chave, texto=''):
    """os efeitos que escrevem a página (nada, se já está escrita). O texto é o que o jogador lê: nunca um segredo que ele não viu"""
    e = _erro(chave)
    if e: raise ValueError(e)
    p = E['gente'][pid]
    if sabe(p, chave): return []
    return [['pessoa', pid, f'marca.caderno.{chave}', 'poe', dict(d=E['relogio']['dia'], t=texto)]]


def esquece(E, pid, chave):
    """o efeito que arranca a página (o que come nome, o que se paga com a lembrança); nada, se não está escrita"""
    return [['pessoa', pid, f'marca.caderno.{chave}', 'poe', None]] if sabe(E['gente'][pid], chave) else []


def mostra(p, chave, texto, senao='?'):
    """o texto, se a página está escrita; senão o "?" (ou o sinal, em `senao`)"""
    return texto if sabe(p, chave) else senao


def ver(E, pid):
    p = E['gente'][pid]; L = _livro(p); out = [f"O caderno de {p['nome']}: {len(L)} página{'s' if len(L) != 1 else ''}."]
    for c, titulo in CAPITULOS:
        ps = sorted((v.get('d') or 0, k, v.get('t') or '') for k, v in L.items() if k.startswith(c + '/'))
        t = TOTAL.get(c); falta = max(0, sum(f(E) for f in t) - len({k.partition('@')[0] for _, k, _ in ps})) if t else 0
        if not ps and not falta: continue
        out.append(f'## {titulo}' + (f' ({falta} por descobrir)' if falta else ''))
        out += [f"- Dia {d}: {x or k.partition('/')[2].replace('@', ' em ')}" for d, k, x in ps] or ['- ?']
    if len(out) == 1: out.append('Ainda em branco: o que ele estranhar no mundo entra aqui.')
    return '\n'.join(out)


def _main(a):
    import estado, ganchos as G
    if not a or a[0] not in ('ver', 'escreve'): sys.exit(__doc__.strip())
    E = estado.carrega(); G.carrega()
    if a[0] == 'ver':
        pid = a[1] if len(a) > 1 else estado.eu(E)
        if isinstance(pid, dict): pid = next(k for k, v in E['gente'].items() if v is pid)
        if pid not in E['gente']: sys.exit(f'não há ninguém com o id "{pid}"')
        print(ver(E, pid)); return
    if len(a) != 4: sys.exit('uso: python3 caderno.py escreve PID CHAVE "TEXTO"')
    _, pid, chave, texto = a
    if pid not in E['gente']: sys.exit(f'não há ninguém com o id "{pid}"')
    if not G.vale(E): sys.exit('este mundo ainda não recebeu a etapa da variedade')
    e = _erro(chave)
    if e: sys.exit(e)
    ef = aprende(E, pid, chave, texto)
    if not ef: sys.exit('essa página já está escrita')
    estado.aplica(E, 'mestre', ef, onde=E['gente'][pid].get('lugar'), quem=[pid], texto=f"{E['gente'][pid]['nome']} escreveu no caderno: {texto}")
    estado.grava(E); print('escrito')


if __name__ == '__main__': _main(sys.argv[1:])
