"""explica.py — MOTOR 10: O QUE A MESA EXPLICA UMA VEZ SÓ (as pequenas coisas do Dia 310; REGRAS 48, "As pequenas coisas").

  A MESA de uma cidade tinha de 17 a 25 KB, e o Mestre a lê inteira a cada turno. O que é EXPLICAÇÃO (como funciona o balcão, o que a coleta pede) sai por extenso na primeira MESA em
  que aparece; daí em diante a linha fica curta. O que é LISTA (a prateleira inteira, os feitos tortos do mundo) sai sempre curto no mundo novo: só o que o personagem usa para agir hoje.
  Quem marca é o `turno.py fecha`, por evento, conforme o que estava escrito na MESA.md (marca.explicado, na pessoa). O `abre` só lê. Sem a marca (o save de antes), a MESA sai inteira.
  `python3 turno.py abre tudo` mostra a MESA inteira a qualquer hora, sem mudar nada.
"""
import os
import estado

TRECHOS = {             # a chave: o pedaço da MESA que, uma vez lido, não precisa voltar
    'balcao': 'cada peça vendida tira', 'coleta': 'o bloco que passa rende', 'bichos': '## Os bichos daqui (o que todo mundo sabe',
    'servicos': 'Os serviços, de pessoa a pessoa', 'encanto': 'e grava-se feitiço em peça', 'oficina': '**Na bancada**', 'ferreiro': 'forjar (a LEI DO VALOR)', 'atos': 'a maestria sobe aos', 'povo': 'Do povo dos ', 'par': 'sem ordem, a MESA pergunta cada ponto',
}
LISTAS = ('tabela', 'loja', 'pocoes', 'mestre')      # o que nem é explicação: no mundo novo, sai sempre curto na MESA (a tabela dos bens, a prateleira, as poções e as listas do Mestre que não mudam o ano todo)
TUDO = False            # o `turno.py abre tudo` liga: a MESA inteira, com tudo o que já foi explicado


def sabe(E, pid, chave):
    """esta explicação já saiu numa MESA deste personagem? (ou é lista, e o mundo é o novo)"""
    if TUDO: return False
    if chave in LISTAS: return bool((E.get('mundo') or {}).get('meta'))
    return chave in ((E['gente'].get(pid) or {}).get('marca') or {}).get('explicado', ())


def aprende(E):
    """(turno.fecha) marca, por evento, o que a MESA deste turno explicou. Sem personagem vivo, sem MESA.md ou sem nada de novo: nada"""
    pid = estado.eu(E); arq = os.path.join(estado.pasta(), 'MESA_INTEIRA.md'); arq = arq if os.path.exists(arq) else os.path.join(estado.pasta(), 'MESA.md')      # (o conserto 4) o que se explicou está na MESA inteira
    if not pid or E['gente'][pid]['estado'] != 'vivo' or not os.path.exists(arq): return
    txt = open(arq, encoding='utf-8').read(); ja = list((E['gente'][pid].get('marca') or {}).get('explicado') or [])
    if f"**{E['gente'][pid]['nome']}**" not in txt: return     # a MESA de antes dele (a da criação, ou a de quem morreu)
    novo = [k for k, x in TRECHOS.items() if k not in ja and x in txt]
    if novo: estado.aplica(E, 'mestre', [['pessoa', pid, 'marca.explicado', 'poe', ja + novo]], texto='o que a MESA já explicou (não volta a explicar)')
