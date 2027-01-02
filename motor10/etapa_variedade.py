#!/usr/bin/env python3
"""etapa_variedade.py — MOTOR 10, A ETAPA DA VARIEDADE: A ENTRADA NO SAVE (o contrato: projeto/etapa_variedade/CONTRATO.md; o como: projeto/etapa_variedade/PROGRAMAR.md).

Acontece UMA vez. Põe o marco `mundo.oculto['entrada/variedade']` e chama, na ordem de FRENTES, o `efeitos_entrada(E)` de cada área pronta, cada uma com o marco dela (`entrada/NOME`).
Nenhum dado do jogador rola, o relógio não anda, a prata do mundo só muda no que a frente declarar (`prata_nova(E)`), e a ficha do jogador sai como entrou.

  python3 etapa_variedade.py entrada      faz a entrada (a segunda recusa) e escreve a saída em mundo/saidas/entrada_variedade.txt (SÓ O MESTRE)
"""
import sys, os, json, importlib, importlib.util

MARCO = 'entrada/variedade'
FRENTES = ('materiais', 'reacoes', 'feras', 'forja_alta', 'armas_var', 'vestes', 'elementos', 'reinos', 'alma', 'terras', 'tramas', 'oficina_viva', 'ativas', 'passivas', 'cena', 'indole', 'ramos')      # os módulos já fechados, na ordem em que entram. Uma área só entra aqui com a nota dela.
FALTAM = ()   # as áreas sem a nota dos dois juízes. A entrada de verdade só abre com isto vazio


def pronta(frentes=None, faltam=None):
    """o que ainda impede a entrada no save ('' = nada). As provas entram com um pedaço por `entra(E, frentes=...)`, em memória; o save só entra inteiro"""
    f, q = FRENTES if frentes is None else frentes, FALTAM if faltam is None else faltam
    if q: return 'faltam áreas: ' + ', '.join(q)
    if not f: return 'FRENTES está vazia'
    if len(set(f)) != len(f): return 'FRENTES tem módulo repetido'
    sem = [n for n in f if importlib.util.find_spec(n) is None]
    return 'módulo que não existe: ' + ', '.join(sem) if sem else ''


def prata(E):
    import mercado; return mercado.prata_do_mundo(E)


def entra(E, frentes=None, conta=None):
    """a entrada, em memória (quem chama grava). Devolve as linhas. Serve ao save, ao mundo novo e às provas"""
    import estado
    if MARCO in (E['mundo'].get('oculto') or {}): sys.exit('a etapa da variedade já entrou neste mundo: não roda duas vezes')
    dia = E['relogio']['dia']; L = []; antes = prata(E); nova = 0; aberto = E['relogio'].get('bloco')
    eu = [(k, json.dumps(v, sort_keys=True, ensure_ascii=False)) for k, v in E['gente'].items() if v.get('jogador')]
    estado.aplica(E, 'entrada', [['mundo', 'oculto', MARCO, 'poe', dia]], texto='(segredo do Mestre) o mundo ficou maior: a etapa da variedade')
    for nome in (FRENTES if frentes is None else frentes):
        mod = importlib.import_module(nome); m = f'entrada/{nome}'; n = 0
        if m in (E['mundo'].get('oculto') or {}): continue
        for tipo, ef, texto, lugar in getattr(mod, 'efeitos_entrada', lambda E: [])(E):
            if ef: estado.aplica(E, tipo, ef, onde=lugar, texto=texto); n += 1; L.append(f'{nome}: {texto}')
        estado.aplica(E, 'entrada', [['mundo', 'oculto', m, 'poe', dia]], texto=f'(segredo do Mestre) a frente {nome} entrou')
        nova += getattr(mod, 'prata_nova', lambda E: 0)(E); L.append(f'{nome}: {n} evento(s)')
    for k, x in eu:
        if json.dumps(E['gente'][k], sort_keys=True, ensure_ascii=False) != x: sys.exit(f'a entrada mexeu na ficha do jogador ({k}): recusada')
    if (E['relogio']['dia'], E['relogio'].get('bloco')) != (dia, aberto): sys.exit('a entrada andou o relógio: recusada')
    if abs(prata(E) - antes - nova) > 1e-6: sys.exit(f'a prata do mundo mudou sem ser dita: {antes} → {prata(E)} (declarada: {nova})')
    e = estado.valida(E)
    if e: sys.exit('o mundo saiu torto da entrada: ' + '; '.join(map(str, e[:5])))
    return L


def main(a):
    import estado
    if a != ['entrada']: sys.exit('uso: python3 etapa_variedade.py entrada')
    if pronta(): sys.exit(f'a etapa ainda não pode entrar no save: {pronta()}. Nada foi escrito')
    E = estado.carrega(); e = estado.valida(E)
    if e: sys.exit('o save já está torto antes da entrada: ' + '; '.join(map(str, e[:5])))
    L = entra(E); estado.grava(E)
    c = os.path.join(os.environ.get('MOTOR10_MUNDO') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mundo'), 'saidas'); os.makedirs(c, exist_ok=True)
    with open(os.path.join(c, 'entrada_variedade.txt'), 'w', encoding='utf-8') as f: f.write('SÓ O MESTRE\n' + '\n'.join(L) + '\n')
    print(f'a etapa entrou: {len(L)} linhas em mundo/saidas/entrada_variedade.txt (SÓ O MESTRE)')


if __name__ == '__main__': main(sys.argv[1:])
