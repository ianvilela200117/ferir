#!/usr/bin/env python3
"""provas_coletor.py — as provas do COLETOR DA OFICINA e da FERRAMENTA DE COLETA (o jogador, Dia 402; REGRAS 38.8). Rodam na memória, numa cópia do mundo: nada se grava.
  python3 provas_coletor.py [N] [DESDE]      N semanas do coletor (40, se não disser), da semente DESDE em diante"""
import copy, sys
import estado, contrato, caca, itens, oficio, tabelas_oficio as O, tabelas_mundo as M


def recusa(f):
    try: f()
    except SystemExit as e: return str(e)
    return None


def cena(E0, k='ines', lid='castro_branco'):
    E = copy.deepcopy(E0); eu = estado.eu(E); p = E['gente'][eu]
    for i in [i for i, it in E['itens']['itens'].items() if it.get('forma') in O.FERRAMENTA_COLETA]: E['itens']['itens'].pop(i)      # a cena nasce sem ferramenta de coleta (Ferroem tem uma desde o Dia 428)
    p['lugar'] = lid; p['moedas'] = 5000; p.setdefault('marca', {})['oficina_propria'] = lid; p['marca'].pop('viagem', None); p['marca'].pop('caca', None)
    q = E['gente'][k]; q['lugar'] = lid; q['feridas'] = []; q['pv'] = estado.pv_max(q); q.setdefault('marca', {}).pop('contrato', None)
    E['lugares']['grutas_do_vento']['coleta']['metal:2'] = 6
    return E, eu, k


def vira(E):
    """um dia, só com o que o coletor toca: a matéria que volta, o coletor e o contrato"""
    b = M.BLOCOS_DIA - E['relogio']['bloco']; estado.aplica(E, 'tempo', [['relogio', b]], texto='um dia'); caca.virada(E); contrato.virada(E)


