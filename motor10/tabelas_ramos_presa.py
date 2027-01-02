#!/usr/bin/env python3
"""tabelas_ramos_presa.py — (variedade, área 10, 3ª leva) a pergunta `presa`: Flecha Só e Batida. Regras: projeto/etapa_variedade/regras/10_ramos_chao.md"""

FEITOS = ('flecha_so', 'batida')

TELA = {   # lado: (abre, fecha, deve, remate) — o que o código faz, e mais nada
 'flecha_so': ('luta: o seu único golpe da rodada pesa mais (arma leve +{leve}%, tiro +{tiro}%, pesada +{pesada}%, a de recarregar nada; com o fio da peça, +100% no máximo). Ordem `uma só PARTE` (cabeça, tronco, braços, pernas; 1 turno inteiro parado, sem inimigo colado): o golpe ou tiro do turno seguinte não erra, vai nessa parte e acha a fresta ({fresta}% menos proteção); no despojo do bicho, a parte não se estraga. Depois, 2 turnos sem golpear nem atirar. Ferido enquanto olha, o turno se perde. Os turnos parados pesam em quem luta de perto: com lança ou machado, dois contra dois, o lado costuma custar mais do que dá',
               'um golpe ou tiro por rodada, venha de onde vier (segundo golpe, resposta, técnica)',
               'quando um bicho fugir ferido de você: em 7 dias, achar outra vez essa espécie nesse ermo (`caca.py sair ERMO alvo=ESPÉCIE`)',
               'se o inimigo foi pego de surpresa, na primeira rodada olhar não gasta nada: o golpe sai no mesmo turno, nessa parte, com +{acerto} no acerto, e não há turnos vazios'),
 'batida': ('com 1 ou mais companheiros, na luta que você procurou: `ramos.py batida [longe|perto] [NOME=N]` põe cada um dos que vão com você até {casas} casas à frente (N) de onde estaria, sem chegar a menos de {folga} do inimigo. Pôr à frente quem atira costuma custar caro. Com o bicho rastreado à frente, escolhe também a que distância ele entra. Sem bicho, serve à próxima luta do dia onde você está. Depois, no resto do dia, os bichos desse ermo e dos vizinhos ouvem você antes',
            'sozinho, não pega ninguém de surpresa, e não sai à caça de bicho de grau C para cima (`alvo=`)',
            'a cada 28 dias, levar ao ermo alguém que nunca caçou e voltar com ele vivo (sem ninguém assim com você, o dever pula)',
            '`ramos.py batida toca ERMO` (ermo vizinho, ou de um povoado a uma estrada, antes da luta): o bicho que fugir vai para lá, e a horda daquele bicho passa a ameaçar quem mora perto do ermo novo'),
}

# os botões
MAIS = dict(leve=1.0, pesada=.6, tiro=.9, recarga=0)      # o golpe único da rodada pesa mais (grupo PEÇAS)
FRESTA = 0.7            # o golpe olhado: a proteção da parte vale isto
GRATIS_ACERTO = 3; VAZIO_GRATIS = 0      # o remate: o que o golpe já olhado soma no acerto; os turnos vazios depois dele
VAZIO = 2               # os turnos sem golpe depois do golpe olhado
CASAS = 3; FOLGA = 2    # quanto a Batida move à frente cada um dos companheiros
TELA['flecha_so'] = tuple(x.format(fresta=round(100 - FRESTA * 100), acerto=GRATIS_ACERTO, **{k: round(v * 100) for k, v in MAIS.items()}) for x in TELA['flecha_so'])
TELA['batida'] = (TELA['batida'][0].format(casas=CASAS, folga=FOLGA),) + TELA['batida'][1:]

AJUSTE = {k: dict(abre=v[0], fecha=v[1], o=v[2], remate=v[3]) for k, v in TELA.items()}
AJUSTE['flecha_so'].update(resposta='chegar colado antes de ele olhar; neblina; feri-lo no turno de olhar')
AJUSTE['batida'].update(defeito='ouve-se a batida: no resto do dia, naquele ermo e nos vizinhos dele, todo bicho vê você primeiro', resposta='o chefe, que não corre; pegá-lo de surpresa; outro da Batida do lado de lá')

CUMPRE_COM = {'flecha_so': 'caca.py: achar outra vez o bicho que fugiu ferido, no ermo dele', 'batida': 'caca.py sair ERMO com=PESSOA (quem nunca caçou), e voltar com ela viva'}
COM_MOTIVO = ('batida',)


def mais(w):
    """quanto pesa a mais o golpe único com esta arma: quem batia mais vezes perde mais, e recebe mais"""
    return MAIS['recarga' if w.get('recarga') else 'tiro' if w.get('distancia') else 'leve' if w['folego'] <= 1 else 'pesada']
