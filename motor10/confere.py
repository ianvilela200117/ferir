#!/usr/bin/env python3
"""confere.py — MOTOR 10 (o conserto 3): CONFERE E CONSERTA O SAVE a partir do registro de eventos (eventos.jsonl).

  python3 confere.py              só lê: diz se cada arquivo do save abre, se o registro está inteiro, e se o save bate com o registro
  python3 confere.py conserta     conserta o que achar: corta a última linha cortada do registro (e do livro dos dados), e REFAZ do registro o arquivo que
                                  quebrou ou sumiu (relogio, lugares, gente, itens, mundo). Antes de mexer, guarda uma cópia do que havia em `quebrados/N/`.

SE A ÚLTIMA LINHA DO REGISTRO VEIO CORTADA, o evento dela se perdeu: o save volta ao fim do último evento inteiro, e o Mestre refaz o último comando.
O QUE O REGISTRO REFAZ: o relógio, os lugares, a gente, os itens e o mundo saem iguais ao que os eventos dizem. O que não passa por evento não volta: a hora em que
cada pessoa entrou em cena por último (o motor refaz sozinho) e o caderno do turno (turno.json: as perguntas abertas voltam do RETOMAR.md; os dados e as notas do
turno em curso se perdem, mas os dados já estão no dados.jsonl). O comando diz o que refez e o que ficou de fora. Depois de consertar, o Mestre conta ao jogador.
Este comando não serve para voltar o save e rolar de novo (REGRAS 53.2).
"""
import json, os, re, shutil, sys
import estado

JSONS = ('relogio', 'lugares', 'gente', 'itens', 'turno', 'mundo')
REFAZ = ('relogio', 'lugares', 'gente', 'itens', 'mundo')          # o que sai do registro de eventos


def _abre(arq):
    """(o que leu ou None, o defeito em português ou None)"""
    if not os.path.exists(arq): return None, 'falta'
    try: return json.load(open(arq, encoding='utf-8')), None
    except (ValueError, UnicodeDecodeError) as x: return None, f'quebrado ({str(x)[:60]})'
    except OSError as x: return None, f'não abre ({x.strerror or x})'


def _linhas(arq):
    """as linhas de um .jsonl: (as boas, a última veio cortada?, o número da primeira linha quebrada no meio ou None)"""
    if not os.path.exists(arq): return [], False, None
    cru = open(arq, 'rb').read(); txt = cru.decode('utf-8', 'replace'); linhas = txt.split('\n'); sem_fim = bool(linhas[-1]); linhas = linhas if sem_fim else linhas[:-1]
    boas = []; cortada = False
    for i, l in enumerate(linhas):
        if not l.strip(): continue
        try: boas.append(json.loads(l))
        except ValueError:
            if i == len(linhas) - 1: cortada = True; break
            return boas, False, i + 1
    return boas, cortada or (sem_fim and not cortada and False), None


def refaz(evs, semente=1):
    """o save que os eventos dizem: parte do mundo vazio e aplica cada efeito de cada evento, na ordem. Devolve (E, os efeitos que não entraram)"""
    E = estado.novo(semente); fora = []
    def registra():
        for f in (lambda: __import__('tempero').registra(E), lambda: __import__('evolui').registra(E), lambda: estado.da_etapa_registra(E)):
            try: f()
            except Exception: pass
    for e in evs:
        estado._TIPO[0] = e['tipo']; E['relogio'].update(dia=e['dia'], bloco=e['bloco'], eventos=e['id'])
        for ef in e.get('efeitos') or []:
            for vez in (1, 2):
                try: x = estado._um(E, ef)
                except Exception as ex: x = f'{type(ex).__name__}: {ex}'
                if not x: break
                if vez == 1: registra()                      # o que o mundo inventou (um feitiço, um efeito, uma liga) entra no catálogo e o efeito tenta de novo
                elif len(ef) == 5 and ef[0] == 'item' and ef[2:4] == ['efeito', 'junta'] and ef[1] in E['itens']['itens']: E['itens']['itens'][ef[1]].setdefault('efeitos', []).append(ef[4])      # o efeito de uma regra antiga, que a regra de hoje já não deixa pôr: o registro diz que entrou, e entra
                else: fora.append((e['id'], str(x)[:140]))
    return E, fora


