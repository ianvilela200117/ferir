#!/usr/bin/env python3
"""macaco.py SAVE PASTA SEMENTE N [codigos=...] [seg=1500]   (de dentro do motor10 a provar)
Um jogador maluco: nasce com códigos ao acaso numa CÓPIA do save (já reaberto) e dá N ordens pela linha de comando, sorteadas entre
  - o que a tela sugere entre crases (a MESA e a última saída), com os espaços em MAIÚSCULAS trocados por coisa do mundo: 65%
  - uma lista de ordens de sempre, com coisa certa e coisa torta: 35%
e, com luta aberta, uma das ORDENS DE AGORA (ou uma torta).
Acusa: programa que quebra (Traceback) · estado inválido · prata do mundo que muda · ordem inteira sugerida pela tela (sem espaço em maiúscula) que a mesma tela recusa em seguida.
Cada comando corre num filho (fork) do processo já com os módulos carregados: é o mesmo script, com sys.argv, sem o preço de abrir o Python."""
import collections, contextlib, io, json, os, random, re, runpy, shutil, signal, sys, time, traceback
sys.path.insert(0, '.')
SAVE, PASTA, SEM, N = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); OP = dict(x.split('=', 1) for x in sys.argv[5:] if '=' in x); SEG = int(OP.get('seg', 1500)); T0 = time.time()
R = random.Random(SEM); os.makedirs(PASTA, exist_ok=True); M = os.path.join(PASTA, 'mundo')
if os.path.exists(M): shutil.rmtree(M)
shutil.copytree(SAVE, M, ignore=shutil.ignore_patterns('eventos.jsonl', 'saidas'))
os.makedirs(os.path.join(M, 'saidas'), exist_ok=True)
with open(os.path.join(SAVE, 'eventos.jsonl'), encoding='utf-8') as f: ult = collections.deque(f, maxlen=1500)
open(os.path.join(M, 'eventos.jsonl'), 'w', encoding='utf-8').writelines(ult)
os.environ['MOTOR10_MUNDO'] = M; sys.dont_write_bytecode = True
MODS = [x[:-3] for x in sorted(os.listdir('.')) if x.endswith('.py') and not x.startswith(('provas', 'zz', 'estresse', 'vila_teste', 'gera'))]
for m in MODS:
    try:
        with contextlib.redirect_stdout(io.StringIO()): __import__(m)
    except BaseException: pass
import estado, mercado
LOG = open(os.path.join(PASTA, 'log.txt'), 'w', encoding='utf-8'); ACHADOS = []; CONTA = collections.Counter(); USADOS = collections.Counter()


def roda(args, passo):
    """corre `python3 SCRIPT args` num filho; devolve (rc, texto)"""
    arq = os.path.join(PASTA, 'saida.txt'); pid = os.fork()
    if pid == 0:
        try:
            signal.alarm(170); fd = os.open(arq, os.O_WRONLY | os.O_CREAT | os.O_TRUNC); os.dup2(fd, 1); os.dup2(fd, 2); sys.stdout = os.fdopen(1, 'w', encoding='utf-8'); sys.stderr = os.fdopen(2, 'w', encoding='utf-8')
            import secrets; r = random.Random(f'{SEM}|{passo}'); secrets.randbelow = r.randrange
            sys.argv = list(args); rc = 0
            try: runpy.run_path(args[0], run_name='__main__')
            except SystemExit as e:
                rc = 0 if e.code in (None, 0) else 1
                if isinstance(e.code, str): print(e.code)
            except BaseException: traceback.print_exc(); rc = 99
            sys.stdout.flush(); sys.stderr.flush(); os._exit(rc)
        except BaseException: os._exit(98)
    _, st = os.waitpid(pid, 0); rc = os.waitstatus_to_exitcode(st)
    return rc, open(arq, encoding='utf-8', errors='replace').read()


def carrega(): return estado.carrega()


def prata(E): return mercado.prata_do_mundo(E)


def acha(tipo, args, txt, passo):
    chave = (tipo, args[0], re.sub(r'\d+', '#', txt.strip().split('\n')[-1])[:160])
    if any(a[0] == chave for a in ACHADOS): return
    ACHADOS.append((chave, passo)); print(f"[{tipo}] passo {passo}: {' '.join(args)}\n    " + '\n    '.join(txt.strip().split('\n')[-7:])[:1500], flush=True)


