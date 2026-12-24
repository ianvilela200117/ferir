#!/usr/bin/env python3
"""etapa310.py — MOTOR 10, A ETAPA DO DIA 310: A ENTRADA NO SAVE (o contrato: projeto/etapa_310/DESENHO.md, seção 9; as regras: projeto/etapa_310/regra_*.md).

O que o jogador pediu (o turno 88): a luta com a build do nascimento e as habilidades únicas de cada classe; a forja de quatro partes, com o peso novo dos atributos; os povos com
vantagem grande e desvantagem grande; a matéria Rara à venda (pouca e cara) e o coletor contratado; e o mundo mais mágico (poção de cura, muitos magos, muitas classes).
Quase tudo isso vale pelo código, desde que o motor novo abre o save. O que precisa ACONTECER no mundo que já existe é pouco, e acontece UMA vez, aqui:

  1. o marco `mundo.oculto['entrada/310']` (o dia);
  2. A MATÉRIA (`contrato.efeitos_entrada_materia`): a feira rara abre na capital e nas cidades, e quatro coletores que já vivem no mundo ganham a mão de Treinado;
  3. A MARÉ (`mare.efeitos_entrada_magia`, com o marco dela, `entrada/mare`): quem tinha jeito acorda sabendo um truque, as boticas aprendem a cura, a gente dos ermos desce
     à estrada, os guerreiros acordam com uma Arte, e a notícia corre a região. Nada que crie peça vem no meio: a gente nova já nasce com os povos, as peças
     e as Artes da etapa, e as peças dela levam o número da vez do Livro de Itens;
  4. A EQUIPE (`FRENTES`, abaixo): os módulos que a equipe do Dia 310 trouxe e que precisam de algo no mundo que já existe (a bancada inteira põe a botica nova e a pedra de
     feitiço nas prateleiras...). Cada um tem `efeitos_entrada(E)` e o marco dele, `entrada/NOME`.

Nada rola dado solto: quem ganha o quê sai da semente e da pessoa (estado.sorte_fixa). A prata do mundo não muda. O relógio não anda.
DEPOIS da entrada, e só depois: `cria.py reabre` (as perguntas do personagem, já com os onze berços e as builds).

  python3 etapa310.py entrada      faz a entrada (uma vez: a segunda recusa) e escreve a saída inteira em mundo/saidas/entrada_310.txt (SÓ O MESTRE)
  python3 etapa310.py ver          diz se a entrada já rodou, e o retrato da magia na gente (não grava nada)
"""
import os, sys
import estado

MARCO = 'entrada/310'            # o marco no mundo.oculto: o dia em que a etapa entrou neste save
FRENTES = ('bancada', 'porta')  # os módulos da equipe com `efeitos_entrada(E)` -> [(tipo, efeitos, texto, lugar ou None)], na ordem; o marco de cada um vai no primeiro evento dela.
                                 # O `gera.mundo` (mundo novo do zero) chama os mesmos, no fim: quem entra aqui vale nos dois
FRENTES += ('leva_magia',)       # (a equipe, MAGIA) os feitiços novos na gente e nos escritos (o marco dela: `entrada/magia`)
FRENTES += ('nome_lamina',)      # (a equipe, nome) só o marco: a compra começa na semana seguinte

FRENTES += ('duelo',)            # (a equipe, duelo) o duelo, o inimigo que volta e a missão da classe: só o marco


def das_frentes(E, ap):
    """aplica a entrada de cada frente da equipe, na ordem: `ap(tipo, efeitos, texto, lugar)`. Devolve quantos eventos por frente"""
    import importlib; conta = {}
    for nome in FRENTES:
        m = importlib.import_module(nome)
        if ((E.get('mundo') or {}).get('oculto') or {}).get(getattr(m, 'MARCO', 'entrada/' + nome)) is not None: continue      # (o marco da frente já está posto: o mundo nasceu com ela, ou ela entrou antes, sozinha)
        for tipo, ef, texto, lid in m.efeitos_entrada(E): ap(tipo, ef, texto, lid); conta[nome] = conta.get(nome, 0) + 1
    return conta