def _difere(a, b, caminho='', out=None, teto=400):
    out = [] if out is None else out
    if a == b or len(out) >= teto: return out
    if isinstance(a, dict) and isinstance(b, dict):
        for c in sorted(set(a) | set(b), key=str): _difere(a.get(c), b.get(c), f'{caminho}/{c}', out, teto)
    else: out.append(caminho)
    return out


SEM_EVENTO = re.compile(r'^/[^/]+/marca/cena$')           # o que o motor muda sem evento (e refaz sozinho): a hora em que a pessoa entrou em cena por último


def _semente(p, evs):
    r, _ = _abre(os.path.join(p, 'relogio.json'))
    if isinstance(r, dict) and isinstance(r.get('semente'), int): return r['semente'], True
    m, _ = _abre(os.path.join(p, 'mundo.json')); s = ((m or {}).get('meta') or {}).get('semente') if isinstance(m, dict) else None
    return (s, True) if isinstance(s, int) else (1, False)


def _turno_do_retomar(p, E):
    """o caderno do turno refeito: o número vem do RETOMAR.md (ou da pasta turnos/), e as perguntas abertas, da lista dele"""
    n = 0; perguntas = []; arq = os.path.join(p, 'RETOMAR.md')
    if os.path.exists(arq):
        txt = open(arq, encoding='utf-8', errors='replace').read(); m = re.search(r'depois do turno (\d+)', txt); n = int(m.group(1)) if m else 0
        bloco = txt.split('## PERGUNTAS ABERTAS', 1)[1].split('\n## ', 1)[0] if '## PERGUNTAS ABERTAS' in txt else ''
        for l in bloco.splitlines():
            m = re.match(r'(\d+)\. (.*?)  \*\*a\)\*\* (.*)$', l)
            if not m: continue
            ops = {}; resto = '**a)** ' + m.group(3)
            for k, v in re.findall(r'\*\*([a-z])\)\*\* (.*?)(?= · \*\*[a-z]\)\*\* |$)', resto): ops[k] = v
            q = dict(n=int(m.group(1)), texto=m.group(2), opcoes=ops); c = re.match(r'\[(cx\d+)\]', q['texto'])
            if c: q['caixa'] = c.group(1)
            perguntas.append(q)
    if os.path.isdir(os.path.join(p, 'turnos')): n = max([n] + [int(x[6:10]) for x in os.listdir(os.path.join(p, 'turnos')) if re.match(r'turno_\d{4}\.md$', x)])
    return dict(n=n + 1, aberto=dict(dia=E['relogio']['dia'], bloco=E['relogio']['bloco']), evento0=E['relogio']['eventos'], dados=[], lutas=[], perguntas=perguntas, respondidas=[], notas=['o caderno do turno foi refeito pelo `confere.py conserta`: as perguntas vieram do RETOMAR.md; confira-as com o jogador'])