def troca(E, tok, args):
    """o que pôr no lugar de um espaço em maiúsculas"""
    pid = estado.eu(E); p = E['gente'].get(pid) or {}; lid = p.get('lugar'); aqui = [k for k, q in E['gente'].items() if q.get('lugar') == lid and q.get('estado') == 'vivo' and k != pid]
    meus = [k for k, x in E['itens']['itens'].items() if x.get('dono') == pid]; loja = [k for k, x in E['itens']['itens'].items() if x.get('lugar') == lid and not x.get('dono')]
    import tabelas_mundo as TMU, tabelas_magia as TMA, tabelas_habilidades as TH
    ermos = [k for k, l in E['lugares'].items() if l.get('tipo') == 'ermo']; povo = [k for k, l in E['lugares'].items() if l.get('tipo') in TMU.POVOADOS]
    bens = ['comida', 'erva:0', 'erva:1', 'metal:0', 'metal:1', 'couro:0', 'osso:0', 'madeira:0', 'tocha', 'cura:0', 'fogo:0', 'banana']
    T = tok.strip('[]').upper()
    if re.fullmatch(r'N\|TUDO', T): return R.choice(['1', '3', 'tudo'])
    if T in ('N', 'NN'): return str(R.choice([1, 1, 2, 2, 3, 4, 6, 0, 99]))
    if T.startswith(('ITEM', 'PEÇA', 'PECA', 'ARMA', 'TALISMA')): return R.choice(meus or ['i9999']) if R.random() < 0.7 else R.choice((loja or ['i0001'])[:40] + ['i9999'])
    if T.startswith('BEM'): return R.choice(bens)
    if T.startswith(('ERMO',)): return R.choice(ermos or ['nada'])
    if T.startswith(('DESTINO', 'LUGAR')): return R.choice(povo or ['nada'])
    if T.startswith(('QUEM', 'PID', 'ID', 'NOME', 'FULANO', 'PESSOA')): return R.choice((aqui or ['ninguem'])[:60] + ['ninguem']) if R.random() < 0.8 else (E['gente'][R.choice(aqui)]['nome'] if aqui else 'Fulano')
    if T.startswith(('CHAVE', 'TÉCNICA', 'TECNICA', 'HABILIDADE')): return R.choice(list(TH.HABILIDADES))
    if T.startswith(('FEITICO', 'FEITIÇO')): return R.choice(list(TMA.FEITICOS))
    if T.startswith('MID'): return R.choice(list((E['mundo'].get('missoes') or {'m0001': 0}).keys())[-12:])
    if T.startswith('XID'): return R.choice(list((E['mundo'].get('caixa') or {'cx0001': 0}).keys())[-6:] or ['cx0001'])
    if T.startswith('FID'): return R.choice(list((E['mundo'].get('frentes') or {'f01': 0}).keys()))
    if T.startswith('LETRA'): return R.choice('aabbcd')
    if T.startswith('CATEGORIA'): return R.choice(['Comum', 'Incomum', 'Rara', 'Épica', 'banana'])
    if T.startswith(('ESPECIE', 'ESPÉCIE')): return R.choice(['corça', 'lobo', 'javali', 'urso', 'goblin', 'dragão'])
    if T.startswith('ATRIBUTO'): return R.choice(['Vigor', 'Força', 'Agilidade', 'Percepção', 'Sorte', 'Fogão'])
    return R.choice([tok.lower(), '1', 'nada'])


