"""medidas_feras.py — A ETAPA DA VARIEDADE, ÁREA 3: a medida longa da força, guardada (medidas_feras.json).      (variedade)

A prova curta não tem lutas bastantes para dizer se um núcleo vale 2 ou 0, nem se um chefe está em 48 ou 52. Quem diz é a medida longa, que corre em segundo plano e fica ESCRITA, com a carimbada do que mediu:
os números e o código da luta de que ela depende. A prova curta exige que a carimbada seja a de agora e que cada número gravado esteja na faixa, sem folga nenhuma. Mudou um número, ou a conta: a prova acusa até se medir de novo.
  python3 provas_nucleos.py medir CAT N grava        os 22 na categoria CAT (3, 4, 5), a média de três sementes
  python3 provas_nucleos.py pares CAT N grava        dois núcleos no mesmo corpo: até 1,6 vez o melhor dos dois
  python3 provas_chefes.py medir N grava             os quatorze, sem a resposta e com ela
Com nomes depois do `grava`, mede só esses e troca só as linhas deles (serve quando se mexeu num só: quem diz que os outros não mudaram é quem mede).
O que a carimbada NÃO vê: o que as outras áreas mudam na luta.py e nas tabelas gerais. Depois de juntar as áreas, mede-se tudo outra vez."""
import hashlib, io, json, os, tokenize

ARQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'medidas_feras.json')


def _codigo(arq, ate):
    """o código do arquivo até a marca `ate`, sem comentário nem espaço: mexer na prosa não pede outra medida"""
    t = open(os.path.join(os.path.dirname(ARQ), arq), encoding='utf-8').read(); t = t[:t.index(ate)]
    return ''.join(''.join(x.string.split()) for x in tokenize.generate_tokens(io.StringIO(t).readline) if x.type != tokenize.COMMENT)


def carimba(codigo, *numeros): return hashlib.sha256((''.join(_codigo(a, m) for a, m in codigo) + json.dumps(numeros, sort_keys=True, ensure_ascii=False, default=str)).encode()).hexdigest()[:16]


def le(chave): return (json.load(open(ARQ, encoding='utf-8')) if os.path.exists(ARQ) else {}).get(chave) or {}


def grava(chave, carimbo, linhas, so=False, **mais):
    """troca a medida `chave`. so=True: só as linhas dadas; as outras ficam, e a carimbada passa a ser a de agora"""
    import fcntl
    d = os.open(os.path.dirname(ARQ), os.O_RDONLY)
    try:      # duas medidas correm ao mesmo tempo: uma espera a outra escrever
        fcntl.flock(d, fcntl.LOCK_EX); D = json.load(open(ARQ, encoding='utf-8')) if os.path.exists(ARQ) else {}
        D[chave] = dict(carimbo=carimbo, linhas={**((D.get(chave) or {}).get('linhas') or {} if so else {}), **linhas}, **mais); t = json.dumps({k: D[k] for k in sorted(D)}, ensure_ascii=False, indent=0, sort_keys=True); open(ARQ + '.novo', 'w', encoding='utf-8').write(t + '\n'); os.replace(ARQ + '.novo', ARQ)
    finally: os.close(d)