def confere(conserta=False):
    p = estado.pasta(); L = []; ruim = 0; feito = []
    if not os.path.isdir(p): print(f'não há save em {p}.'); return 1
    estado.trava(p)
    copia = [None]
    def guarda(nome):
        """antes de mexer num arquivo, a cópia do que havia"""
        if copia[0] is None:
            k = 1
            while os.path.exists(os.path.join(p, 'quebrados', str(k))): k += 1
            copia[0] = os.path.join(p, 'quebrados', str(k)); os.makedirs(copia[0])
        if os.path.exists(os.path.join(p, nome)): shutil.copy2(os.path.join(p, nome), os.path.join(copia[0], nome))
    def corta(nome, bons):
        guarda(nome); tmp = os.path.join(p, nome + '.tmp')
        with open(tmp, 'w', encoding='utf-8') as f:
            for x in bons: f.write(json.dumps(x, ensure_ascii=False) + '\n')
        os.replace(tmp, os.path.join(p, nome))
    # 1. o registro de eventos
    evs, cortada, meio = _linhas(os.path.join(p, 'eventos.jsonl'))
    if meio: print(f'O REGISTRO DE EVENTOS ESTÁ QUEBRADO NO MEIO (linha {meio}). Isto o comando não conserta sozinho: o que vem depois dela não é de confiança. Recupere o eventos.jsonl da última cópia boa (o git) e rode de novo. Nada mudou.'); return 1
    if not evs: print('não há registro de eventos (eventos.jsonl) neste save: não há de onde conferir nem refazer. Nada mudou.'); return 1
    cru = open(os.path.join(p, 'eventos.jsonl'), 'rb').read(); sem_fim = not cru.endswith(b'\n')
    if cortada or sem_fim:
        ruim += 1; L.append('RUIM  eventos.jsonl: a última linha veio cortada (um comando morreu no meio da escrita)' if cortada else 'RUIM  eventos.jsonl: falta a quebra de linha no fim (o próximo evento grudaria no último)')
        if conserta: corta('eventos.jsonl', evs); feito.append(f"o registro de eventos foi cortado na última linha inteira (o evento #{evs[-1]['id']})")
    else: L.append(f"certo eventos.jsonl: {len(evs)} eventos, do #{evs[0]['id']} ao #{evs[-1]['id']}, a última linha inteira")
    ids = [e.get('id') for e in evs]
    if any(not isinstance(a, int) or not isinstance(b, int) or b <= a for a, b in zip(ids, ids[1:])): ruim += 1; L.append('RUIM  eventos.jsonl: os números dos eventos não estão em ordem crescente (isto o comando não conserta)')
    # 2. cada arquivo do save
    tem = {}
    for k in JSONS:
        d, defeito = _abre(os.path.join(p, k + '.json'))
        if defeito == 'falta' and k == 'mundo' and not any(ef[:1] == ['mundo'] for e in evs[:2000] for ef in e.get('efeitos') or []): L.append('certo mundo.json: não há (save de antes da etapa final)'); continue
        if defeito: ruim += 1; L.append(f'RUIM  {k}.json: {defeito}')
        else: tem[k] = d; L.append(f'certo {k}.json: abre')
    # 3. o save contra o registro
    sem, achou = _semente(p, evs); R, fora = refaz(evs, sem); precisa = [k for k in REFAZ if k not in tem and (k != 'mundo' or R['mundo'])]
    if fora: L.append(f"aviso {estado.tantos(len(fora), 'efeito')} do registro não entraram ao refazer (o primeiro: evento #{fora[0][0]}: {fora[0][1]})")
    torto = False
    for k in REFAZ:
        if k not in tem: continue
        if k == 'relogio':
            if tem[k].get('eventos') != evs[-1]['id']:
                ruim += 1; d = (tem[k].get('eventos') or 0) - evs[-1]['id']
                L.append(f"RUIM  relogio.json diz {tem[k].get('eventos')} eventos e o registro acaba no #{evs[-1]['id']}: " + (f'o save está {d} à frente do registro (o evento cortado)' if d > 0 else f'o registro está {-d} à frente do save (um comando morreu depois de escrever o registro)'))
                torto = True
            continue
        dif = [x for x in _difere(R[k], tem[k]) if not SEM_EVENTO.match(x)]
        if dif: torto = True
        if dif: ruim += 1; L.append(f"RUIM  {k}.json não bate com o registro em {len(dif)}{'+' if len(dif) >= 400 else ''} {'ponto' if len(dif) == 1 else 'pontos'} (os primeiros: {', '.join(dif[:4])})")
        else: L.append(f'certo {k}.json bate com o registro')
    if torto: precisa = [k for k in REFAZ if k != 'mundo' or R['mundo']]      # o save e o registro não contam a mesma história: vale o registro (o único histórico), e o save inteiro sai dele
    if conserta and precisa:
        for k in precisa:
            guarda(k + '.json'); dado = R[k]
            if k == 'gente' and k in tem:                      # o que não passa por evento e o arquivo velho ainda tem
                for pid, q in dado.items():
                    c = ((tem[k].get(pid) or {}).get('marca') or {}).get('cena') if isinstance(tem[k].get(pid), dict) else None
                    if c is not None and isinstance(q.get('marca'), dict): q['marca']['cena'] = c
            if k == 'relogio': dado = dict(R['relogio'], semente=sem)
            tmp = os.path.join(p, k + '.json.tmp'); json.dump(dado, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace(tmp, os.path.join(p, k + '.json'))
        if torto: feito.append(f"o save não batia com o registro: voltou ao fim do evento #{evs[-1]['id']}, o último inteiro. O que o último comando fez depois disso não ficou: REFAÇA O ÚLTIMO COMANDO (o dado que ele rolou, se rolou, está no dados.jsonl e vale)")
        feito.append('refeito do registro de eventos: ' + ', '.join(k + '.json' for k in precisa) + ('' if achou or 'relogio' not in precisa else ' (a semente do mundo não estava em lugar nenhum: ficou 1; se era outra, ponha-a no relogio.json)'))
    if conserta and 'turno' not in tem:
        guarda('turno.json'); Et = dict(relogio=dict(R['relogio'])); t = _turno_do_retomar(p, Et)
        json.dump(t, open(os.path.join(p, 'turno.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        feito.append(f"o caderno do turno (turno.json) foi refeito: turno {t['n']}, com {estado.tantos(len(t['perguntas']), 'pergunta aberta', 'perguntas abertas')} tirada{'s' if len(t['perguntas']) != 1 else ''} do RETOMAR.md. Os dados e as notas do turno que estava em curso se perderam (os dados já rolados estão no dados.jsonl)")
    # 4. os livros novos e os restos
    for nome in ('dados.jsonl',):
        bons, cort, meio = _linhas(os.path.join(p, nome))
        if cort or meio:
            ruim += 1; L.append(f'RUIM  {nome}: ' + ('a última linha veio cortada' if cort else f'quebrado na linha {meio}'))
            if conserta and cort: corta(nome, bons); feito.append(f'o {nome} foi cortado na última linha inteira')
        elif os.path.exists(os.path.join(p, nome)): L.append(f'certo {nome}: {len(bons)} linhas')
    if os.path.exists(os.path.join(p, 'combinados.json')):
        d, defeito = _abre(os.path.join(p, 'combinados.json'))
        if defeito: ruim += 1; L.append(f'RUIM  combinados.json: {defeito} (não sai do registro: recupere da última cópia boa, o git)')
        else: L.append('certo combinados.json: abre')
    restos = [f for f in os.listdir(p) if f.endswith('.tmp')]
    if restos:
        L.append('aviso restos de uma gravação interrompida: ' + ', '.join(restos))
        if conserta:
            for f in restos: guarda(f); os.remove(os.path.join(p, f))
            feito.append('os restos (.tmp) foram tirados')
    print('\n'.join(L))
    if not ruim: print('\nO SAVE ESTÁ INTEIRO.'); return 0
    if not conserta: print(f"\nHÁ {estado.tantos(ruim, 'DEFEITO')}. Para consertar: `python3 confere.py conserta` (antes de mexer, ele guarda uma cópia em quebrados/)."); return 1
    print('\nCONSERTADO:\n- ' + '\n- '.join(feito or ['nada que este comando saiba consertar']))
    if copia[0]: print(f'A cópia do que havia antes ficou em {os.path.relpath(copia[0], p)}/ (dentro do save).')
    E = estado.carrega(); P = estado.valida(E)
    print('Depois do conserto, o estado está inteiro.' if not P else 'Depois do conserto, o estado ainda tem problema:\n  ' + '\n  '.join(P))
    print('Rode `python3 confere.py` de novo para conferir, e `python3 turno.py abre` para ver a MESA. Conte ao jogador o que foi consertado.')
    return 0 if feito and not P else 1


if __name__ == '__main__':
    a = sys.argv[1:]
    if a not in ([], ['conserta']): print(__doc__); sys.exit()
    sys.exit(confere(conserta=a == ['conserta']))
