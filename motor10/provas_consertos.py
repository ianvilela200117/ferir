#!/usr/bin/env python3
"""provas_consertos.py — MOTOR 10: as provas dos CONSERTOS (a revisão de fora, nota 5,5). Cada prova joga os comandos de verdade num mundo de rascunho.

  python3 provas_consertos.py            todas
  python3 provas_consertos.py c1         só as do conserto 1 (c2, c3...)

C1 PRAZOS E COMBINADOS: o combinado entra, sai em todo RETOMAR e só sai com a palavra do jogador; o prazo que vence em até 3 dias sem pergunta RECUSA o fecha, e a
   pergunta com a chave o solta; o segundo `fecha` repete os fatos do primeiro; cada turno fica guardado em turnos/; a MESA diz toda peça em uso (12 de 12); a
   pergunta tem o mesmo número na MESA, no RETOMAR e no save.
C2 O DADO E A JUSTIÇA: a mesma tentativa não se rola duas vezes no mesmo bloco; 30 testes seguidos com o relógio parado treinam o atributo uma vez só; o livro dos
   dados (dados.jsonl) guarda cada dado e cada resposta, e o fecha não o apaga; a mão do Mestre na prata sai no RETOMAR com a marca DO MESTRE e a quantia; o save
   voltado para rolar de novo fica marcado.
C3 PROTEGER O SAVE: o arquivo quebrado e o que falta recusam em português (sem erro de Python); o `confere.py conserta` refaz do registro o arquivo igual ao que
   era, guarda a cópia do quebrado, devolve o caderno do turno com as perguntas do RETOMAR e corta a última linha cortada; com o save ocupado o segundo comando
   recusa; cinco comandos ao mesmo tempo entram um de cada vez.
C4 O GASTO E A TELA: a MESA curta cabe em 8 KB (com doze peças em uso também) e traz a ficha, as perguntas e só o que mudou; `abre parte` e `abre inteira` trazem
   o resto; o RETOMAR diz a prata do turno (a cama e a comida) e a conta fecha; no terceiro dia a MESA manda parar; a cola do GUIA cabe em 8 KB e o `guia.py`
   acha o capítulo; o COMO_JOGAR cabe numa tela.
"""
import json, os, re, shutil, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))


class Mesa:
    """um mundo de rascunho numa pasta, com personagem; `da` roda um comando de verdade e devolve (rc, o que disse)"""
    def __init__(s):
        import estado
        from provas_acertos import mundo, quieto
        s.d = tempfile.mkdtemp(prefix='m10_cons_'); os.environ['MOTOR10_MUNDO'] = s.d
        E, s.pid = mundo(); quieto(estado.grava, E)
        for x in ('lutas', 'saidas'): os.makedirs(os.path.join(s.d, x), exist_ok=True)
    def da(s, *cmd, env=None):
        r = subprocess.run([sys.executable, os.path.join(AQUI, cmd[0])] + [str(x) for x in cmd[1:]], cwd=AQUI, capture_output=True, text=True, env=dict(os.environ, MOTOR10_MUNDO=s.d, **(env or {})))
        return r.returncode, (r.stdout + r.stderr).strip()
    def le(s, nome): return open(os.path.join(s.d, nome), encoding='utf-8').read()
    def js(s, nome): return json.loads(s.le(nome + '.json'))
    def E(s):
        import estado; return estado.carrega()
    def poe(s, f):
        """mexe no estado à mão (a prova arma a cena) e grava"""
        import estado
        from provas_acertos import quieto
        E = estado.carrega(); f(E); quieto(estado.grava, E)
    def fim(s): shutil.rmtree(s.d, ignore_errors=True)


def _fim(nome, R):
    ruins = [k for k, v in R.items() if not v]
    return nome, ('tudo certo (' + str(len(R)) + ' conferências)' if not ruins else 'FALHOU: ' + ' · '.join(ruins)), not ruins


