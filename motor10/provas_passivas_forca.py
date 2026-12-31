#!/usr/bin/env python3
"""provas_passivas_forca.py — a área 9: a força dos dons na luta, medida em pares (a mesma semente com e sem). Reprova acima de +6 por dom e de +10 somados (desenho 2.5).
Uso: python3 provas_passivas_forca.py [PARES]   (600 por linha: menos de 1 minuto)"""
import copy, os, random, secrets, sys, tempfile, time

sys.dont_write_bytecode = True; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); os.chdir(AQUI)
_TMP = tempfile.TemporaryDirectory(prefix='provas_passivas_forca_'); os.environ['MOTOR10_MUNDO'] = _TMP.name
_R = random.Random(5); secrets.randbelow = lambda n: _R.randrange(n); secrets.choice = lambda x: _R.choice(x)

import luta, ganchos as G, passivas
from pessoas import padrao, veste

G.carrega(); T0 = time.time(); FALHAS = []
N = int(sys.argv[1]) if len(sys.argv) > 1 else 600


def lut(nm, nv, pas=None, x=None, peca=False):
    p = veste(padrao(nm, nv, molde='guerreiro'), arma=('espada', 3), armadura=('malha', 3), escudo=3)
    if pas: p['pas'] = pas; p['da_var'] = ['pas', 'pas_x']; p['pas_x'] = x or {}
    if peca: p['equip']['armaduras'][0]['id'] = 'it_a'
    return p


def taxa(a, b):
    v = 0
    for i in range(N):
        _R.seed(1000 + i); S = luta.nova([copy.deepcopy(a)], copy.deepcopy(b), quieto=True, var=True); luta.corre(S)
        v += 1 if S['fim'] == 'A' else 0 if S['fim'] == 'B' else .5
    return 100 * v / N


UM = [lut('B0', 30)], 30, {}
TRES = [lut(f'B{i}', 30) for i in range(3)], 130, {}


def linha(nome, teto, pas, x, grupo, peca=False):
    inim, nv, base = grupo
    if peca not in base: base[peca] = taxa(lut('Ana', nv, peca=peca), inim)
    d = taxa(lut('Ana', nv, pas, x, peca), inim) - base[peca]
    print(('  passa  ' if d <= teto else '  FALHA  ') + f'{nome}: {d:+.1f} (teto +{teto})'); sys.stdout.flush()
    if d > teto: FALHAS.append(nome)


xt = {'ferro': ['it_a'], 'causas': [['golpe:corte', 'braços']]}
tres = {'um_por_vez': True, 'mao_matou': 2, 'ferro_primeiro': True}
linha('um_por_vez, contra três', 6, {'um_por_vez': True}, None, TRES)
linha('mao_matou 2, contra três', 6, {'mao_matou': 2}, None, TRES)
linha('ferro_primeiro com a peça', 6, {'ferro_primeiro': True}, xt, UM, True)
linha('dor_depois', 6, {'dor_depois': True}, None, UM)
linha('cicatriz 3 + voto 3 (dois dons)', 10, {'cicatriz': 3, 'voto_velho': 3}, xt, UM)
linha('um_por_vez + ferro_primeiro + mao_matou, contra três', 10, tres, xt, TRES, True)
linha('as três + dor_depois + cicatriz 3, contra três', 10, dict(tres, dor_depois=True, cicatriz=3), xt, TRES, True)
print(f"\n{'TUDO PASSOU' if not FALHAS else str(len(FALHAS)) + ' FALHA(S)'} · {time.time() - T0:.0f}s"); sys.exit(1 if FALHAS else 0)
