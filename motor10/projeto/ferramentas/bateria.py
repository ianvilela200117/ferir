#!/usr/bin/env python3
"""bateria.py FOTO N K [so=a,b] [fora=a,b]: roda os bancos na foto, K de cada vez; cada saída em FOTO/../logs/<banco>.txt e o resumo em RESUMO.txt (uma linha por banco: rc, tempo, a última linha e as FALHAS)"""
import os, subprocess, sys, time, threading, queue
D, N, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); op = dict(x.split('=', 1) for x in sys.argv[4:] if '=' in x)
L = os.path.join(os.path.dirname(D), 'logs'); os.makedirs(L, exist_ok=True); n = str(N)
# (banco, argumentos, teto de segundos): os mais demorados primeiro
B = [('provas_ano', [str(max(6, min(20, N // 15))), 'robos=3'], 14000), ('provas_unicas', [n], 14000), ('provas_habilidades', [n], 14000), ('provas_catalogo', [n], 14000), ('provas_novas', [n], 14000),
     ('provas_veio', [str(min(N, 100))], 14000), ('provas_oficio', [n], 14000), ('provas_masmorra', [n], 14000), ('provas_caca', [n], 14000), ('provas_dragoes', [n], 14000), ('provas_peso', ['6', 'robos=2'], 14000), ('provas_povos', [n], 14000),
     ('provas_evolui', [n], 14000), ('provas_dons', [str(N * 4)], 14000), ('provas_classes', [n], 14000), ('provas_talento', [n], 14000), ('provas_build', [n], 14000), ('provas_arvore', [str(N * 2)], 14000), ('provas_magia', [n], 14000), ('provas_feiticos', [n], 14000),
     ('provas_ceu', [n], 14000), ('provas_duelo', [n], 14000), ('provas_sombra', [n], 14000), ('provas_porta', [str(min(N, 120))], 14000), ('provas_leitura', [n], 14000), ('provas_nome', [n], 14000), ('provas_acertos', [str(min(N, 100))], 14000), ('provas_bancada', [n], 14000),
     ('provas_mare', ['20'], 14000), ('provas_regiao', [n], 14000), ('provas_manha', [n], 14000), ('provas_mercado', [n], 9000), ('provas_criaturas', [n], 9000), ('provas_fantasia', [n], 9000), ('provas_4b', [n], 9000), ('provas_atributos', [n], 9000), ('provas_pecas', [], 9000),
     ('provas_magia5', [], 9000), ('provas_luta_cli', [n], 9000), ('provas', [n], 14000), ('provas_estrada', [], 9000), ('zz_geral', [D, '60'], 9000), ('estresse', ['3000'], 9000)]
so = [x for x in op.get('so', '').split(',') if x]; fora = [x for x in op.get('fora', '').split(',') if x]
B = [b for b in B if (not so or b[0].replace('provas_', '') in so or b[0] in so) and b[0].replace('provas_', '') not in fora and b[0] not in fora]
Q = queue.Queue(); [Q.put(b) for b in B]; T = threading.Lock()
def roda():
    while True:
        try: b, a, teto = Q.get_nowait()
        except queue.Empty: return
        s = time.time(); arq = os.path.join(L, b + '.txt'); env = {k: v for k, v in os.environ.items() if k != 'MOTOR10_MUNDO'}; env['PYTHONDONTWRITEBYTECODE'] = '1'
        with open(arq, 'w') as f:
            try: rc = subprocess.run(['nice', '-n', op.get('nice', '5'), 'python3', b + '.py'] + a, cwd=D, stdout=f, stderr=subprocess.STDOUT, env=env, timeout=teto).returncode
            except subprocess.TimeoutExpired: rc = 'TETO'
        t = open(arq, errors='replace').read().rstrip().split('\n'); falhas = [x.strip()[:60] for x in t if x.strip().startswith('FALHA') or 'Traceback' in x or 'Error:' in x]
        with T: open(os.path.join(L, 'RESUMO.txt'), 'a').write(f"{b} {' '.join(a)} | rc={rc} | {int(time.time() - s)}s | {t[-1][:110]} | falhas: {len(falhas)} {'; '.join(falhas[:6])}\n")
ts = [threading.Thread(target=roda) for _ in range(K)]; [t.start() for t in ts]; [t.join() for t in ts]
open(os.path.join(L, 'RESUMO.txt'), 'a').write('FIM da bateria\n')