def c1():
    m = Mesa(); R = {}
    try:
        hoje = m.js('relogio')['dia']
        m.da('turno.py', 'pergunta', 'Aonde ir?', 'a=lá', 'b=cá'); m.da('turno.py', 'pergunta', 'E depois?', 'a=lá', 'b=cá')
        rc, t = m.da('combinados.py', 'novo', 'favor', 'Fulana deve um favor'); R['o combinado entra'] = rc == 0 and 'combinado 1' in t
        rc, t = m.da('combinados.py', 'novo', 'promessa', 'entregar a faca', 'ate', hoje + 2); R['o combinado com dia entra'] = rc == 0
        rc, t = m.da('combinados.py', 'novo', 'jura', 'x'); R['o tipo que não existe é recusado em português'] = rc != 0 and 'Traceback' not in t and 'não existe' in t
        m.da('ato.py', 'esperar', '1')
        rc, t = m.da('turno.py', 'fecha', 'esperou'); R['o prazo sem pergunta recusa o fecha'] = rc != 0 and '[c2]' in t and 'NÃO FECHA' in t
        rc, t = m.da('turno.py', 'pergunta', '[c2] A faca vence. Entrega?', 'a=sim', 'b=não'); n = int(re.search(r'pergunta (\d+)', t).group(1))
        mesa = m.da('turno.py', 'abre')[1]; R['a MESA mostra o número da pergunta'] = f'\n{n}. [c2]' in mesa
        rc, t = m.da('turno.py', 'fecha', 'esperou um bloco'); R['com a pergunta, fecha'] = rc == 0
        ret = m.le('RETOMAR.md'); save = {q['n']: q['texto'] for q in m.js('turno')['perguntas']}
        R['o número é o mesmo no RETOMAR e no save'] = f'\n{n}. [c2]' in ret and save.get(n, '').startswith('[c2]') and f'\n{n}. [c2]' in m.le('MESA.md')
        R['o RETOMAR tem as duas listas'] = '## COMBINADOS VIVOS' in ret and 'Fulana deve um favor' in ret and '## PRAZOS DOS PRÓXIMOS 7 DIAS' in ret and '[c2]' in ret.split('## PRAZOS')[1].split('## PERG')[0]
        R['o turno ficou guardado'] = os.path.exists(os.path.join(m.d, 'turnos', 'turno_0001.md'))
        fatos1 = [x for x in ret.split('**Os fatos do turno**')[1].split('\n\n')[0].splitlines()[1:]]
        # a resposta: o prazo fica visto e não trava de novo; o número respondido não muda os outros
        antes = sorted(save); m.da('turno.py', 'responde', f'{n}a'); R['responder uma não muda o número das outras'] = sorted(q['n'] for q in m.js('turno')['perguntas']) == [k for k in antes if k != n]
        rc, t = m.da('turno.py', 'fecha', 'só conversa', 'parado'); ret2 = m.le('RETOMAR.md')
        R['respondida, o prazo não trava mais'] = rc == 0 and 'já respondido por você' in ret2
        R['o segundo fecha repete os fatos do primeiro'] = bool(fatos1) and all(x in ret2 for x in fatos1) and 'esperou um bloco' in ret2
        rc, t = m.da('turno.py', 'fecha', 'mais conversa', 'parado'); ret3 = m.le('RETOMAR.md')
        R['e o terceiro também'] = rc == 0 and all(x in ret3 for x in fatos1) and 'esperou um bloco' in ret3
        R['o combinado segue em todo RETOMAR'] = 'Fulana deve um favor' in ret2 and 'Fulana deve um favor' in ret3
        rc, t = m.da('combinados.py', 'sai', '1', ''); R['sem a palavra do jogador o combinado não sai'] = rc != 0
        rc, t = m.da('combinados.py', 'sai', '1', 'pode tirar'); m.da('turno.py', 'fecha', 'tirou', 'parado'); R['com ela, sai'] = rc == 0 and 'Fulana deve um favor' not in m.le('RETOMAR.md')
        R['e fica guardado no arquivo'] = any(c.get('fim') for c in m.js('combinados')['L'])
        R['os turnos guardados não se escrevem por cima'] = sorted(os.listdir(os.path.join(m.d, 'turnos'))) == [f'turno_{k:04d}.md' for k in range(1, 5)] and 'esperou um bloco' in m.le('turnos/turno_0001.md')
        # doze peças em uso: a MESA diz as doze
        def veste(E):
            from provas_acertos import item
            import estado
            for k in range(14):
                estado.aplica(E, 'gera', [['item', 'nasce', item('amuleto', 0, dono=m.pid, feito_por=m.pid, nome=f'Pingente {k}')]], texto='obra da prova')
                iid = f"i{E['itens']['seq']:04d}"
                if k < 12: E['itens']['itens'][iid]['uso'] = 'pescoco'
        m.poe(veste); linha = next(x for x in m.da('turno.py', 'abre', 'tudo')[1].splitlines() if x.startswith('Peças'))
        R['a MESA diz as doze peças em uso'] = linha.count('EM USO') >= 12 and all(f'Pingente {k} ' in linha or f'Pingente {k}(' in linha or f'Pingente {k}' in linha for k in range(12))
    finally: m.fim()
    return _fim('C1 PRAZOS E COMBINADOS', R)