FIXAS = ['ato.py comer', 'ato.py comer carga', 'ato.py dormir N', 'ato.py dormir 3', 'ato.py descansar N', 'ato.py esperar N', 'ato.py trabalhar N', 'ato.py treinar N', 'ato.py treinar 2', 'ato.py vestir ITEM', 'ato.py tirar ITEM', 'ato.py duelo', 'ato.py duelo NOME',
         'ato.py duelo NOME aposta=10', 'caca.py sair', 'caca.py sair alvo=ESPECIE blocos=2', 'caca.py coletar BEM blocos=2', 'caca.py atacar', 'caca.py deixar', 'caca.py fugir', 'caca.py segue', 'caca.py volta', 'caca.py contrata QUEM dias=N', 'missoes.py ver', 'missoes.py toma MID',
         'missoes.py entrega MID', 'missoes.py larga MID', 'caixa.py ver', 'caixa.py responde XID LETRA', 'caixa.py pergunta XID', 'mercado.py comprar BEM N', 'mercado.py vender BEM N', 'mercado.py vender tudo', 'mercado.py comprar ITEM', 'mercado.py vender ITEM', 'mercado.py preco BEM N',
         'oficio.py pede espada Comum', 'oficio.py forjar adaga Comum', 'oficio.py consertar ITEM', 'oficio.py consertar ITEM pago', 'oficio.py jornal N', 'oficio.py batiza ITEM "O Teste"', 'oficio.py entrega', 'alquimia.py pede cura Comum', 'alquimia.py fazer cura Comum', 'alquimia.py beber cura',
         'alquimia.py oleo brasa', 'encanto.py pede amuleto Comum', 'encanto.py gravar ITEM FEITICO', 'magia_mundo.py ver', 'magia_mundo.py improviso', 'magia_mundo.py estudar FEITICO com=QUEM', 'magia_mundo.py lancar FEITICO QUEM', 'magia_mundo.py lancar FEITICO', 'magia_mundo.py jornal N',
         'habilidade.py ver', 'habilidade.py ensina QUEM CHAVE', 'habilidade.py treinar CHAVE N', 'habilidade.py mao quem=QUEM', 'habilidade.py arvore', 'dons.py ver', 'dons.py titulo NOME', 'nivel.py ver', 'nivel.py poe ATRIBUTO', 'nivel.py par forja=Vigor', 'fio.py ver', 'fio.py segue', 'porta.py ver',
         'porta.py faz', 'porta.py faz calma', 'porta.py feira', 'viagem.py ir DESTINO', 'viagem.py segue', 'viagem.py fugir', 'viagem.py lutar', 'viagem.py paga', 'viagem.py conversar', 'masmorra.py ver', 'masmorra.py entrar', 'masmorra.py segue', 'masmorra.py sair', 'masmorra.py lutar',
         'masmorra.py recuar', 'masmorra.py descansar', 'masmorra.py procurar', 'masmorra.py abrir', 'manha.py ver', 'manha.py furtar QUEM', 'manha.py furtar', 'manha.py treinar N', 'gente.py ver QUEM', 'gente.py dar QUEM ITEM', 'gente.py ver', 'fala.py QUEM pede desconto', 'fala.py ver', 'contrato.py ver',
         'frentes.py investigar FID', 'classe.py ver', 'caminho.py ver', 'caminho.py aceita', 'evolui.py ver', 'ensino.py ver', 'ensino.py aula QUEM', 'nome_lamina.py', 'noticias.py ver', 'bichos.py ameaca ESPECIE', 'turno.py abre', 'turno.py responde "10a"', 'turno.py responde "11a"', 'turno.py responde "12b"',
         'talento.py ver', 'ceu.py ver', 'sombra.py ver', 'catalogo.py ver', 'veio.py ver', 'unica.py ver', 'rivais.py ver', 'mapa.py', 'teste.py Agilidade 20 "pular o muro"', 'cozinha.py ver', 'bancada.py ver', 'encomendas.py ver', 'dragoes.py ver', 'historia.py ver', 'regiao.py ver']


def parte(s):
    """a frase em argumentos, com as aspas"""
    return [a or b or c for a, b, c in re.findall(r'"([^"]*)"|\'([^\']*)\'|(\S+)', s)]


def tira(s):
    """'`python3 x.py A B [C] ...`' -> os argumentos, com o opcional às vezes fora; None se não é ordem"""
    s = re.sub(r'^python3 ', '', s.strip()); m = re.match(r'([a-z_0-9]+\.py)\b', s)
    if not m or not os.path.exists(m.group(1)) or m.group(1).startswith(('provas', 'gera', 'etapa', 'estresse')): return None
    s = re.sub(r'\[([^\[\]]*)\]', lambda m: m.group(1) if R.random() < 0.5 else '', s); s = s.replace('...', '').replace('…', '')
    return s


def ordem(E, tela):
    sug = [x for x in re.findall(r'`([^`]+)`', tela) if re.match(r'(python3 )?[a-z_0-9]+\.py\b', x)]
    if sug and R.random() < 0.65:
        # as menos usadas primeiro, para a tela inteira ter a vez
        R.shuffle(sug); s = min(sug, key=lambda x: USADOS[re.sub(r'\d+', '#', x)]); USADOS[re.sub(r'\d+', '#', s)] += 1; da_tela = True
    else: s = R.choice(FIXAS); da_tela = False
    s2 = tira(s)
    if not s2: return None
    inteira = da_tela and not re.search(r'[A-ZÁÉÍÓÚÇÃÕ]{2,}|\bN\b|\||\.\.\.|\[', s)
    args = [troca(E, a, None) if re.fullmatch(r'\[?[A-ZÁÉÍÓÚÇÃÕ|]{2,}\]?|N', a) else (a.split('=')[0] + '=' + troca(E, a.split('=')[1], None) if re.fullmatch(r'[a-zç]+=[A-ZÁÉÍÓÚÇÃÕ|]+', a) else a) for a in parte(s2)]
    args = [R.choice(a.split('|')) if '|' in a and '=' not in a else a for a in args]
    return args, inteira, s


