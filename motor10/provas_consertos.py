#!/usr/bin/env python3
"""provas_consertos.py — MOTOR 10: as provas dos CONSERTOS (a revisão de fora, nota 5,5). Cada prova joga os comandos de verdade num mundo de rascunho.

  python3 provas_consertos.py            todas
  python3 provas_consertos.py c1         só as do conserto 1 (c2, c3...)

C1 PRAZOS E COMBINADOS: o combinado entra, sai em todo RETOMAR e só sai com a palavra do jogador; o prazo que vence em até 3 dias sem pergunta RECUSA o fecha, e a
   pergunta com a chave o solta; o segundo `fecha` repete os fatos do primeiro; cada turno fica guardado em turnos/; a MESA diz toda peça em uso (12 de 12); a
   pergunta tem o mesmo número na MESA, no RETOMAR e no save.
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


PROVAS = [c1]
def main(so=None):
    ruim = 0
    for f in PROVAS:
        if so and f.__name__ not in so: continue
        nome, txt, bom = f(); print(('  passa  ' if bom else '  FALHA  ') + nome + ': ' + txt); ruim += not bom
    return ruim


if __name__ == '__main__':
    sys.exit(1 if main([x.lower() for x in sys.argv[1:]] or None) else 0)