def c2():
    m = Mesa(); R = {}
    try:
        livro = lambda: [json.loads(x) for x in m.le('dados.jsonl').splitlines()] if os.path.exists(os.path.join(m.d, 'dados.jsonl')) else []
        at = lambda: m.js('gente')[m.pid]; treino = lambda: json.dumps(at().get('treino_at'), sort_keys=True)
        t0 = treino(); rc, t = m.da('teste.py', 'arrombar a porta', 'Força', 'contra=26'); R['o teste rola'] = rc == 0 and ('PASSA' in t or 'FALHA' in t)
        t1 = treino(); R['o primeiro teste treina'] = t1 != t0
        rc, t = m.da('teste.py', 'arrombar a porta', 'Força', 'contra=26'); R['a mesma tentativa no mesmo bloco é recusada'] = rc != 0 and 'já foi rolada' in t and 'Traceback' not in t
        rc, t = m.da('teste.py', 'Arrombar  a PORTA', 'Força', 'contra=20'); R['nem com outra grafia ou outro número'] = rc != 0
        for k in range(30): m.da('teste.py', f'empurrar a pedra {k}', 'Força', 'contra=26')
        R['30 testes seguidos com o relógio parado não treinam mais'] = treino() == t1
        R['e o aviso diz que não treinou'] = 'já treinou neste bloco' in m.da('teste.py', 'mais uma', 'Força', 'contra=26')[1]
        m.da('turno.py', 'pergunta', 'Aonde?', 'a=lá', 'b=cá'); m.da('turno.py', 'pergunta', 'E depois?', 'a=lá', 'b=cá')
        rc, t = m.da('turno.py', 'fecha', 'só testes', 'parado')
        rc, t = m.da('teste.py', 'arrombar a porta', 'Força', 'contra=26'); R['fechar com o relógio parado não libera a repetição'] = rc != 0
        m.da('ato.py', 'esperar', '1'); rc, t = m.da('teste.py', 'arrombar a porta', 'Força', 'contra=26'); R['andando o relógio, vale de novo'] = rc == 0
        L = livro(); R['o livro guarda cada dado'] = sum(1 for x in L if x['tipo'] == 'dado') == 33 and all('total' in x and 'dados' in x for x in L if x['tipo'] == 'dado')
        n = m.js('turno')['perguntas'][0]['n']; m.da('turno.py', 'responde', f'{n}a'); R['e cada resposta do jogador'] = any(x['tipo'] == 'resposta' and x['cod'] == 'a' for x in livro())
        m.da('turno.py', 'pergunta', 'Outra?', 'a=lá', 'b=cá'); m.da('turno.py', 'fecha', 'andou'); m.da('turno.py', 'fecha', 'de novo', 'parado')
        R['o fecha não apaga o livro'] = len(livro()) == len(L) + 1
        # a mão do Mestre
        prata = at()['moedas']; rc, t = m.da('estado.py', 'mestre', json.dumps([['pessoa', m.pid, 'moedas', 'soma', 50]]), 'achou uma bolsa'); R['a mão do Mestre diz a quantia na hora'] = rc == 0 and 'DO MESTRE' in t and '+50' in t
        m.da('ato.py', 'esperar', '1'); rc, t = m.da('turno.py', 'fecha', 'a bolsa'); ret = m.le('RETOMAR.md')
        R['e sai no RETOMAR com a marca e a quantia'] = rc == 0 and 'DO MESTRE · Dia' in ret and f'+50 (de {prata} para {prata + 50})' in ret and 'achou uma bolsa' in ret
        # o save voltado
        for f in ('relogio', 'turno', 'gente'): shutil.copy(os.path.join(m.d, f + '.json'), os.path.join(m.d, f + '.velho'))
        m.da('ato.py', 'esperar', '1'); m.da('teste.py', 'pular o muro', 'Agilidade', 'contra=26')
        for f in ('relogio', 'turno', 'gente'): shutil.copy(os.path.join(m.d, f + '.velho'), os.path.join(m.d, f + '.json'))
        rc, t = m.da('teste.py', 'pular o muro', 'Agilidade', 'contra=26'); R['o save voltado para rolar de novo fica marcado'] = 'Save não se volta' in t and any(x['tipo'] == 'VOLTOU' for x in livro())
    finally: m.fim()
    return _fim('C2 O DADO E A JUSTIÇA', R)