def na_luta(E, tela):
    L = estado.luta_aberta(E) or {}; arq = L.get('arq') if isinstance(L, dict) else L
    m = re.search(r'ato\.py luta roda (\S+\.json)', tela); arq = arq or (m.group(1) if m else None)
    if not arq: return None
    pid = estado.eu(E); nome = E['gente'][pid]['nome']; ops = [x for x in re.findall(r'^\s*`([^`]+)`', tela, re.M) if '.py' not in x]
    if ops and R.random() < 0.85: o = R.choice(ops); dito = True
    else: o = R.choice(['atacar', 'guardar', 'recuar', 'avancar', 'folego', 'beber cura', 'fugir', 'render', 'atirar fogo em ninguém', 'lancar seta', 'fazer mortal triplo', 'segurar', 'usar pedra de seta']); dito = False
    return ['ato.py', 'luta', 'roda', arq, f'{nome}: {o}'], dito and not re.search(r'[A-ZÁÉÍÓÚÇÃÕ]{2,}', o), o


def main():
    if OP.get('codigos'): cod = OP['codigos']
    else:
        c1 = R.choice('abcdef'); c2 = R.choice('abcdefghijk'); c4 = R.choice('abc'); c3 = R.choice('abcdefghijklmnopq'); cod = f'1{c1}.2{c2}.3{c3}.4{c4}' + (f'.5{R.choice([x for x in "abcdefghijklmnopq" if x != c3])}' if c1 == 'a' else '') + f'.6{R.choice("abcd")}'
    print('códigos', cod, flush=True); rc, t = roda(['turno.py', 'responde', cod], 0)
    if rc: print('os códigos não couberam:', t[-300:]); return 2
    rc, t = roda(['cria.py', 'nasce', 'nome=Teste'], 1)
    if rc: print('não nasceu:', t[-400:]); return 2
    rc, tela = roda(['turno.py', 'abre'], 2); E = carrega(); P0 = prata(E); ultima = tela; mortos = 0
    for i in range(3, N + 3):
        if time.time() - T0 > SEG: print('tempo'); break
        E = carrega(); pid = estado.eu(E)
        if not pid or E['gente'][pid]['estado'] != 'vivo': print(f'passo {i}: morreu ({E["gente"].get(pid, {}).get("estado")})'); break
        if estado.luta_aberta(E): o = na_luta(E, ultima)
        else:
            corpo = E['gente'][pid].get('corpo') or {}; o = None
            if R.random() < 0.5:
                if corpo.get('fome', 0) >= 5: o = (['ato.py', 'comer'], False, 'comer')
                elif corpo.get('sono', 0) >= 6: o = (['ato.py', 'dormir', '3'], False, 'dormir')
            o = o or ordem(E, ultima + '\n' + tela if R.random() < 0.6 else tela)
        if not o:
            if estado.luta_aberta(E): rc, ultima = roda(['ato.py', 'luta', 'ver'], i)
            continue
        args, inteira, dito = o; args = [a for a in args if a != '']; rc, txt = roda(args, i); CONTA['ordens'] += 1; CONTA['aceitas' if rc == 0 else 'recusadas'] += 1
        LOG.write(f"\n$ [{i}] {' '.join(args)}  (rc {rc})\n{txt[:6000]}"); LOG.flush()
        if 'Traceback (most recent' in txt or rc in (98, 99) or rc < 0: acha('QUEBROU' if rc >= 0 else 'DEMOROU', args, txt, i)
        elif inteira and rc != 0: CONTA['sugerida e recusada'] += 1; acha('SUGERIU E RECUSOU', args, txt, i)
        if rc == 0:
            try: E2 = carrega()
            except BaseException as e: acha('NÃO ABRE', args, repr(e), i); break
            err = estado.valida(E2)
            if err: acha('ESTADO', args, '; '.join(err[:3]), i); break
            if prata(E2) != P0: acha('PRATA', args, f'a prata do mundo era {P0} e ficou {prata(E2)}\n' + txt[-400:], i); P0 = prata(E2)
            ultima = txt
            if i % 6 == 0 or args[0] == 'turno.py': rc, tela = roda(['turno.py', 'abre'], i); 'Traceback' in tela and acha('QUEBROU', ['turno.py', 'abre'], tela, i)
    print(f"FIM semente {SEM}: {dict(CONTA)} · achados {len(ACHADOS)} · {int(time.time() - T0)}s · Dia {carrega()['relogio']['dia']}"); return 0


sys.exit(main())