def vale(E): return ((E.get('mundo') or {}).get('oculto') or {}).get(MARCO) is not None
FRENTES += ('novas',)            # (a equipe, novas) quem no mundo sabe e ensina as técnicas novas (o marco dela: `entrada/novas`)


def _vivos(E): return [k for k, p in E['gente'].items() if isinstance(p, dict) and p.get('estado', 'vivo') == 'vivo' and not p.get('jogador')]
FRENTES += ('evolui',)           # (a equipe, evolui) a técnica que é só dele: só o marco
def _prata(E): import mercado; return mercado.prata_do_mundo(E)      # toda a prata: as bolsas, os caixas, a carga de quem anda e o chão
FRENTES += ('ceu',)              # (a equipe, céu) o céu do dia e a magia de improviso: só o marco
FRENTES += ('mestres',)          # (a conferência do catálogo) quem no mundo ensina as técnicas de antes (o marco dela: `entrada/mestres`)


def entrada(E):
    """a entrada da etapa: o marco, a matéria e a Maré, nesta ordem. Devolve (os eventos gravados, as linhas da saída inteira). Se um evento é recusado ou o estado fica torto,
    sai com o motivo ANTES de gravar: nada mudou no save."""
    import contrato, mare
    W = (E.get('mundo') or {}).get('oculto') or {}
    if not (E.get('mundo') or {}).get('meta'): sys.exit('este mundo não tem região: a etapa do Dia 310 é do mundo novo')
    if W.get(MARCO) is not None: sys.exit(f"a etapa do Dia 310 já vale neste save (desde o Dia {W[MARCO]}: a entrada rodou, ou o mundo nasceu com ela): não roda duas vezes")
    if mare.vale(E): sys.exit('a Maré já subiu neste save e o marco da etapa não está posto: o save está pela metade. Não rodo por cima; o Mestre confere antes')
    antes = estado.valida(E)
    if antes: sys.exit('O SAVE JÁ ESTÁ TORTO ANTES DA ENTRADA (nada foi feito):\n  ' + '\n  '.join(antes))
    dia = E['relogio']['dia']; g0 = set(_vivos(E)); i0 = set(E['itens']['itens']); p0 = _prata(E); evs = []; ditos = []

    def ap(tipo, ef, texto, lid=None):
        ev = estado.aplica(E, tipo, ef, onde=lid, texto=texto)
        if ev is None: sys.exit(f'A ENTRADA PAROU (nada foi gravado): o evento "{texto}" não mudou nada ou foi recusado')
        evs.append(ev); ditos.append((tipo, texto, ev))

    ap('entrada', [['mundo', 'oculto', MARCO, 'poe', dia]], 'a entrada da etapa do Dia 310: a build do nascimento, as habilidades únicas, a forja de quatro partes, os povos, a matéria Rara e o mundo mágico passam a valer neste save')
    for tipo, ef, texto in contrato.efeitos_entrada_materia(E): ap(tipo, ef, texto)
    n_mat = len(ditos) - 1
    for tipo, ef, texto in mare.efeitos_entrada_magia(E): ap(tipo, ef, texto)      # a Maré logo: as peças da gente nova levam o número da vez
    n_mar = len(ditos) - 1 - n_mat
    das_frentes(E, ap)                                       # A EQUIPE: por último, com a gente nova já no lugar
    P = estado.valida(E)
    if P: sys.exit('A ENTRADA NÃO FOI GRAVADA, o estado ficou torto:\n  ' + '\n  '.join(P))
    if _prata(E) != p0: sys.exit(f'A ENTRADA NÃO FOI GRAVADA: a prata do mundo mudou (de {p0} para {_prata(E)})')

    G = E['gente']; L = E['lugares']; I = E['itens']['itens']; novos = [k for k in _vivos(E) if k not in g0]; pecas = [k for k in I if k not in i0]
    O = ['A ENTRADA DA ETAPA DO DIA 310 (SÓ O MESTRE: o jogador sabe o que pediu; quem acordou com o quê, e quem desceu à estrada, ele descobre na cena)',
         f"Dia {dia}. Os marcos: mundo.oculto['{MARCO}'] e mundo.oculto['entrada/mare']. {len(evs)} eventos, do {evs[0]['id']} ao {evs[-1]['id']}. A prata do mundo: a mesma. O estado: inteiro.", '',
         f'A MATÉRIA ({n_mat} eventos):'] + [f'  {t}' for _, t, _ in ditos[1:1 + n_mat]] + ['', 'A MARÉ:'] + [f'  [{tipo}] {t}' for tipo, t, _ in ditos[1 + n_mat:1 + n_mat + n_mar]]
    O += ['', 'A EQUIPE:'] + [f'  [{tipo}] {t}' for tipo, t, _ in ditos[1 + n_mat + n_mar:]]
    O += ['', f'A GENTE NOVA ({len(novos)}; de {len(g0)} para {len(_vivos(E))} vivos com nome):']
    for k in sorted(novos, key=lambda k: (G[k].get('lugar') or '', G[k]['nome'])):
        p = G[k]; c = p.get('classe') if isinstance(p.get('classe'), dict) else {}
        O.append(f"  {p['nome']} [{k}] {p.get('povo') or 'humano'}, {p.get('papel') or '?'}, nível {p.get('nivel', '?')}; {estado.em(E, p['lugar']) if p.get('lugar') in L else 'sem lugar'}"
                 + (f"; classe: {c.get('nome') or c.get('chave')}" if c else '') + (f"; sabe: {', '.join(p['feiticos'])}" if p.get('feiticos') else ''))
    O += ['', f'AS PEÇAS QUE NASCERAM COM ELA: {len(pecas)} (do {min(pecas)} ao {max(pecas)}).' if pecas else 'Nenhuma peça nasceu.', '', 'A MAGIA NA GENTE, DEPOIS:', mare.ver(E), '',
          'O QUE FALTA, E É DO MESTRE: `cria.py reabre` (as perguntas do personagem, com os onze berços e as três builds de cada um).']
    return evs, O