def c3():
    m = Mesa(); R = {}
    try:
        m.da('turno.py', 'pergunta', 'Aonde ir?', 'a=lá', 'b=cá'); m.da('turno.py', 'pergunta', 'E depois?', 'a=lá', 'b=cá'); m.da('ato.py', 'esperar', '1'); m.da('turno.py', 'fecha', 'esperou')
        rc, t = m.da('confere.py'); R['o save são confere inteiro'] = rc == 0 and 'O SAVE ESTÁ INTEIRO' in t
        bom = {k: m.js(k) for k in ('relogio', 'lugares', 'gente', 'itens', 'mundo')}
        # um arquivo quebrado: a recusa em português, e o conserto devolve o arquivo igual
        arq = os.path.join(m.d, 'gente.json'); cru = open(arq, 'rb').read(); open(arq, 'wb').write(cru[:len(cru) // 3])
        rc, t = m.da('ato.py', 'esperar', '1'); R['o arquivo quebrado recusa em português, sem erro de Python'] = rc != 0 and 'Traceback' not in t and 'gente.json' in t and 'confere.py' in t
        rc, t = m.da('confere.py'); R['o confere acha o defeito'] = rc != 0 and 'RUIM  gente.json' in t
        rc, t = m.da('confere.py', 'conserta'); R['o conserta refaz o arquivo do registro'] = 'refeito do registro de eventos: gente.json' in t and 'Traceback' not in t
        R['e ele sai igual ao que era'] = m.js('gente') == bom['gente'] and m.da('confere.py')[0] == 0
        R['a cópia do quebrado fica guardada'] = os.path.exists(os.path.join(m.d, 'quebrados', '1', 'gente.json'))
        # um arquivo que sumiu
        os.remove(os.path.join(m.d, 'itens.json')); rc, t = m.da('turno.py', 'abre'); R['o arquivo que falta recusa em português'] = rc != 0 and 'Traceback' not in t and 'itens.json' in t
        m.da('confere.py', 'conserta'); R['e volta do registro, igual'] = m.js('itens') == bom['itens']
        # o caderno do turno
        pergs = [(q['n'], q['texto'], q['opcoes']) for q in m.js('turno')['perguntas']]; open(os.path.join(m.d, 'turno.json'), 'w').write('{"n": 2, "perg')
        rc, t = m.da('confere.py', 'conserta'); t2 = m.js('turno'); R['o caderno do turno volta com as perguntas do RETOMAR'] = [(q['n'], q['texto'], q['opcoes']) for q in t2['perguntas']] == pergs and t2['n'] == 2
        # a última linha cortada
        m.da('ato.py', 'esperar', '1'); antes = m.js('relogio')['eventos']; arq = os.path.join(m.d, 'eventos.jsonl'); cru = open(arq, 'rb').read(); open(arq, 'wb').write(cru[:-25])
        rc, t = m.da('confere.py'); R['a última linha cortada é achada'] = rc != 0 and 'a última linha veio cortada' in t
        rc, t = m.da('confere.py', 'conserta'); R['e consertada: o save volta ao último evento inteiro'] = 'REFAÇA O ÚLTIMO COMANDO' in t and m.js('relogio')['eventos'] < antes and m.da('confere.py')[0] == 0
        rc, t = m.da('ato.py', 'esperar', '1'); R['e o jogo segue'] = rc == 0 and m.da('confere.py')[0] == 0
        # a trava
        seg = subprocess.Popen([sys.executable, '-c', 'import estado, time; estado.carrega(); print("peguei", flush=True); time.sleep(5)'], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=m.d), stdout=subprocess.PIPE, text=True)
        seg.stdout.readline(); ev0 = m.js('relogio')['eventos']; rc, t = m.da('ato.py', 'esperar', '1', env=dict(MOTOR10_TRAVA_ESPERA='1'))
        R['com o save ocupado, o segundo comando recusa e nada muda'] = rc != 0 and 'OUTRO COMANDO' in t and m.js('relogio')['eventos'] == ev0
        seg.wait(); rc, t = m.da('ato.py', 'esperar', '1'); R['solto, ele entra'] = rc == 0
        ev0 = m.js('relogio')['eventos']; ps = [subprocess.Popen([sys.executable, os.path.join(AQUI, 'ato.py'), 'esperar', '1'], cwd=AQUI, env=dict(os.environ, MOTOR10_MUNDO=m.d), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(5)]
        for x in ps: x.wait()
        R['cinco comandos ao mesmo tempo entram um de cada vez e o save fica inteiro'] = all(x.returncode == 0 for x in ps) and m.da('confere.py')[0] == 0 and m.js('relogio')['eventos'] > ev0
    finally: m.fim()
    return _fim('C3 PROTEGER O SAVE', R)


def c4():
    m = Mesa(); R = {}
    try:
        kb = lambda x: len(x.encode('utf-8'))
        m.da('turno.py', 'pergunta', 'Aonde ir?', 'a=lá', 'b=cá'); m.da('turno.py', 'pergunta', 'E depois?', 'a=lá', 'b=cá')
        rc, um = m.da('turno.py', 'abre'); R['a primeira MESA curta cabe em 8 KB'] = rc == 0 and kb(um) <= 8000 and 'abre inteira' in um
        m.da('ato.py', 'esperar', '1'); m.da('turno.py', 'fecha', 'o primeiro turno (o do nascimento)')
        prata0 = m.js('gente')[m.pid]['moedas']; m.da('ato.py', 'esperar', '4'); m.da('ato.py', 'comer'); m.da('ato.py', 'dormir', '2'); m.da('mercado.py', 'comprar', 'comida', '2')
        rc, t = m.da('turno.py', 'fecha', 'um dia'); ret = m.le('RETOMAR.md'); prata1 = m.js('gente')[m.pid]['moedas']; curta = m.le('MESA.md'); inteira = m.le('MESA_INTEIRA.md')
        linha = next((x for x in ret.splitlines() if x.startswith('**A prata do turno:**')), '')
        R['o RETOMAR diz a prata do turno, e ela fecha'] = f'começou com {prata0}' in linha and f'acabou com {prata1}' in linha and 'compras −' in linha and prata1 < prata0
        nums = [int(x.replace('−', '-')) for x in re.findall(r' ([+−]\d+)(?: \(| ·)', linha.split('acabou')[0])]; R['a soma das partes dá a diferença'] = sum(nums) == prata1 - prata0
        R['a MESA depois do fecha cabe em 8 KB'] = kb(curta) <= 8000 and kb(inteira) > kb(curta)
        R['a curta tem a ficha, as perguntas e o que mudou'] = all(x in curta for x in ('## Você', '## Perguntas abertas', '1. ', '## O que mudou desde o turno anterior', '## SÓ O MESTRE', f'{prata1} de prata'))
        R['o que mudou aparece (a comida da carga, a prata da loja)'] = 'comida' in curta.split('## O que mudou')[1].split('## SÓ O MESTRE')[0]
        R['e o que não mudou fica só com o nome'] = 'Sem mudança' in curta
        rc, t = m.da('turno.py', 'abre'); R['abrir de novo sem nada novo mostra a mesma MESA'] = t.strip().split('\n', 1)[1] == curta.strip().split('\n', 1)[1]
        rc, t = m.da('turno.py', 'abre', 'parte', 'mercado'); R['`abre parte mercado` traz o mercado inteiro'] = rc == 0 and t.startswith('## O mercado') and 'a loja tem' in t
        rc, t = m.da('turno.py', 'abre', 'parte', 'xyzw'); R['a parte que não existe diz as que há'] = 'As partes:' in t
        rc, t = m.da('turno.py', 'abre', 'inteira'); R['`abre inteira` é a MESA de antes do conserto'] = t.strip() == m.le('MESA_INTEIRA.md').strip()
        # quatro dias num turno: a MESA manda parar e o RETOMAR marca
        def anda(dias):
            alvo = m.js('relogio')['dia'] + dias
            for _ in range(40):
                if m.js('relogio')['dia'] >= alvo: break
                m.da('ato.py', 'esperar', '3'); m.da('ato.py', 'comer'); m.da('ato.py', 'dormir', '2')
        anda(3); t = m.da('turno.py', 'abre')[1]; R['no terceiro dia a MESA manda parar e perguntar'] = 'PARE' in t
        anda(1); m.da('turno.py', 'fecha', 'quatro dias'); R['o turno de mais de 3 dias fica marcado no RETOMAR'] = 'o teto é 3' in m.le('RETOMAR.md')
        # doze peças em uso não se cortam nem na curta
        def veste(E):
            from provas_acertos import item
            import estado
            for k in range(12):
                estado.aplica(E, 'gera', [['item', 'nasce', item('amuleto', 0, dono=m.pid, feito_por=m.pid, nome=f'Pingente {k}')]], texto='obra da prova'); E['itens']['itens'][f"i{E['itens']['seq']:04d}"]['uso'] = 'pescoco'
        m.poe(veste); t = m.da('turno.py', 'abre')[1]; R['a curta diz as doze peças em uso e ainda cabe'] = all(f'Pingente {k}' in t for k in range(12)) and kb(t) <= 8000
        # os livros
        cola = open(os.path.join(AQUI, 'GUIA_MUNDO.md'), encoding='utf-8').read(); R['a cola do GUIA cabe em 8 KB'] = kb(cola) <= 8000
        r = subprocess.run([sys.executable, os.path.join(AQUI, 'guia.py'), 'voz'], capture_output=True, text=True).stdout; R['`guia.py voz` traz o capítulo da VOZ'] = 'entre colchetes' in r and kb(r) < 6000
        r = subprocess.run([sys.executable, os.path.join(AQUI, 'guia.py')], capture_output=True, text=True).stdout; R['`guia.py` lista os capítulos'] = r.count('\n- ') >= 10
        como = open(os.path.join(AQUI, 'COMO_JOGAR.md'), encoding='utf-8').read(); R['o COMO_JOGAR cabe numa tela (até 40 linhas e 2,5 KB)'] = len(como.splitlines()) <= 40 and kb(como) <= 2500
    finally: m.fim()
    return _fim('C4 O GASTO E A TELA', R)


PROVAS = [c1, c2, c3, c4]
def main(so=None):
    ruim = 0
    for f in PROVAS:
        if so and f.__name__ not in so: continue
        nome, txt, bom = f(); print(('  passa  ' if bom else '  FALHA  ') + nome + ': ' + txt); ruim += not bom
    return ruim


if __name__ == '__main__':
    sys.exit(1 if main([x.lower() for x in sys.argv[1:]] or None) else 0)