def main(n=40, desde=0):
    E0 = estado.carrega(); ok = []
    def prova(nome, vale, diz=''): ok.append(bool(vale)); print(('SIM ' if vale else 'NÃO ') + nome + (f': {diz}' if diz else ''))
    # a ferramenta
    E, eu, k = cena(E0); base = caca.coleta_conta(E, k, 'grutas_do_vento', 'metal:2', inteiro=True)[0]; v = []
    for c in range(3):
        F = copy.deepcopy(E); estado.aplica(F, 'mestre', [['item', 'nasce', itens.item('ferramenta', c, forma='picareta', dono=k)]], texto='a picareta'); p = F['gente'][k]
        v.append((caca.ferramenta_coleta(F, p, 'metal:2'), caca.ferramenta_coleta(F, p, 'madeira:0'), caca.coleta_conta(F, k, 'grutas_do_vento', 'metal:2', inteiro=True)[0], oficio.ferramentas(F, k)['martelo'], F['gente'][eu]))
        so_dela = caca.ferramenta_coleta(F, F['gente'][eu], 'metal:2')
        if so_dela: v[-1] = (99,) + v[-1][1:]
    prova('a picareta soma +1, +3, +5, só no metal e só em quem a leva', [x[0] for x in v] == [1, 3, 5, 7, 9, 11, 13][:len(v)] and not any(x[1] for x in v))
    prova('a chance sobe com ela', base < v[0][2] < v[1][2] < v[2][2], ' · '.join(f'{x:.0%}' for x in [base] + [x[2] for x in v]))
    prova('ela não entra na conta da forja', all(x[3] is None or x[3][1].get('forma') != 'picareta' for x in v))
    m = [oficio.materia_de(oficio.molde('ferramenta', 1, oficio=x)) for x in ('martelo',) + tuple(O.FERRAMENTA_COLETA)]
    prova('as três pedem a matéria do martelo de forja', all(x == m[0] for x in m), str(m[0]))
    # o contrato
    E, eu, k = cena(E0); E['gente'][eu]['marca'].pop('oficina_propria'); prova('sem oficina própria, recusa', 'ainda não tem uma' in (recusa(lambda: contrato.coletor(E, eu, k, 'metal:2')) or ''))
    E, eu, k = cena(E0); prova('matéria que o ermo não dá, recusa', recusa(lambda: contrato.coletor(E, eu, k, 'erva:0')))
    E, eu, k = cena(E0); E['gente'][eu]['moedas'] = 10; prova('sem prata, recusa', 'adiantado' in (recusa(lambda: contrato.coletor(E, eu, k, 'metal:2')) or ''))
    E, eu, k = cena(E0); a = E['gente'][eu]['moedas']; t = contrato.coletor(E, eu, k, 'metal:2', so_conta=True); prova('o `conta` não cobra', E['gente'][eu]['moedas'] == a and not contrato.contrato(E, k), t)
    b = E['gente'][k]['moedas']; contrato.coletor(E, eu, k, 'metal:2'); d = contrato.pede(E, eu, k); prova('sete diárias, adiantadas, do bolso dele para o dela', a - E['gente'][eu]['moedas'] == 7 * d == E['gente'][k]['moedas'] - b, f'{7 * d} de prata')
    prova('não vai com você ao ermo nessa semana', 'trabalha para a sua oficina' in (recusa(lambda: contrato.confere(E, eu, [k], 6)) or ''))
    # as semanas
    tot = mortos = feridas = mal = dias = dados = 0; luto = []
    for i in range(n):
        E, eu, k = cena(E0); E['relogio']['semente'] = 7000 + desde + i
        E['turno']['dados'] = []
        contrato.coletor(E, eu, k, 'metal:2'); c0 = E['gente'][eu].get('carga', {}).get('metal:2', 0); t0 = E['gente'][k].get('treino', {}).get('coleta', 0); par = [x for x in __import__('gente').parentes(E, k)]
        if i % 2: E['gente'][eu]['lugar'] = 'vale_do_corvo'                 # metade das semanas, com ele longe: a matéria espera na oficina
        nd = 0
        for _ in range(8):
            if contrato.da_oficina(E, k) and E['gente'][k]['estado'] == 'vivo': nd += 1
            vira(E)
        g = (E['gente'][eu]['marca'].get('oficina_guarda') or {}).get('metal:2', 0); c1 = E['gente'][eu].get('carga', {}).get('metal:2', 0) - c0; q = E['gente'][k]; ds = [r for r in E['turno']['dados'] if 'para a oficina' in r['o_que']]
        tirou = sum(r['passou'] for r in ds); tot += tirou; dados += len(ds); dias += nd
        if (g if i % 2 else c1) != tirou or (c1 if i % 2 else g): mal += 1
        if q['estado'] != 'vivo': mortos += 1; luto += [__import__('gente').opiniao(E, x, eu)[0] - __import__('gente').opiniao(E0, x, eu)[0] for x in par if E['gente'][x]['estado'] == 'vivo' and not E['gente'][x].get('jogador')]
        elif q['feridas']: feridas += 1
        if q['estado'] == 'vivo' and (nd != 7 or contrato.contrato(E, k)): mal += 1
        if q.get('treino', {}).get('coleta', 0) - t0 != len(ds): mal += 1
        if i % 2 and tirou:
            E['gente'][eu]['lugar'] = 'castro_branco'; contrato._entrega(E, eu)
            if E['gente'][eu]['carga'].get('metal:2', 0) - c0 != tirou or E['gente'][eu]['marca'].get('oficina_guarda'): mal += 1
    prova('em cada semana: 7 dias, um dado por bloco, o que saiu do ermo chegou à oficina, e o contrato acabou', not mal, f'{n} semanas: {tot / n:.1f} de metal Raro por semana, {dados / max(1, dias):.1f} dados por dia; {mortos} mortes, {feridas} feridas')
    if luto: prova('morto o coletor, a família lembra', min(luto) < 0, str(luto))
    print(f'\n{sum(ok)} de {len(ok)}'); return all(ok)


if __name__ == '__main__': sys.exit(0 if main(*map(int, sys.argv[1:3])) else 1)
