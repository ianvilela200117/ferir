#!/usr/bin/env python3
# MOTOR 10 — A CURA DE MÃO (a etapa 310, a parte 10): o que quem cura faz fora da luta, e não é tratar ferida (isso é o magia_mundo.py tratar)
"""cura.py — as ordens da cura que não são o tratamento de sempre.
  python3 cura.py doente PACIENTE            trata a febre (a peste do mundo pega gente): 1 bloco leve, 1 remédio, mão de cura de Treinado; o teste é da Sabedoria (ou da Afinidade) de quem trata
  python3 cura.py emplastro PACIENTE         o Emplastro Mascado (a única do Erveiro): 1 de erva, sem gastar bloco
  python3 cura.py ver                        quem está doente ou ferido aqui
A ferida trata-se com `magia_mundo.py tratar PACIENTE`; a faixa, o caldo e a cadeira são `habilidade.py faixa|caldo|cadeira`. O que cada classe faz a mais está no unica_gente.py."""
import sys
import estado


def ver(E, pid):
    """quem está doente ou ferido no lugar"""
    lid = estado.onde(E, pid); L = []
    for q, x in sorted(E['gente'].items()):
        if not isinstance(x, dict) or x.get('estado') != 'vivo' or estado.onde(E, q) != lid: continue
        f = x.get('feridas') or []; d = isinstance((x.get('marca') or {}).get('u_doente'), dict)
        if f or d: L.append(f"{x['nome']} [`{q}`]: " + ' · '.join(([f"{len(f)} {'ferida' if len(f) == 1 else 'feridas'}{' (grave)' if any(y['grave'] for y in f) else ''}"] if f else []) + (['com a febre'] if d else [])))
    return '\n'.join(L) or 'ninguém aqui está ferido nem doente.'


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    if __import__('unica_gente').comando('cura'): sys.exit()
    if sys.argv[1:2] == ['ver']: E = estado.carrega(); print(ver(E, estado.pessoa_dita(E, next((a[5:] for a in sys.argv[2:] if a.startswith('quem=')), None)))); sys.exit()
    print(__doc__)