def ver(E):
    import mare
    W = (E.get('mundo') or {}).get('oculto') or {}
    return (f"A ETAPA DO DIA 310: vale neste save desde o Dia {W[MARCO]} (a entrada rodou, ou o mundo nasceu com ela)." if vale(E)
            else 'A ETAPA DO DIA 310: o save está PELA METADE: a Maré já subiu e o marco da etapa não está posto. O `etapa310.py entrada` recusa rodar por cima; o Mestre confere antes.' if mare.vale(E)
            else 'A ETAPA DO DIA 310: a entrada ainda NÃO rodou neste save (`etapa310.py entrada`).') + '\n' + mare.ver(E)


def main(a=None):
    a = sys.argv[1:] if a is None else list(a)
    if not a or a[0] not in ('entrada', 'ver'): print(__doc__); return
    E = estado.carrega()
    if a[0] == 'ver': print(ver(E)); return
    evs, O = entrada(E); estado.grava(E)
    os.makedirs(os.path.join(estado.pasta(), 'saidas'), exist_ok=True)
    arq = os.path.join(estado.pasta(), 'saidas', 'entrada_310.txt'); open(arq, 'w', encoding='utf-8').write('\n'.join(O) + '\n')
    print(f"a entrada da etapa do Dia 310: feita ({len(evs)} eventos, do {evs[0]['id']} ao {evs[-1]['id']}). A saída inteira (SÓ O MESTRE): {arq}")
    vivo = next((p for p in E['gente'].values() if isinstance(p, dict) and p.get('jogador') and p.get('estado') == 'vivo'), None); t = E['turno']
    outras = [q for q in t['perguntas'] if not q.get('cria')]
    if vivo: print(f"{vivo['nome']} está vivo: o jogo segue com ele (`python3 turno.py abre`). A criação só reabre depois da morte.")      # a entrada tardia: mandar ao `reabre` era mandar a uma recusa
    else:
        if outras: print(f"Primeiro: há {estado.tantos(len(outras), 'pergunta aberta', 'perguntas abertas')} que não {'é' if len(outras) == 1 else 'são'} da criação ({', '.join(str(q.get('n', '?')) for q in outras)}); a que o jogador já decidiu "
                         'fecha-se com a resposta dele (`python3 turno.py responde "..."`, ou `turno.py livre N "..."`), para não voltar depois do nascimento.')
        print(('Depois' if outras else 'Agora') + ': `python3 cria.py reabre` (as perguntas do personagem, com os berços e as builds de hoje).')


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
