#!/usr/bin/env python3
"""estado.py — MOTOR 10: O ESTADO DO MUNDO E O ÚNICO GRAVADOR.

O save é uma pasta (`mundo/`, ou a que estiver em MOTOR10_MUNDO) com: relogio.json · lugares.json · gente.json · itens.json
· turno.json · eventos.jsonl (o único histórico; o diário sai dele).
  CADA FATO NUM LUGAR SÓ: o dono de uma peça e onde ela está vestida moram só no itens.json; onde a pessoa está, só na ficha dela.
  SÓ `aplica()` MUDA O ESTADO. Um evento é {dia, bloco, tipo, onde, quem, efeitos, texto}; sem efeito, é recusado; o que não muda nada não entra no registro.
  Um efeito é uma operação tipada de uma lista fechada:
    ['relogio', blocos]                              o tempo anda
    ['pessoa', id, campo, 'soma'|'poe', valor]       moedas · pv · fome · sono · cansaco · lugar · estado · nivel · grau_oficio · treino.X · maestria.X (X: arma ou ofício) · marca.X
                                                     · carga.BEM (o que a pessoa carrega: só 'soma', nunca abaixo de zero)
    ['pessoa', 'nasce', id, registro]                uma pessoa nova (nome, nivel, atributos, lugar; o resto tem padrão). Só em evento "gera" ou "mestre"
    ['lugar', id, campo ou campo.sub, 'soma'|'poe', valor]   um número ou uma marca do lugar (bichos.lobo, coleta.metal:0, oficina, pop); 'soma' nunca abaixo de zero;
                                                     o que é conta (bichos, teto, coleta, coleta_teto, produz, pop, oficina, preparo) só aceita número, na faixa dele
    ['lugar', 'nasce', id, registro]                 um lugar novo (nome; o resto tem padrão). Só em evento "gera" ou "mestre"
    ['ferida', id, 'abre', parte, grave]  ·  ['ferida', id, 'repousa', n]  ·  ['ferida', id, 'repousa', n, indice] (uma ferida só)  ·  ['ferida', id, 'sara', indice]
    ['estoque', lugar, bem, 'soma', valor]
    ['item', id, campo, 'poe'|'soma', valor]         dono · uso · dur
    ['item', id, 'dur_max', 'soma', -n]              (variedade) a peça passa a aguentar menos: só para baixo, nunca menos de 1, e a durabilidade de agora desce junto se não couber (só no mundo com a etapa)
    ['item', 'nasce', registro]                      uma peça nova entra no Livro de Itens (o id sai da sequência); também núcleos (tipo 'nucleo')
    ['item', id, 'onde', 'poe', lugar]  ·  ['item', id, 'solto', 'poe', True|None]  ·  ['item', id, 'sob_medida', 'poe', {dono, grau}]
    ['item', id, 'historia', 'junta', 'texto']  ·  ['item', id, 'some']
    ['item', id, 'efeito', 'gasta'|'tira', chave]   (a parte 2, fase 1b: o uso do dia gasto, o Imortal; o efeito que sai) · os efeitos de luta pelo catálogo (tabelas_efeitos)
    ['item', id, 'efeito', 'junta', {chave, cheio?, emprestado?, contra?}]  ·  ['item', id, 'efeitos_livres'|'cheios_livres', 'poe'|'soma', n]      (a parte 2, fase 1a: os efeitos de
                                                     ferramenta pela porta da força e o teto de efeitos; os campos novos do item: teto_efeitos, cheios_livres, sinete, degrau;
                                                     a obra aceita o molde: ['obra', 'abre', {..., molde}]. O save de antes passa como está: a peça sem teto_efeitos usa o da categoria;
                                                     o cheio só com um cheio por escolher; um apelão de regra por peça; e o evento inteiro deixa a peça dentro do teto, contando
                                                     os efeitos por escolher: a escolha entra como junta + cheios_livres + efeitos_livres −1, no mesmo evento)
    ['obra', 'abre', registro]  ·  ['obra', id, campo, 'soma'|'poe', valor]  ·  ['obra', id, 'fecha']      a obra em andamento (forja de vários dias; a leva da alquimia; a gravação)
  OS DA ETAPA DA MAGIA (a forma exata e o porquê de cada um: projeto/ETAPA_MAGIA.md, seção 7):
    ['pessoa', id, 'talento'|'dom', 'poe', {caminho: grau}] (só em gera, mestre ou talento) · ['pessoa', id, 'inclinacao', 'poe', caminho]
    · ['pessoa', id, 'mana', 'soma'|'poe', n] · ['pessoa', id, 'feitico', 'aprende'|'esquece', nome] · ['pessoa', id, 'tradicao', 'poe', t]
    · ['pessoa', id, 'voto', 'poe', {qual, santuario, dia}] · ['pessoa', id, 'voto', 'quebra', 'como'] · ['pessoa', id, 'laco', 'poe', {ermo, dia}]
    · ['pessoa', id, 'marca.unicas', 'soma', {CHAVE ou CHAVE@ALVO: [a janela, quantos]}] (a etapa 310: o uso da habilidade única, dentro do limite do degrau: unica.gasta o monta)
    · ['pessoa', id, 'divida', 'soma', n] · ['pessoa', id, 'funda', 'poe', categoria] · ['pessoa', id, 'mana_funda', 'poe', DIA|None] (fase 5b: a Mana máxima à metade até o dia)
    ['maldicao', id, 'poe', registro]  ·  ['maldicao', id, MID, 'passo'|'quebra'|'sabe'|'suspensa'|'condicao', valor]
    ['item', id, 'encanto', 'grava', registro] · ['item', id, 'encanto', 'gasta'|'apaga', indice] · ['item', id, 'maldita'|'benta'|'veneno', 'poe', valor]
    (os tipos novos de item: foco, amuleto, elixir, escrito; os usos novos: foco, pescoco; no lugar: botica, runas, santuario, maldito, covil)
  OS DA ETAPA 4b (as masmorras e o mundo de fantasia; a forma exata: projeto/ETAPA_4B.md, seção 6):
    ['pessoa', id, 'povo'|'idade', 'poe', valor] (só em gera ou mestre) · ['pessoa', id, 'inclinacao2', 'poe', caminho] (só em gera, mestre ou talento)
    · ['pessoa', id, 'marca.masmorra', 'poe', {...}] (a descida aberta) · ['item', id, 'talhe', 'poe', 'miúdo' | None] (só armadura: o corpo para que foi feita)
    (os tipos novos de item: gazua, chave; o bem novo: tocha; no lugar: a masmorra e a sala (molde, niveis, entrada, portas, alarme, vagantes, limpa, origem; masmorra, nivel,
    largura, acesa, cat, atento, armadilhas, guardado, segredos, chefe, do_morto), a gente (povos) e o dragão (dragao))
  OS DA ETAPA FINAL (a região, a gente, a corrida, o medo, a história; a forma exata: projeto/ETAPA_FINAL.md, seções 1 a 3):
    ['mundo', SECAO, ID, 'poe', registro|None] · ['mundo', SECAO, ID, 'CAMPO', 'poe'|'soma'|'junta', valor] · ['mundo', SECAO, 'junta', valor] (cronica, janela)
    · ['mundo', SECAO, 'CAMPO', 'poe'|'soma', valor] (meta, ranking, leilao, torneio, oculto, seq): o arquivo novo do save, mundo.json (ausente: o mundo vazio)
    · (variedade) ['mundo', 'fora', ID, 'poe', {nome, ...}] (as terras de fora) · ['pessoa', id, 'marca.caderno.PÁGINA', 'poe', {d, t}] (caderno.py)
    ['pessoa', id, 'casa'|'pais'|'papel'|'rival', 'poe', valor] (só em gera, mestre; a casa também em heranca) · ['pessoa', id, 'lacos.OUTRO', 'poe', tipo|None]
    · ['pessoa', id, 'memoria', 'junta', {dia, de, o_que, peso}] · ['pessoa', id, 'fama', 'soma', n] · ['pessoa', id, 'querer'|'guilda', 'poe', valor]
    · ['pessoa', id, 'herdeiro', 'poe', PID] (herdeiro, mestre) · ['pessoa', id, 'jogador', 'poe', True|None] (só em heranca: o herdeiro assume)
    (o lugar novo: a estrada, tipo "estrada", com ponta, longe, perigo, bando, passa, fechada; quem viaja leva marca.viagem e está FORA, na estrada)
  QUEM ESTÁ NUMA DESCIDA (marca.masmorra) também está FORA: `fora()` diz a sala onde o grupo está. A morte lá dentro deixa tudo na sala; quem comanda e morre solta quem ia junto.
  A ARMADURA É FEITA PARA UM CORPO (o `talhe`: sem ele, de gente; "miúdo"): a que não serve no corpo do dono não entra em uso. (O `corpo` de uma peça solta é outra coisa: de quem era o morto.)
  A PEÇA MALDITA NÃO SAI: enquanto o dono tem uma maldição andando que veio dela, a peça não sai de uso nem muda de dono. O morto não tem maldição andando
    (elas vão para a morte dele). A ferida funda some quando o PV enche.
  O ITEM SEM DONO está num lugar (`onde`). Ali ele é da LOJA (a prateleira), a não ser que esteja SOLTO (`solto`): caído no chão, de quem achar.
  A MORTE é uma regra só, dentro do efeito ['pessoa', id, 'estado', 'poe', 'morto']: o morto não fica com nada. As peças dele (vestidas ou guardadas, e os núcleos)
    caem SOLTAS onde ele morreu, com a marca `corpo` (de quem eram); as obras dele se desfazem (a matéria se perde; o núcleo cai com o resto); a carga e a prata
    ficam no estoque desse lugar (num lugar com povo, o povo fica com elas; no ermo, ficam no chão, junto do corpo; na sala de uma masmorra, onde o estoque é também o
    tesouro, a parte do morto fica escrita à parte, em `do_morto`: não se pega, e o estoque não desce abaixo dela sem o Mestre soltá-la no mesmo evento).
    O QUE ERA DE UM MORTO NÃO MUDA DE MÃO SOZINHO: quem passa ali acha o corpo, mas quem fica com o quê é decisão de cena, por evento "mestre" (o herdeiro é da etapa 6).
  QUEM SAIU para o ermo (a saída de caça ou de coleta, escrita em marca.caca) está FORA: `fora()` diz onde, e `presente()` recusa o ato da vila.
  COM UMA LUTA ABERTA (no caderno do turno) O MUNDO NÃO ANDA: `aplica()` só aceita a luta que volta ao estado (evento "luta"), a mão do Mestre (evento "mestre")
    e a nota da saída de caça que diz que ela está naquela luta. O resto é recusado, de qualquer pessoa, com a frase que diz como acabar ou soltar a luta.
  O que o Mestre inventa em cena entra por um evento "mestre", com os mesmos efeitos. Fora disso, não aconteceu.
  QUEM NÃO É O PERSONAGEM CUIDA DE SI QUANDO NÃO ESTÁ EM CENA (o descanso em casa). O gravador guarda, em cada pessoa que não é o personagem, o bloco em que o corpo dela
    (a fome, o sono, o cansaço, o PV, as feridas) foi mexido pela última vez: `marca.cena` (o último bloco em que esteve em cena). Quando ela volta a agir (um ato com quem=,
    entrar numa saída ou numa luta), `em_cena()` acerta ANTES, num evento "casa", o tempo que passou desde esse bloco: 3 blocos ou mais, o corpo volta a zero; a cada 6, uma noite
    de cura e um dia de repouso (corpo.casa). Quem volta do ermo no bloco da noite e é chamado às 8h passou 3 blocos (dois inteiros em casa): descansou.
    O personagem nunca ganha descanso de graça. Save de antes desta regra: quem não tem a marca conta como descansado, sem noite de cura.

Uso (para olhar): python3 estado.py valida | python3 estado.py eventos [N] | python3 estado.py pessoa ID | python3 estado.py lugar ID
     (o Mestre): python3 estado.py mestre '[["pessoa","eu","moedas","soma",5]]' "achou cinco moedas na estrada"      um evento "mestre", com os efeitos em JSON
     (o Mestre): python3 estado.py entrada 1a          o evento de ENTRADA de uma fase da parte 2 (DESENHO 9.5), no mesmo commit dela: o marco no save (mundo.oculto)
     (o Mestre): python3 estado.py entrada 1b          (a fase 1b) o marco e a conversão: o devolve fixo vira %, o sangra vira a Sangria Comum (acima da Comum, fica); o critico_19 fica (a resposta 2a)
     (o Mestre): python3 estado.py entrada 2           (a fase 2) o marco e as habilidades que a mão e a vida explicam, pela semente, aos rivais e aos nomeados vivos (o personagem não)
  OS DA PARTE 2, FASE 2 (as habilidades e a fala; DESENHO 9.1 e 9.5; os números no tabelas_habilidades.py):
    ['pessoa', id, 'habilidade', 'aprende', {chave, origem, grau?}] · ['pessoa', id, 'habilidade', 'esquece', CHAVE]      (o grau ao nascer, só em gera, mestre ou entrada)
    ['pessoa', id, 'hab.CHAVE', 'pendor', JEITO] · ['pessoa', id, 'tranca', 'faz', {nome, de: [CHAVE, CHAVE]}]      (a equipe, evolui: o jeito da técnica, e duas que viram uma)
    · ['pessoa', id, 'hab.CHAVE', 'soma', marcas] · ['pessoa', id, 'hab.CHAVE', 'grau', g] (só +1 por evento, um por dia, com as marcas vezes o talento, a mão, o feito, o teto da
      origem e do talento) · ['pessoa', id, 'hab.CHAVE', 'feito', {dia, como}] · ['pessoa', id, 'hab.CHAVE', 'usada', dia] (a de dia)
    · ['pessoa', id, 'copia.CHAVE', 'soma', 1] (3 fecha) · ['pessoa', id, 'talho', 'junta', CHAVE_DE_EFEITO] (o livro do Risco do Talho). Os eventos novos: "fala" e "habilidade".
  OS DA PARTE 2, FASE 3 (os dons e o nível, a variante A; DESENHO 9.1, 9.3 e 9.5; os números no tabelas_dons.py):
    ['pessoa', id, 'experiencia', 'soma', n] (1 a 100; o evento não deixa passar de 99 sem o ['pessoa', id, 'nivel', 'soma', 1] junto, que tira os 100) · ['pessoa', id, 'pontos', 'soma', ±n]
    · ['pessoa', id, 'atributos.X', 'soma', n] (o PONTO DE SUBIDA: gasta os pontos, dentro do par do feito que fechou o nível (marca.par), da metade e do teto 100; conta em marca.postos;
      no gera, no talento e na entrada, sem pontos: o Sangue Largo de quem nasce) · ['pessoa', id, 'atributos.X', 'poe', v] (só o Mestre: a base, fora da subida)
    · ['pessoa', id, 'dom_raro', 'poe', CHAVE] (um por pessoa; fora do gera, do talento e do Mestre, só o desperto, com a conta do feito fechada em marca.desperta)
    · ['pessoa', id, 'dons_feito', 'junta', CHAVE] com ['mundo', 'feitos', CHAVE, 'poe', {quem, dia, ev}] no mesmo evento (até dois; o feito com dono recusa o segundo)
    · ['pessoa', id, 'juramento', 'poe'|'quebra'|'desfaz', ...] · ['pessoa', id, 'alcunha', 'junta'|'tira', ...] (até 3) · ['pessoa', id, 'vicio', 'poe', [CHAVE, ...]] (os do Treinado, nas vagas)
    · ['mundo', 'medidas', MEDIDA, 'poe', {valores, lider, desde}]. Os eventos novos: "nivel", "jura", "vicio" e "medida".
     (o Mestre): python3 estado.py entrada 3           (a fase 3) o marco, os vícios e as alcunhas da gente viva pela semente (experiência 0 no nível que tem), os feitos que a crônica fecha;
                                                        e, logo depois, o evento "talento": o dom raro de quem já existe (rolagem oculta, pela semente)
  OS DA ETAPA DOS ATRIBUTOS (os doze; projeto/etapa_atributos/DESENHO.md; os números no tabelas_atributos.py):
    A pessoa tem os DOZE atributos (os seis de antes e Inteligência, Sabedoria, Carisma, Astúcia, Empatia, Sorte); o save de antes da entrada aceita os seis de antes. A REGRA DOS DOZE
    vale no save com o marco mundo.oculto['entrada/atributos'] (doze(E)): o evento "entrada" do `atributos.py entrada`, ou o mundo que o gera.py faz. Sem o marco, nada novo vale.
    ['pessoa', id, 'treino_at.X', 'soma', n] (o TREINO de um atributo, no evento do ato que treina; só na regra dos doze, em quem vive)
    · ['pessoa', id, 'atributos.X', 'uso', n] (o PONTO DO USO: o treino paga o custo do valor de agora, ponto a ponto, até 100; conta em marca.uso;
      o evento que deixa o treino no custo sem o ponto é recusado) · ['pessoa', id, 'atributos.X', 'poe', v] também na entrada (só os seis novos, a quem não os tem)
    · o teste rolado (teste.rola) treina o atributo dele: o treino vai no próximo evento (E['_uso']); o teste solto do `teste.py`, num evento "mestre" dele
"""
import copy, hashlib, json, os, random, sys
import tabelas as T
import tabelas_mundo as M
import tabelas_bichos as TB
import tabelas_talento as TT
import tabelas_atributos as TA
import ganchos as G      # (variedade)

AQUI = os.path.dirname(os.path.abspath(__file__))
ARQS = ('relogio', 'lugares', 'gente', 'itens', 'turno', 'mundo')        # mundo: o arquivo da etapa final (ausente no save antigo: o mundo vazio)
PARTES_VESTE = ('arma', 'arma2', 'escudo', 'veste', 'foco', 'pescoco')
TIPOS_ITEM = ('arma', 'armadura', 'escudo', 'nucleo', 'foco', 'amuleto', 'elixir', 'escrito', 'gazua', 'chave', 'ferramenta', 'outro')      # os tipos do Livro de Itens (foco a escrito: etapa da magia; gazua e chave: etapa 4b) · (variedade) 'outro': a obra que não se veste nem serve à bancada (o prego cego, o vaso, a estaca, a soleira: elementos_var.peca)
USO_DO_TIPO = dict(arma='arma', arma2='arma', escudo='escudo', veste='armadura', foco='foco', pescoco='amuleto')     # onde cada uso pede que tipo de peça
COM_ENCANTO = ('arma', 'armadura', 'escudo')        # as peças que levam encanto (o foco e o amuleto já são magia)
TALENTO_EVENTOS = ('gera', 'mestre', 'talento')     # só nestes eventos se grava o talento e o dom (o talento já rolado, só em "mestre")


def pasta(): return os.environ.get('MOTOR10_MUNDO') or os.path.join(AQUI, 'mundo')


# ---------- ler e gravar ----------
_TRAVAS = {}
TRAVA_ESPERA = 20       # segundos que um comando espera o outro acabar de gravar
def trava(p=None):
    """(o conserto 3) DOIS COMANDOS NÃO GRAVAM AO MESMO TEMPO: o comando pega a trava do save ao abrir e fica com ela até acabar. O segundo espera até 20 segundos; se o primeiro
    não acaba, sai com uma frase e NADA muda. A trava é a própria pasta do save (nenhum arquivo nasce) e some sozinha se o comando morrer. As provas não travam (rodam em rascunho,
    e abrem o mesmo mundo por dentro e por comando)."""
    p = os.path.realpath(p or pasta())
    if p in _TRAVAS or os.path.basename(sys.argv[0] or '').startswith(('provas', 'estresse')) or os.environ.get('MOTOR10_SEM_TRAVA'): return
    try: import fcntl, time
    except ImportError: return                              # sem fcntl (fora do Linux e do Mac), o motor segue sem a trava
    if not os.path.isdir(p): return
    f = os.open(p, os.O_RDONLY); t0 = time.time()           # a trava é a própria pasta do save: nenhum arquivo nasce
    while True:
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); break
        except OSError:
            if time.time() - t0 > float(os.environ.get('MOTOR10_TRAVA_ESPERA') or TRAVA_ESPERA): sys.exit('OUTRO COMANDO ESTÁ MEXENDO NESTE SAVE agora (dois comandos não gravam ao mesmo tempo). Espere ele acabar e rode de novo. Nada mudou.')
            time.sleep(0.2)
    _TRAVAS[p] = f


def _le_json(arq):
    """(o conserto 3) o arquivo do save, lido com a recusa em português: o que falta, o que não abre e o que veio quebrado mandam ao `confere.py`"""
    nome = os.path.basename(arq)
    try: return json.load(open(arq, encoding='utf-8'))
    except FileNotFoundError: sys.exit(f'falta o arquivo {nome} no save ({os.path.dirname(arq)}). Rode `python3 confere.py` para conferir, e `python3 confere.py conserta` para refazê-lo a partir do registro de eventos. Nada mudou.')
    except (ValueError, UnicodeDecodeError) as x: sys.exit(f'o arquivo {nome} do save está quebrado (não dá para ler: {str(x)[:80]}). Rode `python3 confere.py` para conferir, e `python3 confere.py conserta` para refazê-lo a partir do registro de eventos. Nada mudou.')
    except OSError as x: sys.exit(f'não consegui abrir o arquivo {nome} do save ({x.strerror or x}). Nada mudou.')


def le_eventos(desde=0, arq=None):
    """(o conserto 3) os eventos do registro com id maior que `desde`. A ÚLTIMA linha cortada (o comando morreu no meio da escrita) não derruba a leitura: fica de fora, com um aviso
    que manda ao `confere.py conserta`. Linha quebrada NO MEIO do arquivo é recusa."""
    arq = arq or os.path.join(pasta(), 'eventos.jsonl')
    if not os.path.exists(arq): return []
    try: linhas = open(arq, encoding='utf-8', errors='replace').read().splitlines()
    except OSError as x: sys.exit(f'não consegui abrir o registro de eventos ({x.strerror or x}). Nada mudou.')
    out = []
    for i, l in enumerate(linhas):
        if not l.strip(): continue
        try: e = json.loads(l)
        except ValueError:
            if i == len(linhas) - 1: print('ATENÇÃO: a última linha do registro de eventos veio cortada. Rode `python3 confere.py conserta`.', file=sys.stderr); break
            sys.exit(f'o registro de eventos está quebrado na linha {i + 1} (de {len(linhas)}). Rode `python3 confere.py`. Nada mudou.')
        if e.get('id', 0) > desde: out.append(e)
    return out


def _erro_em_portugues(tipo, x, tb):
    """(o conserto 3) o erro de ARQUIVO sai em português, sem a pilha do Python; o defeito de programa mostra a pilha, com uma frase antes"""
    if issubclass(tipo, (json.JSONDecodeError, UnicodeDecodeError)): print(f'um arquivo do save está quebrado (não dá para ler: {str(x)[:100]}). Rode `python3 confere.py` para conferir e `python3 confere.py conserta` para consertar. Nada foi gravado por este comando.', file=sys.stderr); sys.exit(1)
    if issubclass(tipo, FileNotFoundError): print(f'falta um arquivo: {getattr(x, "filename", None) or x}. Se é do save, rode `python3 confere.py`. Nada foi gravado por este comando.', file=sys.stderr); sys.exit(1)
    if issubclass(tipo, PermissionError): print(f'sem permissão para abrir ou gravar: {getattr(x, "filename", None) or x}. Nada foi gravado por este comando.', file=sys.stderr); sys.exit(1)
    if issubclass(tipo, OSError): print(f'erro de arquivo ou de disco: {x.strerror or x}' + (f' ({x.filename})' if getattr(x, 'filename', None) else '') + '. Se o disco encheu, libere espaço. Depois rode `python3 confere.py`.', file=sys.stderr); sys.exit(1)
    print('DEFEITO DO MOTOR (erro de programa, não de arquivo). O save em disco é o de antes deste comando. Mostre ao programador o que vem abaixo:', file=sys.stderr)
    sys.__excepthook__(tipo, x, tb)
if not os.path.basename(sys.argv[0] or '').startswith(('provas', 'estresse')): sys.excepthook = _erro_em_portugues


def carrega():
    p = pasta()
    if not os.path.exists(os.path.join(p, 'relogio.json')) and not os.path.exists(os.path.join(p, 'eventos.jsonl')): sys.exit(f'não há mundo em {p} (falta o relogio.json)')
    trava(p)
    E = {k: _le_json(os.path.join(p, k + '.json')) for k in ARQS if k != 'mundo' or os.path.exists(os.path.join(p, k + '.json'))}
    E.setdefault('mundo', {})                               # o save de antes da etapa final não tem o mundo.json: o mundo vazio
    E['_novos'] = []
    __import__('tempero').registra(E)                       # (a segunda leva) os feitiços que o mundo inventou entram no catálogo
    __import__('evolui').registra(E)                        # (a equipe, evolui) as tranças de quem as fez neste mundo entram no catálogo
    da_etapa_registra(E)      # (variedade)
    return E


_OLHA = [None]      # (variedade) o mundo aberto: é dele que o nome na tela tira quem olha
def da_etapa(nome):      # (variedade)
    """(variedade) o módulo da etapa (ganchos.MODULOS), se ele já existe; senão None"""
    G.carrega(); return sys.modules.get(nome)      # (variedade)


def da_etapa_registra(E):      # (variedade)
    """(variedade) o mundo que se abre (ou que acaba de receber o marco): quem olha o nome dos bens, o marco na conta das vagas (arvore.registra), e os módulos da etapa com `registra(E)` (as leis: ganchos.py, regra 6)"""
    _OLHA[0] = E; __import__('arvore').registra(E)      # (variedade)
    G.registra(E)      # (variedade)


def _sinal_de(E, it):      # (variedade)
    f = getattr(da_etapa('oficina_viva'), 'sinal_de', None) if G.vale(E) else None; return f(E, it.get('id')) if f else None      # (variedade)


def raspada(E, it): return _sinal_de(E, it) == 'nenhum'      # (variedade) o sinal foi raspado: ninguém liga a peça a quem a fez, nem pelo feito_por


def sinal(E, it):      # (variedade)
    """(variedade) o id de quem o sinal na peça diz que a fez, ou None: oficina_viva.sinal_de fala antes do sinete ('nenhum', o sinal raspado, cala o sinete; 'segundo' não diz de quem é)"""
    s = _sinal_de(E, it)      # (variedade)
    return it.get('sinete') if s is None else s if s in E['gente'] else None      # (variedade)


def boca(E, d):      # (variedade)
    """(variedade) a sala por onde o grupo da descida d entrou e por onde sai: a `entrada` da masmorra, ou a outra boca (d['boca'], que só a área 13 escreve; terras.boca(E, mid, k) diz a sala dela)"""
    k = d.get('boca'); f = getattr(da_etapa('terras'), 'boca', None) if k not in (None, 'a') and G.vale(E) else None      # (variedade)
    return (f(E, d['masmorra'], k) if f else None) or E['lugares'][d['masmorra']].get('entrada')      # (variedade)


def nas_arcas(E):      # (variedade)
    """(variedade) a prata guardada fora das bolsas e dos caixas (a arca da oficina): conta na prata do mundo"""
    m = da_etapa('oficina_viva') if G.vale(E) else None; f = getattr(m, 'nas_arcas', None); return (f(E) or 0 if f else 0) + (sum(o.get('enterrada') or 0 for o in (E['itens'].get('obras') or {}).values()) if G.vale(E) else 0)      # (variedade) e a que está enterrada sob a bigorna, com a obra


def grava(E):
    """escreve o estado inteiro (cada arquivo de uma vez, por troca) e junta os eventos novos ao histórico"""
    p = pasta(); trava(p)
    if os.path.basename(sys.argv[0] or '').startswith(('provas', 'estresse')) and os.path.realpath(p) == os.path.realpath(os.path.join(AQUI, 'mundo')):      # (o Mestre) a trava do save: uma prova que esquecia o rascunho gravava o mundo dela por cima do do jogador
        sys.exit('UMA PROVA NÃO GRAVA NO MUNDO DO JOGADOR: rode-a num rascunho (MOTOR10_MUNDO). Nada foi gravado.')
    os.makedirs(p, exist_ok=True); E.setdefault('mundo', {})
    if (x := mortes(E)): E['turno'].setdefault('notas', []).extend(x)      # (variedade)
    ditas = f(E) if G.vale(E) and (f := getattr(da_etapa('materiais'), 'na_hora', None)) else []      # (variedade) o que as peças cobraram neste ato, e o que chegou de novo: dito uma vez, com o ato já gravado
    guarda_dados(E)      # (o conserto 2) cada dado e cada resposta do jogador, para sempre
    for k in ARQS:
        if k == 'mundo' and not E['mundo'] and not os.path.exists(os.path.join(p, 'mundo.json')): continue      # o save antigo segue sem o arquivo novo enquanto o mundo estiver vazio
        tmp = os.path.join(p, k + '.json.tmp')
        json.dump(E[k], open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        os.replace(tmp, os.path.join(p, k + '.json'))
    if E['_novos']:
        with open(os.path.join(p, 'eventos.jsonl'), 'a', encoding='utf-8') as f:
            for ev in E['_novos']: f.write(json.dumps(ev, ensure_ascii=False) + '\n')
        E['_novos'] = []
    for x in ditas: print(G.limpa(x))      # (variedade)


def guarda_dados(E):
    """(o conserto 2) O LIVRO DOS DADOS: `dados.jsonl`, no save, só cresce. Cada dado rolado (teste solto, fala, prova, obra) e cada resposta do jogador entram uma vez, na hora
    em que o comando grava; o `fecha` limpa o caderno do turno, e o livro fica. O dado oculto entra com a marca `oculto` (é do Mestre). Se o relógio de eventos do save aparece
    MENOR do que o da última linha do livro, o save foi voltado: entra uma linha "VOLTOU" (REGRAS 53.2: save não se volta para rolar de novo)."""
    t = E.get('turno') or {}; d0 = t.get('dados_no_livro', 0); r0 = t.get('resp_no_livro', 0); dados = t.get('dados') or []; resp = t.get('respondidas') or []
    novas = [dict(tipo='dado', turno=t.get('n'), ev=E['relogio'].get('eventos'), **r) for r in dados[d0:]] + [dict(tipo='resposta', turno=t.get('n'), dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], ev=E['relogio'].get('eventos'), n=r.get('n'), pergunta=r.get('texto'), cod=r.get('cod'), opcao=r.get('opcao')) for r in resp[r0:]]
    if not novas: return
    arq = os.path.join(pasta(), 'dados.jsonl'); ult = None
    if os.path.exists(arq):
        with open(arq, 'rb') as f:
            f.seek(0, 2); tam = f.tell(); f.seek(max(0, tam - 8192)); fim = f.read().decode('utf-8', 'ignore').strip().splitlines()
        try: ult = json.loads(fim[-1]) if fim else None
        except ValueError: ult = None
    with open(arq, 'a', encoding='utf-8') as f:
        if ult and isinstance(ult.get('ev'), int) and isinstance(E['relogio'].get('eventos'), int) and E['relogio']['eventos'] < ult['ev']:
            f.write(json.dumps(dict(tipo='VOLTOU', turno=t.get('n'), dia=E['relogio']['dia'], ev=E['relogio']['eventos'], era=ult['ev'], texto='o save apareceu mais velho do que o livro dos dados: alguém voltou o save'), ensure_ascii=False) + '\n')
            print('ATENÇÃO: o save está mais velho do que o livro dos dados (dados.jsonl). Save não se volta para rolar de novo (REGRAS 53.2): ficou registrado.')
        for x in novas: f.write(json.dumps(x, ensure_ascii=False) + '\n')
    t['dados_no_livro'] = len(dados); t['resp_no_livro'] = len(resp)


MAO_CAMPOS = dict(moedas='prata', nivel='nível', pv='vida (PV)', experiencia='experiência')
def mao_antes(E, ef):
    """(o conserto 2) o que a pessoa tinha antes de a mão do Mestre mexer: {pid: {campo: valor}}"""
    return {x[1]: {c: E['gente'][x[1]].get(c) for c in MAO_CAMPOS} for x in ef if x[:1] == ['pessoa'] and len(x) > 2 and x[1] in E['gente']}
def mao_diz(E, ef, antes):
    """(o conserto 2) as frases DO MESTRE: a quantia em prata, nível, vida e experiência de cada pessoa tocada, e cada peça que nasceu, mudou de dono ou mudou"""
    L = []
    for pid, a in antes.items():
        p = E['gente'].get(pid) or {}
        for c, nome in MAO_CAMPOS.items():
            v0, v1 = a.get(c), p.get(c)
            if isinstance(v0, (int, float)) and isinstance(v1, (int, float)) and v0 != v1: L.append(f"{nome} de {p.get('nome', pid)}: {v1 - v0:+g} (de {v0:g} para {v1:g})".replace('-', '−'))
    for x in ef:
        if x[:1] != ['item']: continue
        if x[1:2] == ['nasce'] and len(x) > 2 and isinstance(x[2], dict): L.append(f"peça nova: {x[2].get('nome') or x[2].get('tipo')}" + (f" (de {E['gente'][x[2]['dono']]['nome']})" if x[2].get('dono') in E['gente'] else ''))
        elif len(x) >= 5:
            it = E['itens']['itens'].get(x[1]) or {}; val = E['gente'][x[4]]['nome'] if x[2] == 'dono' and x[4] in E['gente'] else x[4]
            L.append(f"peça {x[1]} ({it.get('nome', 'sumiu')}): {x[2]} {x[3]} {json.dumps(val, ensure_ascii=False) if not isinstance(val, str) else val}")
        else: L.append('peça: ' + json.dumps(x[1:], ensure_ascii=False))
    return L


def novo(semente=1):
    """um estado vazio (o gerador e as provas partem daqui)"""
    E = dict(relogio=dict(semente=semente, dia=1, bloco=2, eventos=0), lugares={}, gente={}, itens=dict(seq=0, itens={}, oseq=0, obras={}),      # (variedade)
                turno=dict(n=1, aberto=dict(dia=1, bloco=2), dados=[], lutas=[], perguntas=[], respondidas=[], notas=[]), mundo={}, _novos=[])
    da_etapa_registra(E); return E      # (variedade)


# ---------- o tempo e o acaso do mundo ----------
def agora(E): return (E['relogio']['dia'] - 1) * M.BLOCOS_DIA + E['relogio']['bloco']        # blocos desde o começo do mundo
def estacao(E): return M.ESTACOES[((E['relogio']['dia'] - 1) % M.ANO) // M.ESTACAO]
def quando(E):
    r = E['relogio']; return f"Dia {r['dia']}, {M.BLOCOS[r['bloco']]} ({r['bloco'] * M.BLOCO_HORAS}h) · {estacao(E)}"


def sorte(E, chave):
    """o acaso do MUNDO (não o dado do jogador): sai da semente, do dia, do bloco e de uma chave. Mesma semente, mesmo mundo; nunca se rola de novo."""
    r = E['relogio']; h = hashlib.sha256(f"{r['semente']}|{r['dia']}|{r['bloco']}|{chave}".encode()).digest()
    return random.Random(int.from_bytes(h[:8], 'big'))


ENTRADAS = {'1a': 'a faixa da forja e os efeitos de ferramenta (a parte 2). Nada a converter: a peça de antes, sem teto_efeitos, usa o da categoria, '
                  'e as duas peças com efeito de hoje cabem nos tetos novos',
            '1b': 'a base da luta e os efeitos de item (a parte 2). O devolve fixo vira o % da categoria; o sangra vira a Sangria Comum (na peça Comum, a chave nova; acima, fica o de antes); o derruba segue, e entra no calejo de pernas; '
                  'o critico_19 fica na peça que já o tem (a resposta 2a: o que nasceu, nasceu); as armas e armaduras da 1a escolhem do catálogo de luta',
            '2': 'as habilidades e o teste de fala (a parte 2). Os rivais e os nomeados vivos recebem, pela semente, as habilidades que a mão e a vida explicam; o personagem, nenhuma (a primeira nasce em cena)',
            '3': 'os dons e o nível (a parte 2, a variante A). A gente viva recebe, pela semente, os vícios de ofício e as alcunhas (e a jura, em 1 de cada 100 dos que lutam); o personagem, o vício do caminho em que é Treinado; '
                 'todos começam com experiência 0 no nível que têm (o que já fizeram não conta para trás); os feitos primeiros que a crônica fecha entram no mundo'}      # (DESENHO 9.5) o evento de ENTRADA de cada fase, no mesmo commit dela


def entrada(E, fase):
    """(a parte 2, DESENHO 9.5) o evento de ENTRADA da fase: o marco, no save, de quando a regra dela passou a valer (mundo.oculto['entrada/FASE'] = o dia; no oculto, e não no
    meta, porque o meta diz se o mundo tem região). A fase que converte algo junta aqui os efeitos dela; a 1a não converte nada. Uma vez só: a segunda não muda nada e não
    entra no registro (devolve None)."""
    if fase not in ENTRADAS: sys.exit(f'não há entrada da fase "{fase}" (as que há: {", ".join(ENTRADAS)})')
    if ((E.get('mundo') or {}).get('oculto') or {}).get(f'entrada/{fase}') is not None: return None
    ef = [['mundo', 'oculto', f'entrada/{fase}', 'poe', E['relogio']['dia']]]
    if fase == '1b': ef += converte_1b(E)
    if fase == '2':
        import habilidade
        ef += habilidade.entrada(E)
    if fase == '3':
        import dons
        ef += dons.entrada(E)
    ev = aplica(E, 'entrada', ef, texto=f'a entrada da fase {fase}: {ENTRADAS[fase]}')
    if fase == '3' and ev:                                  # (9.5) o dom raro de quem já existe: o evento "talento", logo depois (rolagem oculta, pela semente; rolar de novo não muda nada)
        import dons
        ev = dict(ev, talento=dons.talento(E))              # (uma cópia: o evento do registro fica como foi gravado)
    return ev


def converte_1b(E):
    """(a parte 2, fase 1b; DESENHO 3.7) o que a entrada da 1b converte nas peças do mundo, efeito por efeito (o marco da entrada vai antes, no mesmo evento: daí a validação já
    é a nova): o `devolve N` fixo vira o Devolve (o % da categoria); o `sangra` vira a SANGRIA COMUM (3.7.3: a ferida sangra 5 rodadas): na peça Comum, a chave `sangria`, que é
    isso mesmo; na peça acima da Comum a chave `sangria` daria a Sangria da categoria dela (os filetes, mais forte que o de antes), e por isso o `sangra` FICA, como o critico_19:
    é a Sangria Comum de antes, na peça que já o tem, e nenhuma peça nova o ganha. O `derruba` segue como está (a luta o põe no calejo de pernas); o `critico_19` fica (a
    resposta 2a). A peça Comum que já tinha os dois (o sangra e a Sangria) perde só o de antes."""
    ef = []
    for iid, it in sorted(E['itens']['itens'].items()):
        efs = [e for e in it.get('efeitos') or [] if isinstance(e, dict)]; tem_ = {e.get('chave') for e in efs}
        for e in efs:
            if e.get('chave') == 'devolve' and 'valor' in e: ef += [['item', iid, 'efeito', 'tira', 'devolve'], ['item', iid, 'efeito', 'junta', {'chave': 'devolve'}]]
            elif e.get('chave') == 'sangra' and it.get('cat') == 0:
                ef.append(['item', iid, 'efeito', 'tira', 'sangra'])
                if 'sangria' not in tem_: ef.append(['item', iid, 'efeito', 'junta', {'chave': 'sangria'}])
        if ef and ef[-1][1] == iid: ef.append(['item', iid, 'historia', 'junta', f"Dia {E['relogio']['dia']}: a regra nova da luta (a fase 1b) converteu os efeitos de antes"])
    return ef


def legado_1b(E):
    """(a transição da fase 1b, DESENHO 3.7 e 9.5) a validação ainda aceita os efeitos de antes que a entrada converte (o devolve fixo, o sangra da peça Comum)? Até o evento de
    entrada da 1b (o critico_19 e o sangra acima da Comum ficam sempre, só na peça que já os tem)"""
    return ((E.get('mundo') or {}).get('oculto') or {}).get('entrada/1b') is None


def doze(E):
    """(a etapa dos atributos) este save vive pela regra dos doze? (o marco mundo.oculto['entrada/atributos']: a entrada, ou o mundo que o gera.py fez desde a etapa).
    Sem o marco, tudo segue como antes: os seis novos se leem 50, o ponto do nível vai ao par, ninguém ganha uso."""
    return ((E.get('mundo') or {}).get('oculto') or {}).get(TA.MARCO) is not None


def sorte_fixa(E, chave):
    """o acaso do mundo que NÃO muda com o dia (a parte 2, fase 1a: o jeito de um ferreiro, a ordem dos efeitos de uma peça): sai só da semente e da chave.
    Mesma semente, mesma escolha, em qualquer dia (o `sorte` de cima muda a cada bloco: o jeito de uma pessoa não pode mudar)."""
    h = hashlib.sha256(f"{E['relogio']['semente']}|{chave}".encode()).digest()
    return random.Random(int.from_bytes(h[:8], 'big'))


def eu(E):
    """o id do personagem do jogador"""
    return next((k for k, p in E['gente'].items() if p.get('jogador')), None)


# ---------- (a equipe, acertos) os argumentos de um comando: uma frase por erro, nunca um erro de programa na mesa ----------
def pessoa_dita(E, pid=None):
    """a pessoa do `quem=ID` (sem ele, o personagem; `eu` é o personagem de hoje, e não o morto que tem este id); a que não existe é recusada com uma frase"""
    pid = (eu(E) if pid == 'eu' else None) or pid or eu(E) or sys.exit(falta_pessoa(None))      # (a equipe, o jogador de ofício)
    return pid if pid in E['gente'] else sys.exit(falta_pessoa(pid) + '. Nada mudou.')


def falta_pessoa(pid):
    """a frase de quem não está no mundo; sem id nenhum, é o personagem que ainda não nasceu (entre um e outro, cada comando dizia `não há a pessoa "None"`); escrito o nome em vez do id, a frase diz o id (`gente.py ver Rosa`)"""
    if not pid: return 'não há personagem em jogo: `turno.py abre` mostra a criação. Nada mudou.'
    import magia; raso = lambda t: magia._sem_acento(str(t)).strip()
    try: ids = [i for i, p in json.load(open(os.path.join(pasta(), 'gente.json'), encoding='utf-8')).items() if raso(p.get('nome')) == raso(pid)]
    except (OSError, ValueError, AttributeError): ids = []
    return f'não há a pessoa "{pid}"' + (f" (quem tem esse nome é {', '.join(f'`{i}`' for i in ids)})" if ids else '')


def eu_dito(E, pos, op):
    """(a equipe, feitiços) "eu", no meio de uma ordem (`tratar eu`, `alvo=eu`), é o personagem do jogador, e não o primeiro do save: o id de quem nasce depois é eu_2, eu_3..."""
    k = eu(E) or 'eu'; return pos[:1] + [k if x == 'eu' else x for x in pos[1:]], {n: k if v == 'eu' else v for n, v in op.items()}


def numero_dito(txt, o_que, de=0, ate=None):
    """o número inteiro escrito num comando, de `de` a `ate`; o que não é número, ou não cabe, é recusado com uma frase"""
    try: n = int(str(txt).strip())
    except (TypeError, ValueError): n = None
    if n is None or n < de or (ate is not None and n > ate): sys.exit(f'{o_que}: um número inteiro' + (f', de {de} a {ate}' if ate is not None else f', {de} ou mais') + f' (veio "{txt}"). Nada mudou.')
    return n


# ---------- onde a pessoa está, e o arquivo de uma luta ----------
def fora(E, pid):
    """o lugar onde a pessoa está, se SAIU do lugar onde mora: o ermo da saída de caça ou de coleta (marca.caca), ou a sala da descida aberta (marca.masmorra,
    etapa 4b: a sala de quem comanda); senão None"""
    s = (E['gente'][pid].get('marca') or {}).get('caca')
    if isinstance(s, dict) and s.get('ermo') in E['lugares']: return s['ermo']
    d = descida(E, pid)
    if d: return d['sala']
    if (x := preso_ou_sumido(E, pid)): return x[1]      # (variedade)
    v = viagem(E, pid)
    return v['estrada'] if v else None


def preso_ou_sumido(E, pid):      # (variedade)
    """(variedade) ('cativo' ou 'some', o lugar) de quem alguém prendeu (marca.cativo) ou de quem saiu do mundo por uns dias (marca.some), se o lugar existe; senão None"""
    m = E['gente'][pid].get('marca') or {}      # (variedade)
    return next(((k, m[k]['onde']) for k in ('cativo', 'some') if isinstance(m.get(k), dict) and m[k].get('onde') in E['lugares'] and G.vale(E)), None)      # (variedade)


def viajante(E, pid):
    """o id de quem comanda a viagem aberta em que a pessoa está (ela mesma, se comanda), ou None (etapa final: marca.viagem; quem vai junto tem {"de": quem comanda})"""
    p = E['gente'].get(pid) if isinstance(pid, str) else None
    v = (p.get('marca') or {}).get('viagem') if isinstance(p, dict) and isinstance(p.get('marca'), dict) else None
    if not isinstance(v, dict): return None
    if v.get('de') is None: return pid if isinstance(E['lugares'].get(v.get('estrada')), dict) else None
    q = E['gente'].get(v['de']) if isinstance(v['de'], str) else None
    vq = (q.get('marca') or {}).get('viagem') if isinstance(q, dict) and isinstance(q.get('marca'), dict) else None
    return v['de'] if isinstance(vq, dict) and vq.get('de') is None and isinstance(E['lugares'].get(vq.get('estrada')), dict) else None


def viagem(E, pid):
    """a viagem aberta em que a pessoa está: o registro de quem comanda (marca.viagem: "estrada", "sai", "para", "feitos", "longe", "com", "fase"...), ou None"""
    k = viajante(E, pid)
    return E['gente'][k]['marca']['viagem'] if k else None


def quem_desce(E, pid):
    """o id de quem comanda a descida aberta em que a pessoa está (ela mesma, se comanda), ou None (etapa 4b: marca.masmorra; quem vai junto tem {"de": quem comanda})"""
    p = E['gente'].get(pid) if isinstance(pid, str) else None
    d = (p.get('marca') or {}).get('masmorra') if isinstance(p, dict) and isinstance(p.get('marca'), dict) else None
    if not isinstance(d, dict): return None
    if d.get('de') is None: return pid if d.get('sala') in E['lugares'] else None
    q = E['gente'].get(d['de']) if isinstance(d['de'], str) else None
    dq = (q.get('marca') or {}).get('masmorra') if isinstance(q, dict) and isinstance(q.get('marca'), dict) else None
    return d['de'] if isinstance(dq, dict) and dq.get('de') is None and dq.get('sala') in E['lugares'] else None


def descida(E, pid):
    """a descida aberta em que a pessoa está: o registro de quem comanda (marca.masmorra: "masmorra", "sala", "com", "ordem", "lances", "luz", "fase", "luta"...), ou None"""
    k = quem_desce(E, pid)
    return E['gente'][k]['marca']['masmorra'] if k else None


def o_aberto(E, pid, senao):
    """(a equipe, acertos) o que a pessoa tem aberto fora de casa, com o comando que serve ali (quem estava na estrada ouvia `caca.py sair`, que se recusava); sem nada aberto, `senao`"""
    if viajante(E, pid): return 'está na viagem: `viagem.py ver`'
    if quem_desce(E, pid): return 'está na descida: `masmorra.py ver`'
    return 'está na saída: `caca.py ver`' if (E['gente'][pid].get('marca') or {}).get('caca') else getattr(da_etapa('terras'), 'aberto_diz', lambda *a: None)(E, pid) or senao      # (variedade) o lugar com regra que tem a porta dele


def onde(E, pid): return fora(E, pid) or E['gente'][pid]['lugar']          # onde o corpo está agora: no ermo da saída, ou no lugar onde mora
def em(E, lid): l = E['lugares'][lid]; return l.get('em', 'em ' + l['nome'])
def de(E, lid):
    """o lugar depois de "de", com a contração do artigo do nome: "da Vila de Prova", "do Mato", "de Pedra Rasa\""""
    return de_nome(E['lugares'][lid]['nome'])


def ao_nome(n):      # (variedade)
    """(variedade) um nome depois de "a", com a contração do artigo, se ele vem com artigo: "à Portela das Velas", "ao Batente", "a Pedra Rasa\""""
    art, _, resto = n.partition(' '); return {'a': 'à ', 'o': 'ao ', 'as': 'às ', 'os': 'aos '}[art] + resto if art in ('a', 'o', 'as', 'os') and resto else 'a ' + n      # (variedade)


def de_nome(n):
    """um nome depois de "de", com a contração do artigo, se ele vem com artigo: "da Espada do Guardião", "do Mato", "de Pedra Rasa", "de amuleto Comum\""""
    art, _, resto = n.partition(' ')
    return {'a': 'da ', 'o': 'do ', 'as': 'das ', 'os': 'dos '}[art] + resto if art in ('a', 'o', 'as', 'os') and resto else 'de ' + n


def morte_diz(E, p):
    m = p.get('morte') or {}
    return f"morreu no Dia {m['dia']}, {em(E, m['onde'])}" if m.get('onde') in E['lugares'] else 'já morreu'


def de_morto(it):
    """esta peça solta ficou com o corpo de alguém que morreu? Devolve o id do morto (a marca `corpo`), True se só a história o diz (save antigo), ou None"""
    if not it.get('solto') or it.get('dono'): return None
    return it.get('corpo') or (True if 'ficou com o corpo de' in ''.join((it.get('historia') or [])[-1:]) else None)


def junto(E, lid):
    """A PARTE DO ESTOQUE QUE FICOU JUNTO DO CORPO de quem morreu numa sala de masmorra (`do_morto`): {bem: quanto}. Está no estoque (a prata do mundo a conta),
    mas não é tesouro: não muda de mão sozinha (cena do Mestre). Fora da sala, nada (no ermo o estoque inteiro é o chão; na vila, o povo fica com ela)"""
    l = E['lugares'].get(lid) or {}; est = l.get('estoque') or {}
    return {b: min(q, est.get(b, 0)) for b, q in (l.get('do_morto') or {}).items() if _num(q) and q > 0 and _num(est.get(b, 0)) and est.get(b, 0) > 0}


def livre(E, lid):
    """o estoque do lugar sem a parte que ficou junto do corpo de um morto (junto): {bem: quanto}, só o que é mais que zero. É o que se pega"""
    est = (E['lugares'].get(lid) or {}).get('estoque') or {}; j = junto(E, lid)
    return {b: q - j.get(b, 0) for b, q in est.items() if _num(q) and q - j.get(b, 0) > 0}


def nome_bem(b, p=None):      # (variedade) p: a pessoa que olha; na falta, a do jogador
    """o nome de um bem como vai à mesa: a matéria com a categoria por extenso ("couro Comum", "madeira Rara", e não a chave "couro:0"); os outros bens, como são"""
    if (x := _nome_proprio(b, p)): return x      # (variedade)
    from itens import FEM
    n, c = M.le_materia(b)
    if c is None or not 0 <= c < len(T.CATS): return b
    if n in M.POCOES: nm = M.POCOES[n]; return f"{nm} {(FEM if nm.split()[0].endswith(('a', 'ção')) else T.CATS)[c]}"      # "poção de cura Comum", "antídoto Raro"
    if n in M.PEDRAS: return f"pedra de {T.nome_feitico(M.PEDRAS[n])} {FEM[c]}"      # (a conferência) "pedra de bola de fogo", e não a chave "bola-de-fogo"
    return f"{n} {(FEM if n.endswith('a') else T.CATS)[c]}"


def _nome_proprio(b, p=None):      # (variedade)
    """(variedade) o nome da matéria de nome próprio para quem olha: materiais.nome_na_tela(b, p) → o texto, ou None (o bem de sempre). p = o registro da pessoa; sem p, o do jogador do
    mundo aberto (estado.carrega o guarda); sem ninguém, p vai None, e o módulo diz o que se vê"""
    f = getattr(da_etapa('materiais'), 'nome_na_tela', None); E = _OLHA[0]      # (variedade)
    if f is None or (E is not None and not G.vale(E)): return None      # (variedade)
    return f(b, p if p is not None or E is None else E['gente'].get(eu(E)))      # (variedade)


def num(n): return f'{n:g}'.replace('.', ',')       # o número à mesa: sem casa decimal à toa, com vírgula (1,5 dia de repouso)


def tantos(n, um, muitos=None):
    """o número com a palavra no singular ou no plural: "1 bloco", "3 blocos", "2 ações" (tantos(2, 'ação', 'ações'))"""
    return f"{n:g} {um if n == 1 else (muitos or um + 's')}"


# ---------- a luta aberta tranca o mundo ----------
def luta_aberta(E):
    """o arquivo (como o save o guarda) da luta que está aberta no caderno do turno, ou None"""
    return next((l['arq'] for l in E['turno'].get('lutas', []) if not l.get('fim')), None)


def luta_diz(E):
    """a frase da tranca (ou None, se não há luta aberta): há uma luta aberta, o mundo não anda, e é assim que ela acaba ou se solta"""
    arq = luta_aberta(E)
    if not arq: return None
    dono = next((k for k, p in E['gente'].items() if isinstance(p, dict) and isinstance((p.get('marca') or {}).get('caca'), dict) and p['marca']['caca'].get('luta') == arq), None)
    desce = None if dono else next((k for k, p in E['gente'].items() if isinstance(p, dict) and isinstance((p.get('marca') or {}).get('masmorra'), dict) and p['marca']['masmorra'].get('luta') == arq), None)
    anda = None if dono or desce else next((k for k, p in E['gente'].items() if isinstance(p, dict) and isinstance((p.get('marca') or {}).get('viagem'), dict) and p['marca']['viagem'].get('luta') == arq), None)
    quem = f' quem={dono or desce or anda}' if (dono or desce or anda) and (dono or desce or anda) != eu(E) else ''
    if anda: acaba, solta = f'`viagem.py luta "Nome: ordem"{quem}`', f'`viagem.py larga "por quê"{quem}`'
    elif desce: acaba, solta = f'`masmorra.py luta "Nome: ordem"{quem}`', f'`masmorra.py larga "por quê"{quem}`'
    elif dono: acaba, solta = f'`caca.py luta "Nome: ordem"{quem}`', f'`caca.py larga "por quê"{quem}`'
    else: acaba, solta = f'`ato.py luta roda {arq} "Nome: ordem"`', f'`ato.py luta larga {arq} "por quê"`'
    return f"há uma luta aberta ({arq}): enquanto ela não acabar, nada mais anda no mundo. Para seguir a luta: {acaba}. Se o arquivo se perdeu ou a cena mudou, o Mestre a solta: {solta}."


def sem_luta(E):
    """recusa, com a frase, se há luta aberta no mundo: todo ato que grava chama isto ANTES de cobrar ou rolar qualquer coisa"""
    t = luta_diz(E) or __import__('sombra').tranca(E)      # (a equipe, sombra) a guarda segura quem foi pego com a mão na bolsa: antes de qualquer ato, a multa ou o cepo (e, antes dela, a pergunta do Casaco Vazio)
    if t: sys.exit(t)


def _nota_da_luta(E, efeitos):
    """os efeitos são só a nota da saída de caça (ou da descida, etapa 4b) dizendo que ela está NAQUELA luta aberta? (é o que se escreve logo ao abrir a luta: não mexe em tempo, prata nem peça)"""
    abertas = [l['arq'] for l in E['turno'].get('lutas', []) if not l.get('fim')]
    return bool(efeitos) and all(isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] in ('marca.caca', 'marca.masmorra', 'marca.viagem') and ef[3] == 'poe' and isinstance(ef[4], dict)
                                 and ef[4].get('fase') == 'luta' and ef[4].get('luta') in abertas for ef in efeitos)


def _livre(E, q, marca, frase):
    """(a equipe, acertos) a frase do comando que segue ou volta, ou '' com alguém à frente da saída que q comanda: diante do bicho ou do bando esse comando se recusa, e é o `ver` que diz o que cabe"""
    m = (E['gente'].get(q) or {}).get('marca') or {}; m = m.get(marca); m = (((E['gente'].get(m.get('de')) or {}).get('marca') or {}).get(marca) if isinstance(m, dict) and m.get('de') else m)
    return '' if isinstance(m, dict) and m.get('fase') == 'encontro' else frase


def presente(E, pid, o_que='agir aqui'):
    """a condição de todo ato da vila: a pessoa existe, está viva, está NO LUGAR ONDE MORA (sem saída aberta) e não há luta aberta no mundo. Senão, recusa com a frase. Devolve a pessoa."""
    p = E['gente'].get(pid) or sys.exit(falta_pessoa(pid))
    if p['estado'] != 'vivo': sys.exit(f"{p['nome']} não age: {morte_diz(E, p)}")
    sem_luta(E)
    f = fora(E, pid)
    if f and viajante(E, pid): sys.exit(f"{p['nome']} está {em(E, f)}, na viagem (a viagem está aberta): não pode {o_que}. `viagem.py ver` diz o que há à frente" + _livre(E, viajante(E, pid), 'viagem', '; `viagem.py segue` continua o caminho; `viagem.py acampa N` dorme na estrada') + '.')
    if f and quem_desce(E, pid): sys.exit(f"{p['nome']} está {em(E, f)}, na descida (a descida está aberta): não pode {o_que}. `masmorra.py ver` diz onde o grupo está" + _livre(E, quem_desce(E, pid), 'masmorra', '; `masmorra.py sair` volta para casa') + '.')
    if f and (x := preso_ou_sumido(E, pid)) and x[1] == f: sys.exit(f"{p['nome']} está {em(E, f)}, {'na mão de quem o prendeu' if x[0] == 'cativo' else 'longe daqui'}: não pode {o_que}.")      # (variedade)
    if f: sys.exit(f"{p['nome']} está fora, {em(E, f)} (a saída está aberta): não pode {o_que}. `caca.py ver` diz o que há à frente" + _livre(E, pid, 'caca', '; `caca.py volta` fecha a saída') + '.')
    em_cena(E, pid)
    return E['gente'][pid]


def em_cena(E, pid):
    """QUEM NÃO É O PERSONAGEM VOLTA À CENA: antes de mais nada, acerta num evento só ("casa") o tempo que a pessoa passou fora de cena (corpo.casa: o descanso em casa).
    Não vale para o personagem (ele nunca descansa de graça), para quem morreu, para quem está fora (no ermo, numa saída aberta: lá não é casa), nem com uma luta aberta
    (o mundo está parado). Chamar de novo não muda nada: o acerto conta do bloco em que o corpo foi mexido pela última vez. Devolve o evento, ou None."""
    import corpo
    p = E['gente'].get(pid) if isinstance(pid, str) else None
    if not isinstance(p, dict) or p.get('jogador') or p.get('estado') != 'vivo' or fora(E, pid) or luta_aberta(E): return None
    ef = corpo.casa(E, pid)
    return aplica(E, 'casa', ef, onde=p['lugar'], quem=[pid], texto=f"{p['nome']} descansou em casa") if ef else None


def arq_guarda(arq):
    """o caminho de um arquivo como fica escrito no save: relativo à pasta do save se está dentro dela (a pasta pode mudar de lugar), senão inteiro"""
    a = os.path.abspath(arq); p = os.path.abspath(pasta())
    return os.path.relpath(a, p) if a == p or a.startswith(p + os.sep) else a


def arq_abre(guardado): return guardado if os.path.isabs(guardado) else os.path.join(pasta(), guardado)       # o caminho de verdade do que o save guardou


# ---------- o gravador ----------
CAMPOS = dict(moedas='soma', pv='soma', fome='soma', sono='soma', cansaco='soma', nivel='soma', lugar='poe', estado='poe', grau_oficio='poe')
CONTAS = ('bichos', 'teto', 'coleta', 'coleta_teto', 'produz')          # os campos do lugar que são {nome: número de zero para cima}


def _erro(ef, porque): return f'efeito {json.dumps(ef, ensure_ascii=False)}: {porque}'
def _num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)
def _int(v): return isinstance(v, int) and not isinstance(v, bool)


def bem_conhecido(b):
    """o que se carrega e se guarda em estoque: os bens da tabela, a matéria com categoria e as poções do Comum ao Raro (tabelas_mundo: BENS, MATERIAS, MATERIA_ATE,
    POCOES, POCAO_ATE); a prata é à parte"""
    if b in M.BENS: return True
    n, c = M.le_materia(b)
    if (q := _tmat(n)): return c == q['cat']      # (variedade) a matéria de nome próprio: só na categoria dela
    return c is not None and ((n in M.MATERIAS and c <= M.MATERIA_ATE) or (n in M.POCOES and c <= M.POCAO_ATE) or (n in M.PEDRAS and M.PEDRA_DE[M.PEDRAS[n]] <= c <= M.POCAO_ATE))      # (a bancada inteira) e a pedra de feitiço


def _tmat(n):      # (variedade)
    """(variedade) o registro da matéria de nome próprio (tabelas_materiais.MATERIAL), ou None"""
    try: import tabelas_materiais as TM_      # (variedade)
    except ModuleNotFoundError: return None      # (variedade)
    return TM_.MATERIAL.get(n)      # (variedade)


def bens_ditos(d, p=None):      # (variedade)
    """(variedade) [(nome, quanto)] de uma conta de bens, com o que tem o MESMO nome na tela somado: duas matérias que o olho não separa são um monte só"""
    out = {}      # (variedade)
    for b, q in (d or {}).items():      # (variedade)
        if q: nm = nome_bem(b, p); out[nm] = out.get(nm, 0) + q      # (variedade)
    return list(out.items())      # (variedade)


def bem_do_mundo(E, b):      # (variedade)
    """(variedade) o bem existe NESTE mundo: o bem_conhecido, menos o que só a etapa da variedade trouxe (M.BENS_VAR), no mundo que ainda não a recebeu"""
    return bem_conhecido(b) and (b not in M.BENS_VAR and not _tmat(M.le_materia(b)[0]) or G.vale(E))      # (variedade)


def e_pocao(b): n, c = M.le_materia(b); return n in M.POCOES and c is not None and c <= M.POCAO_ATE       # o bem é uma poção (ou a dose de veneno)?


_TC = 0
def especie(k):
    """o registro da espécie que a contagem do ermo e o encontro da caça aceitam: a dos bichos (tabelas_bichos.ESPECIES), a das criaturas (tabelas_criaturas.ESPECIES,
    se a página existir; etapa da magia) ou a dos dragões (tabelas_dragoes.ESPECIES, etapa 4b); None se não há"""
    if k in TB.ESPECIES: return TB.ESPECIES[k]
    mais = getattr(_tc(), 'ESPECIES', None)
    if isinstance(mais, dict) and isinstance(k, str) and k in mais: return mais[k]
    dr = getattr(_td(), 'ESPECIES', None)
    if isinstance(dr, dict) and isinstance(k, str) and k in dr: return dr[k]      # (variedade)
    return (getattr(_pagina('tabelas_feras'), 'ESPECIES', None) or {}).get(k) if isinstance(k, str) else None      # (variedade) as espécies da etapa da variedade


_PAGINAS = {}
def _pagina(nome):
    """uma página de números da etapa 4b (tabelas_povos, tabelas_dragoes), importada uma vez só, ou None se ainda não existe"""
    if nome not in _PAGINAS:
        import importlib
        try: _PAGINAS[nome] = importlib.import_module(nome)
        except ModuleNotFoundError as e:
            if e.name != nome: raise
            _PAGINAS[nome] = None
    return _PAGINAS[nome]
def _tc():
    """a página das criaturas (etapa da magia), ou None"""
    global _TC
    if _TC == 0: _TC = _pagina('tabelas_criaturas')
    return _TC
def _tp(): return _pagina('tabelas_povos')
def _td(): return _pagina('tabelas_dragoes')


# ---------- a etapa 4b: o povo e o corpo da pessoa (leia sempre por aqui; os números: tabelas_povos) ----------
def povo(p):
    """o povo da pessoa: o nome; "humano" se ela não tem o campo (o save antigo, a gente de hoje)"""
    v = p.get('povo') if isinstance(p, dict) else None
    return v if isinstance(v, str) and v else 'humano'


def _povo_reg(p):
    """o registro do povo da pessoa (tabelas_povos.POVOS), ou {} (o humano, ou sem a página)"""
    TP = _tp(); r = TP.POVOS.get(povo(p)) if TP else None
    return r if isinstance(r, dict) else {}


def corpo_de(p):
    """o corpo da pessoa: "gente" ou "miúdo" (o do povo dela)"""
    return _povo_reg(p).get('corpo') or 'gente'


def serve(it, p):
    """a peça serve no corpo desta pessoa? Só a armadura tem corpo (sem o campo: de gente); a arma, o escudo e o resto servem em todo corpo"""
    return not isinstance(it, dict) or it.get('tipo') != 'armadura' or (it.get('talhe') or 'gente') == corpo_de(p)


_MODS = None
def modulos(gancho=None):
    """os módulos do mundo (tabelas_mundo.MODULOS) que existem, importados uma vez só: o que ainda não existe fica de fora, sem quebrar nada.
    Com `gancho`, só os que têm essa função (virada, bloco, casa, vestiu, voce, mesa, so_mestre, retomar, recusa_fecha)."""
    global _MODS
    if _MODS is None:
        import importlib; ms = []
        for nome in M.MODULOS:
            try: ms.append(importlib.import_module(nome))
            except ModuleNotFoundError as e:
                if e.name != nome: raise
        _MODS = ms
    return [m for m in _MODS if gancho is None or callable(getattr(m, gancho, None))]


def _conta_erro(raiz, k, v):
    """o que uma conta do lugar aceita: (o texto do erro, ou None)"""
    if not _num(v) or v < 0: return f'"{raiz}.{k}" é um número de zero para cima (veio {json.dumps(v, ensure_ascii=False)})'
    if raiz in ('bichos', 'teto') and not especie(k): return f'espécie desconhecida: "{k}"'
    if raiz == 'bichos' and int(v) != v: return f'a contagem de "{k}" é um número inteiro'
    if raiz in ('coleta', 'coleta_teto'):
        n, c = M.le_materia(k)
        if n not in M.MATERIAS or c is None or c > M.MATERIA_ATE: return f'matéria desconhecida: "{k}" (use nome:categoria, de 0 a {M.MATERIA_ATE}: metal:0, erva:1)'
    if raiz == 'produz' and k == 'prata': return 'prata não se produz: só nasce em evento "gera" ou "mestre"'
    return None


def _lugar_erro(E, raiz, sub, val):
    """o que um campo do lugar aceita num 'poe' (None: aceita)"""
    if raiz in CONTAS:
        d = {sub: val} if sub else val
        if not isinstance(d, dict): return f'"{raiz}" é uma conta: {{nome: quanto}}'
        return next((e for e in (_conta_erro(raiz, k, v) for k, v in d.items()) if e), None)
    if sub and raiz == 'preparo': return None if val is None or (_int(val) and 0 <= val < len(T.CATS)) else 'o preparo alcança uma categoria (0, Comum, em diante), ou nada'
    if raiz == 'alvo_pecas':                               # o alvo de peças da loja (mercado.py): {categoria: quantas peças ela quer ter na prateleira}
        d = {sub: val} if sub else val
        return None if isinstance(d, dict) and all(isinstance(k, str) and k.isdigit() and int(k) < len(T.CATS) and _int(v) and v >= 0 for k, v in d.items()) else 'o alvo de peças da loja é {categoria ("0", Comum, em diante): quantas peças ela quer ter na prateleira, de zero para cima}'
    if raiz == 'balcao':                                    # o balcão da loja (a etapa do Dia 310; mercado.balcao): quantos lugares as peças compradas ocupam, e desde que dia conta
        if val is None and not sub: return None
        d = {'n': 0, 'dia': 1, sub: val} if sub else val if isinstance(val, dict) else None
        return None if d and set(d) == {'n', 'dia'} and _int(d['n']) and d['n'] >= 0 and _int(d['dia']) and d['dia'] >= 1 else 'o balcão da loja é {n: os lugares ocupados (inteiro, de zero para cima), dia: o dia de que se conta}, ou nada'
    if raiz == 'covil':                                     # o covil (etapa da magia, frente das criaturas): um registro livre; não guarda prata (o tesouro é o estoque do ermo)
        d = {sub: val} if sub else val
        if d is None: return None
        if not isinstance(d, dict): return 'o covil é um registro {...}, ou nada'
        if 'prata' in d: return 'o covil não guarda prata: o tesouro do covil é a prata do estoque do ermo'
        if 'cabecas' in d and not (_int(d['cabecas']) and d['cabecas'] >= 0): return 'as cabeças do covil são um número inteiro de zero para cima'
        return None
    if raiz in CAMPOS_4B: return _lugar4b_erro(E, raiz, sub, val)
    if sub: return None
    if raiz in ('botica', 'runas', 'santuario'): return None if val is None or (_int(val) and 0 <= val <= M.BANCADA_MAX) else f'"{raiz}" vai de 0 a {M.BANCADA_MAX}, ou nada'
    if raiz == 'maldito': return None if val is None else _molde_erro(val)
    if raiz == 'pop': return None if val is None or (_num(val) and val >= 0) else 'o povo é um número de zero para cima'
    if raiz == 'oficina': return None if val is None or (_int(val) and 0 <= val <= M.OFICINA_MAX) else f'a oficina vai de 0 a {M.OFICINA_MAX}, ou nada'
    if raiz == 'preparo': return None if isinstance(val, dict) and all(v is None or (_int(v) and 0 <= v < len(T.CATS)) for v in val.values()) else 'o preparo é {fogo, bigorna: a categoria que alcança}'
    if raiz == 'longe': return None if _int(val) and val >= 1 else 'os blocos de ida são 1 ou mais'
    if raiz == 'perigo': return None if _int(val) and 1 <= val <= M.PERIGO_MAX else f'o perigo vai de 1 a {M.PERIGO_MAX}'
    if raiz == 'vizinhos': return None if isinstance(val, list) and all(v in E['lugares'] for v in val) else 'os vizinhos são uma lista de lugares que existem'
    if raiz == 'cama': return None if isinstance(val, bool) else 'a cama é sim ou não'
    if raiz == 'ponta': return None if isinstance(val, list) and len(val) == 2 and val[0] != val[1] and all(v in E['lugares'] for v in val) else 'a ponta da estrada são dois lugares que existem, diferentes'
    if raiz == 'bando': return None if _int(val) and val >= 0 else 'o bando da estrada é um número inteiro de zero para cima'
    if raiz == 'passa': return None if val is None or val in E['lugares'] else 'a estrada passa por um lugar que existe (um ermo), ou nada'
    if raiz == 'fechada': return None if val is None or (isinstance(val, dict) and isinstance(val.get('por'), str)) else 'a estrada fechada diz {por: quem ou o quê, dia}, ou nada'
    return None


# ---------- a etapa 4b no lugar: a masmorra, a sala, a gente e o dragão (a forma de cada campo; as ligações entre lugares são do valida) ----------
CAMPOS_MASMORRA = ('molde', 'niveis', 'entrada', 'portas', 'alarme', 'vagantes', 'limpa', 'origem', 'bocas', 'fim', 'feitos', 'soterra', 'lida', 'pisada')      # (variedade) da `bocas` em diante
CAMPOS_SALA = ('masmorra', 'nivel', 'largura', 'acesa', 'cat', 'atento', 'armadilhas', 'guardado', 'segredos', 'chefe', 'do_morto', 'riscos', 'abrigo')      # (variedade) riscos, abrigo
CAMPOS_4B = CAMPOS_MASMORRA + CAMPOS_SALA + ('povos', 'dragao')


def _cat_ok(c): return _int(c) and 0 <= c < len(T.CATS)


def _chefe_ok(q):
    """um chefe que a tabela conhece: um dos tabelas_criaturas.CHEFES, ou uma espécie (bicho, criatura) que é chefe. O dragão não: a sala dele leva `dragao`"""
    if not isinstance(q, str) or not q: return False
    ch = getattr(_tc(), 'CHEFES', None)
    return (isinstance(ch, dict) and q in ch) or bool((especie(q) or {}).get('chefe'))


def _porta_erro(k, v):
    a, sep, b = k.partition('|') if isinstance(k, str) else ('', '', '')
    if not (sep and a and b and a < b): return f'a porta "{k}" se chama pelas duas salas, em ordem alfabética: "SALA_A|SALA_B"'
    if not isinstance(v, dict) or v.get('estado') not in M.PORTAS: return f'a porta é {{estado: {" | ".join(M.PORTAS)}, material, cat, fechadura}}'
    if v.get('material', 'madeira') not in M.PORTA_MATERIAL: return f'o material da porta é um de: {", ".join(M.PORTA_MATERIAL)}'
    if not _cat_ok(v.get('cat', 0)) or not (v.get('fechadura') is None or _cat_ok(v['fechadura'])): return 'a categoria da porta e a da fechadura vão de 0 a 7 (a fechadura pode ser nada)'
    if not isinstance(v.get('miudos', False), bool): return '"miudos" (só passa o corpo miúdo) é sim ou não'
    return None


def _armadilha_erro(a):
    if not isinstance(a, dict) or a.get('tipo') not in M.ARMADILHAS or not _cat_ok(a.get('cat')): return f'cada armadilha é {{tipo: um de {", ".join(M.ARMADILHAS)}, cat: 0 a 7, onde, achada, feita}}'
    o = a.get('onde', 'chão')
    if not (o in M.ARMADILHA_ONDE or (isinstance(o, str) and o.startswith('porta:') and len(o) > 6)): return 'a armadilha fica no "chão", no "guardado" ou na "porta:SALA"'
    if not (a.get('achada') is None or _int(a['achada'])) or a.get('feita') not in (None,) + M.ARMADILHA_FEITA: return f'"achada" é um dia (ou nada) e "feita" é {" ou ".join(M.ARMADILHA_FEITA)} (ou nada)'
    return None


def _dragao_erro(E, d):
    """o registro do dragão de um lugar (frente D): a forma que o gravador confere"""
    TD = _td()
    if TD is None: return 'não há a página dos dragões (tabelas_dragoes)'
    if not isinstance(d, dict) or not isinstance(d.get('nome'), str) or not d['nome']: return 'o dragão é um registro {nome, tipo, idade, pv, dorme_ate, punhados, vila, ...}, ou nada'
    if 'prata' in d: return 'o dragão não guarda prata: o tesouro é o estoque do lugar e as peças guardadas nele'
    if d.get('tipo') not in TD.TIPOS or d.get('idade') not in TD.IDADES: return f'o dragão tem um tipo ({", ".join(TD.TIPOS)}) e uma idade ({", ".join(TD.IDADES)})'
    if 'pv' in d and not (_int(d['pv']) and d['pv'] >= 1): return 'o PV do dragão é um número inteiro de 1 para cima (sem o campo: cheio)'
    if not (d.get('dorme_ate') is None or _int(d['dorme_ate'])) or not (_int(d.get('punhados', 0)) and d.get('punhados', 0) >= 0): return '"dorme_ate" é um dia (ou nada) e "punhados" um inteiro de zero para cima'
    if d.get('vila') is not None and d['vila'] not in E['lugares']: return f'não há o lugar "{d["vila"]}" (a vila do dragão)'
    return None


def _passado_erro(E, raiz, sub, val):      # (variedade)
    """(variedade) o que aceitam os campos das masmorras com passado (terras_passado.py): as outras bocas, o fim, os níveis soterrados, as marcas lidas e pisadas, os riscos, o abrigo"""
    if raiz == 'bocas':
        d = {sub: val} if sub else val
        if not isinstance(d, dict) or any(not isinstance(k, str) or k == 'a' or not isinstance(b, dict) or b.get('sala') not in E['lugares'] or b.get('de') not in E['lugares'] or not isinstance(b.get('nome'), str) for k, b in d.items()): return 'as outras bocas são {letra: {sala, de, nome, blocos, guarda, regra, tapada, aberta, falada}}, com a sala e o lugar que existem ("a" é a entrada)'
        return None if all(_int(b.get('blocos', 0)) and b.get('blocos', 0) >= 0 for b in d.values()) else 'os blocos da boca são um inteiro de zero para cima'
    if sub: return None
    if raiz == 'fim': return None if val is None or (isinstance(val, dict) and isinstance(val.get('k'), str) and _int(val.get('dia'))) else 'o fim da masmorra é {k, dia, quem}, ou nada'
    if raiz == 'feitos': return None if isinstance(val, list) and all(isinstance(x, str) for x in val) else 'os feitos são uma lista de nomes'
    if raiz in ('soterra', 'lida', 'pisada'): return None if isinstance(val, list) and all(_int(x) and x >= 1 for x in val) else f'"{raiz}" é uma lista de números de 1 para cima'
    if raiz == 'riscos': return None if isinstance(val, list) and len(val) <= 3 and all(isinstance(x, dict) and isinstance(x.get('t'), str) and _int(x.get('dia')) for x in val) else 'os riscos são até 3 de {de, dia, t}'
    return None if val in (True, False, None) else 'o abrigo é sim ou não'


def _lugar4b_erro(E, raiz, sub, val):
    """o que um campo da etapa 4b no lugar aceita (None: aceita); com `sub`, a parte (portas.SALA_A|SALA_B, vagantes.ESPECIE, povos.POVO, dragao.CAMPO)"""
    if raiz in ('bocas', 'fim', 'feitos', 'soterra', 'lida', 'pisada', 'riscos', 'abrigo'): return _passado_erro(E, raiz, sub, val)      # (variedade)
    if raiz == 'portas':
        d = {sub: val} if sub else val
        if not isinstance(d, dict): return 'as portas são {"SALA_A|SALA_B": porta}'
        return next((e for e in (_porta_erro(k, v) for k, v in d.items()) if e), None)
    if raiz == 'vagantes':
        d = {sub: val} if sub else val
        if not isinstance(d, dict): return 'os que vagueiam são {espécie: quantos}'
        return next((f'espécie desconhecida: "{k}"' if not especie(k) else f'"vagantes.{k}" é um inteiro de zero para cima' for k, v in d.items() if not especie(k) or not (_int(v) and v >= 0)), None)
    if raiz == 'povos':
        d = {sub: val} if sub else val
        TP = _tp()
        if not isinstance(d, dict) or any(TP is None or k not in TP.POVOS or not _num(v) or not 0 <= v <= 1 for k, v in d.items()): return 'a gente do lugar é {povo: fração de 0 a 1}, com os povos da tabela (tabelas_povos.POVOS)'
        if not sub and sum(d.values()) > 1 + 1e-9: return f'as frações da gente do lugar somam até 1 (somam {sum(d.values()):g})'
        return None
    if raiz == 'do_morto':                                  # a parte do estoque da sala que ficou junto do corpo de quem morreu ali (não é tesouro: cena do Mestre)
        d = {sub: val} if sub else val
        if not isinstance(d, dict): return 'o que ficou junto do corpo é {bem: quanto} (a parte do estoque da sala que é de um morto)'
        for k, v in d.items():
            if k != 'prata' and not bem_do_mundo(E, k): return f'bem desconhecido junto do corpo: "{k}"'      # (variedade) bem_do_mundo
            if not _num(v) or v < 0 or (k == 'prata' and not _int(v)): return f'"do_morto.{k}" é um número de zero para cima (a prata, inteira)'
        return None
    if raiz == 'dragao':
        if sub == 'pv': return None if _int(val) and val >= 1 else 'o PV do dragão é um número inteiro de 1 para cima'
        if sub == 'punhados': return None if _int(val) and val >= 0 else 'os punhados são um inteiro de zero para cima'
        if sub: return None
        return None if val is None else _dragao_erro(E, val)
    if sub: return None
    if raiz == 'molde': return None if val in M.MOLDES else f'o molde da masmorra é um de: {", ".join(M.MOLDES)}'
    if raiz == 'niveis':
        if not isinstance(val, list) or not val: return 'os níveis são [{n: 1, cat: 0, salas: [ids]}, ...]'
        for i, x in enumerate(val, 1):
            if not isinstance(x, dict) or x.get('n') != i or not _cat_ok(x.get('cat')) or not isinstance(x.get('salas'), list) or not all(isinstance(s, str) for s in x['salas']):
                return 'os níveis são [{n: 1, cat: 0, salas: [ids]}, {n: 2, ...}], em ordem, com a categoria de 0 a 7'
        return None
    if raiz in ('entrada', 'masmorra'): return None if isinstance(val, str) and val else f'"{raiz}" é o id de um lugar'
    if raiz == 'alarme': return None if _int(val) and 0 <= val <= M.ALARME_MAX else f'o alarme vai de 0 a {M.ALARME_MAX}'
    if raiz == 'limpa': return None if val is None or (isinstance(val, dict) and _int(val.get('dia')) and isinstance(val.get('quem', []), list)) else 'a primeira limpeza é {dia, quem: [ids], chefe}, ou nada'
    if raiz == 'origem': return None if isinstance(val, str) else 'a origem é texto'
    if raiz == 'nivel': return None if _int(val) and val >= 1 else 'o nível da sala é um inteiro de 1 para cima'
    if raiz == 'largura': return None if val is None or (_int(val) and val >= 1) else 'a largura é um inteiro de 1 para cima (1: corredor), ou nada (sala aberta)'
    if raiz == 'acesa': return None if isinstance(val, bool) else '"acesa" é sim ou não'
    if raiz == 'cat': return None if _cat_ok(val) else 'a categoria da sala vai de 0 a 7'
    if raiz == 'atento': return None if val in M.ATENTOS and _int(val) else 'quem mora na sala está −1 (dormindo), 0 (à toa) ou 1 (alerta)'
    if raiz == 'armadilhas':
        if not isinstance(val, list): return 'as armadilhas são uma lista'
        return next((e for e in (_armadilha_erro(a) for a in val) if e), None)
    if raiz == 'guardado':
        if val is None: return None
        if not isinstance(val, dict) or not isinstance(val.get('nome'), str) or not val['nome'] or not (val.get('fechadura') is None or _cat_ok(val['fechadura'])) or not isinstance(val.get('aberto', False), bool):
            return 'o guardado é {nome, fechadura: categoria ou nada, aberto: sim ou não} (o que tem dentro é o estoque e as peças guardadas da sala: não se lista)'
        return None
    if raiz == 'segredos':
        if not isinstance(val, list) or any(not isinstance(x, dict) or not isinstance(x.get('para'), str) or not _cat_ok(x.get('cat')) for x in val): return 'os segredos são [{para: SALA, cat: 0 a 7}]'
        return None
    if raiz == 'chefe':
        if val is None: return None
        if not isinstance(val, dict) or not _chefe_ok(val.get('qual')) or not isinstance(val.get('vivo', True), bool): return 'o chefe da sala é {qual: um chefe que a tabela conhece, vivo: sim ou não} (o dragão não: a sala dele leva "dragao")'
        return None
    return None


def _morre(E, pid):
    """A MORTE, numa regra só: o morto não fica com nada. As peças e os núcleos dele caem SOLTOS onde ele morreu; as obras se desfazem; a carga e a prata ficam no
    estoque desse lugar. Quem foi junto na saída de outro deixa de estar nela; a saída de quem a comandava fica escrita, para a caça fazer as contas."""
    if G.vale(E): E['gente'][pid]['moedas'] += sum(o.get('enterrada') or 0 for o in E['itens'].get('obras', {}).values() if o.get('quem') == pid)      # (variedade) a prata que ele tinha enterrado sob a bigorna cai com a bolsa: a obra se desfaz logo abaixo
    p = E['gente'][pid]; d = descida(E, pid) or {}; lid = (d.get('encontro') or {}).get('onde') if d.get('fase') == 'luta' else None
    lid = lid if lid in E['lugares'] else onde(E, pid); l = E['lugares'][lid]; dia = E['relogio']['dia']      # (a equipe, feitiços) quem morre na luta da boca da passagem cai na boca, onde a tela diz que o corpo ficou, e não na sala de onde recuou
    p['morte'] = dict(dia=dia, bloco=E['relogio']['bloco'], onde=lid, prata=p['moedas'] if _int(p.get('moedas')) and p['moedas'] > 0 else 0,
                      carga={b: q for b, q in (p.get('carga') or {}).items() if _num(q) and q > 0})       # o que ele deixou (a MESA de quem morreu diz); save antigo: sem estes dois campos, não se diz quanto
    vestia = [i for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('uso')]
    if vestia and (E.get('mundo') or {}).get('meta'): p['morte']['vestia'] = vestia      # o que estava em uso (etapa final, só no mundo com região: o nêmesis fica com isto)
    if p.get('maldicoes'): p['morte']['maldicoes'] = p['maldicoes']; p['maldicoes'] = []       # o morto não tem maldição andando: ficam escritas na morte dele
    for oid in [k for k, o in E['itens'].get('obras', {}).items() if o.get('quem') == pid]: del E['itens']['obras'][oid]
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid:
            it['dono'] = None; it['uso'] = None; it['onde'] = lid; it['solto'] = True; it['corpo'] = pid      # solta, junto do corpo: `corpo` diz de quem era (sai quando a peça ganha dono ou vai para a prateleira)
            it.setdefault('historia', []).append(f"Dia {dia}: ficou com o corpo de {p['nome']} {em(E, lid)}")
    est = l.setdefault('estoque', {})
    dm = l.setdefault('do_morto', {}) if l.get('tipo') == 'sala' else {}     # NA SALA DA MASMORRA o estoque é também o tesouro: a parte do morto fica escrita à parte (junto do corpo), e não se pega
    for b, q in (p.get('carga') or {}).items():
        if _num(q) and q > 0: est[b] = est.get(b, 0) + q; dm[b] = dm.get(b, 0) + q
    p['carga'] = {}
    if p['moedas'] > 0: est['prata'] = est.get('prata', 0) + p['moedas']; dm['prata'] = dm.get('prata', 0) + p['moedas']; p['moedas'] = 0
    if l.get('tipo') == 'sala' and not l['do_morto']: del l['do_morto']
    s = (p.get('marca') or {}).get('caca')
    if isinstance(s, dict) and s.get('de'): p['marca'].pop('caca')
    d = (p.get('marca') or {}).get('masmorra')                 # A DESCIDA (etapa 4b): quem ia junto e morre sai dela; quem comanda e morre solta quem ia junto (saem sozinhos:
    if isinstance(d, dict) and d.get('de') is not None: p['marca'].pop('masmorra')       # é cena do Mestre); a descida de quem comandava fica escrita, para a masmorra fazer as contas
    elif isinstance(d, dict):
        for q in E['gente'].values():
            dq = (q.get('marca') or {}).get('masmorra') if isinstance(q, dict) and isinstance(q.get('marca'), dict) else None
            if isinstance(dq, dict) and dq.get('de') == pid: q['marca'].pop('masmorra')
    v = (p.get('marca') or {}).get('viagem')                 # A VIAGEM (etapa final): quem ia junto e morre sai dela; quem comanda e morre solta quem ia junto (cena do Mestre);
    if isinstance(v, dict) and v.get('de') is not None: p['marca'].pop('viagem')        # a viagem de quem comandava fica escrita, para a viagem.py fazer as contas
    elif isinstance(v, dict):
        for q in E['gente'].values():
            vq = (q.get('marca') or {}).get('viagem') if isinstance(q, dict) and isinstance(q.get('marca'), dict) else None
            if isinstance(vq, dict) and vq.get('de') == pid: q['marca'].pop('viagem')


def _nasce_pessoa(E, ef):
    if len(ef) != 4 or not isinstance(ef[2], str) or not isinstance(ef[3], dict): return _erro(ef, "use ['pessoa', 'nasce', id, registro]")
    pid, r = ef[2], ef[3]
    if not pid or pid == 'nasce' or pid in E['gente']: return _erro(ef, f'já há a pessoa "{pid}" (ou o id não serve)')
    if not r.get('nome') or not isinstance(r['nome'], str): return _erro(ef, 'a pessoa pede um nome')
    if not _int(r.get('nivel')) or r['nivel'] < 1: return _erro(ef, 'a pessoa pede um nível (1 ou mais)')
    at = r.get('atributos')
    if not isinstance(at, dict) or set(at) not in (set(TA.ANTIGOS), set(T.ATRIBUTOS)) or not all(_num(v) and v > 0 for v in at.values()): return _erro(ef, f'a pessoa pede os doze atributos ({", ".join(T.ATRIBUTOS)}; o save de antes da entrada aceita os seis de antes)')
    if doze(E) and set(at) != set(T.ATRIBUTOS): return _erro(ef, f'neste mundo vale a regra dos doze: a pessoa nasce com os doze atributos ({", ".join(TA.NOVOS)} também)')
    if r.get('lugar') not in E['lugares']: return _erro(ef, f'não há o lugar "{r.get("lugar")}"')
    of = r.get('grau_oficio', 'diarista')
    if of not in M.SALARIO: return _erro(ef, f'grau de ofício desconhecido: "{of}" (os que há: {", ".join(M.SALARIO)})')
    ma = r.get('maestria') or {}; tr = r.get('treino') or {}; ca = r.get('carga') or {}; mo = r.get('moedas', 0)
    if not isinstance(ma, dict) or any((k not in T.FAMILIAS and k not in M.OFICIOS) or v not in T.MAESTRIAS for k, v in ma.items()): return _erro(ef, 'maestria fora da tabela (arma ou ofício: 0, 2, 4, 6 ou 8)')
    if not isinstance(tr, dict) or any((k not in T.FAMILIAS and k not in M.OFICIOS) or not _num(v) or v < 0 for k, v in tr.items()): return _erro(ef, 'treino fora da tabela (arma ou ofício: blocos)')
    if not isinstance(ca, dict) or any(not _num(v) or v <= 0 for v in ca.values()): return _erro(ef, 'a carga é {bem: quanto}, acima de zero')
    if not _int(mo) or mo < 0: return _erro(ef, 'a prata é um número inteiro de zero para cima')
    if r.get('jogador') and any(q.get('jogador') for q in E['gente'].values()): return _erro(ef, 'já há um personagem do jogador')
    ruins = [k for k in r if k not in ('nome', 'nivel', 'atributos', 'lugar', 'grau_oficio', 'maestria', 'treino', 'carga', 'moedas', 'jogador', 'marca', 'sobre', 'lacos') + NASCE_MAGIA + PESSOA_4B + NASCE_REGIAO + NASCE_DONS]
    if ruins: return _erro(ef, f'a pessoa não tem o campo "{ruins[0]}"')
    p = dict(nome=r['nome'], lugar=r['lugar'], grau_oficio=of, nivel=r['nivel'], atributos={a: at[a] for a in T.ATRIBUTOS if a in at}, maestria=dict(ma), treino=dict(tr), moedas=mo,
             corpo={m: 0 for m in M.MEDIDORES}, pv=0, feridas=[], estado='vivo', marca=copy.deepcopy(r.get('marca') or {}), carga=dict(ca))
    p['pv'] = pv_max(p)
    if r.get('jogador'): p['jogador'] = True
    if isinstance(r.get('povo'), str) and _tp() is not None and r['povo'] in _tp().POVOS: p['povo'] = r['povo']      # (os povos, Dia 310) o povo primeiro: a Mana máxima conta com ele (o laço da 4b confere a forma)
    for k in NASCE_MAGIA:                                   # a etapa da magia: o talento, o dom, a inclinação, os feitiços, a tradição, o voto, o laço, a dívida, a Mana
        if k in r:
            e = _magia_erro(E, p, 'feiticos' if k == 'feiticos' else k, r[k])
            if e: return _erro(ef, e)
            p[k] = copy.deepcopy(r[k]) if k != 'talento' or r[k] is None else {c: g for c, g in r[k].items() if g}
    for k in PESSOA_4B:                                     # a etapa 4b: o povo, a idade, a segunda inclinação (o povo primeiro: a idade e a inclinação dependem dele)
        if r.get(k) is not None:
            e = _pessoa4b_erro(E, p, k, r[k])
            if e: return _erro(ef, e)
            p[k] = r[k]
    if r.get('sobre'): p['sobre'] = str(r['sobre'])
    for k in NASCE_REGIAO:                                  # a etapa final: a casa, os pais, o papel, a guilda, o rival, a fama, a memória
        if r.get(k) is not None:
            e = _regiao_erro(E, pid, p, k, r[k])
            if e: return _erro(ef, e)
            p[k] = copy.deepcopy(r[k])
    if r.get('lacos'):
        if not isinstance(r['lacos'], dict) or any(k not in E['gente'] or v not in M.LACOS for k, v in r['lacos'].items()): return _erro(ef, f'os laços são {{pessoa que existe: um de {", ".join(M.LACOS)}}}')
        p['lacos'] = dict(r['lacos'])
    for k in NASCE_DONS:                                    # (a parte 2, fase 3) o dom raro de quem nasce (pela semente), a experiência, os vícios, as alcunhas, a jura
        if r.get(k) is not None:
            e = _dons_erro(E, p, k, r[k])
            if e: return _erro(ef, e)
            p[k] = copy.deepcopy(r[k])
    E['gente'][pid] = p


def _nasce_lugar(E, ef):
    if len(ef) != 4 or not isinstance(ef[2], str) or not isinstance(ef[3], dict): return _erro(ef, "use ['lugar', 'nasce', id, registro]")
    lid, r = ef[2], copy.deepcopy(ef[3])
    if not lid or lid == 'nasce' or lid in E['lugares']: return _erro(ef, f'já há o lugar "{lid}" (ou o id não serve)')
    if not r.get('nome') or not isinstance(r['nome'], str): return _erro(ef, 'o lugar pede um nome')
    est = r.setdefault('estoque', {})
    if not isinstance(est, dict) or any(not _num(v) or v < 0 for v in est.values()): return _erro(ef, 'o estoque é {bem: quanto}, de zero para cima')
    r.setdefault('tipo', 'ermo')
    for k, v in r.items():
        if k in ('nome', 'em', 'tipo', 'habitat', 'sobre'):
            if not isinstance(v, str): return _erro(ef, f'"{k}" é texto')
        elif k != 'estoque':
            e = _lugar_erro(E, k, None, v)
            if e: return _erro(ef, e)
    E['lugares'][lid] = r


def _um(E, ef):
    """aplica UM efeito em E (que pode ser uma cópia de ensaio). Devolve None, ou o texto do erro."""
    if not isinstance(ef, (list, tuple)) or not ef: return _erro(ef, 'efeito vazio')
    v = ef[0]
    if v == 'relogio':
        if len(ef) != 2 or not _int(ef[1]) or ef[1] < 1: return _erro(ef, 'o tempo anda 1 bloco ou mais')
        t = agora(E) + ef[1]; E['relogio']['dia'], E['relogio']['bloco'] = t // M.BLOCOS_DIA + 1, t % M.BLOCOS_DIA; return
    if v == 'pessoa' and len(ef) > 1 and ef[1] == 'nasce': return _nasce_pessoa(E, ef)
    if v == 'pessoa':
        if len(ef) != 5: return _erro(ef, "use ['pessoa', id, campo, 'soma'|'poe', valor]")
        _, pid, campo, op, val = ef; p = E['gente'].get(pid) if isinstance(pid, str) else None
        if not p: return _erro(ef, f'não há a pessoa "{pid}"')
        if not isinstance(campo, str): return _erro(ef, 'o campo é um nome')
        raiz, _, sub = campo.partition('.')
        if campo in PESSOA_REGIAO or raiz == 'lacos': return _pessoa_regiao(E, pid, p, campo, raiz, sub, op, val, ef)
        if campo in ('habilidade', 'talho') or raiz in ('hab', 'copia'): return _pessoa_hab(E, pid, p, campo, raiz, sub, op, val, ef)      # (a parte 2, fase 2) as habilidades
        if campo == 'arvore': return _pessoa_arvore(E, pid, p, op, val, ef)      # (a build, turno 42) o nó da árvore
        if campo == 'tranca': return __import__('evolui').verbo_tranca(E, pid, p, op, val, ef, _TIPO[0])      # (a equipe, evolui) duas técnicas viram uma
        if raiz == 'treino_at': return _pessoa_treino(E, pid, p, sub, op, val, ef)       # (a etapa dos atributos) o treino de cada atributo (o uso)
        if campo in PESSOA_DONS or raiz == 'atributos': return _pessoa_dons(E, pid, p, campo, raiz, sub, op, val, ef)      # (a parte 2, fase 3) os dons e o nível
        if campo in PESSOA_CLASSE: return _pessoa_classe(E, pid, p, campo, op, val, ef)      # (a parte 2, fase 4) as classes
        if raiz == 'afeto': return _pessoa_afeto(E, pid, p, sub, op, val, ef)      # (a etapa do peso) o afeto e o rancor por alguém
        if campo in PESSOA_MAGIA: return _pessoa_magia(E, pid, p, campo, op, val, ef)
        if campo in PESSOA_4B:
            if op != 'poe': return _erro(ef, f'"{campo}" só aceita "poe"')
            e = _pessoa4b_erro(E, p, campo, val) if val is not None else None
            if e: return _erro(ef, e)
            if val is None: p.pop(campo, None)
            else: p[campo] = val
            return
        if raiz == 'carga':
            if not sub or op != 'soma' or not _int(val): return _erro(ef, "a carga muda por ['pessoa', id, 'carga.BEM', 'soma', número inteiro]")
            if not bem_do_mundo(E, sub): return _erro(ef, f'não se carrega "{sub}" (carregam-se: {", ".join(x for x in M.BENS if x not in M.BENS_VAR or G.vale(E))}; e a matéria com a categoria, de 0 a {M.MATERIA_ATE}: metal:0, couro:1...)')      # (variedade)
            if val > 0 and p['estado'] == 'morto': return _erro(ef, f'{p["nome"]} morreu: não recebe carga (quem morre não fica com nada)')
            d = p.setdefault('carga', {}); q = d.get(sub, 0) + val
            if q < 0: return _erro(ef, f'{p["nome"]} só carrega {d.get(sub, 0)} de {sub}')
            if q: d[sub] = q
            else: d.pop(sub, None)
            return
        if raiz in ('treino', 'maestria', 'marca'):
            if not sub: return _erro(ef, f'"{raiz}" pede o nome depois do ponto (treino.espada)')
            if raiz == 'marca' and sub == 'unicas':          # (a etapa 310, a parte 10) A CONTA DAS ÚNICAS: o uso soma na janela dele, dentro do limite do degrau (unica.grava)
                import unica
                e = unica.grava(E, ef[1], op, val); return _erro(ef, e) if e else None
            if raiz == 'marca' and sub in ('caca', 'masmorra', 'viagem') and op == 'poe' and val is not None:      # UMA SAÍDA, UMA DESCIDA E UMA VIAGEM NÃO ANDAM JUNTAS (etapas 4b e final)
                for outra in [x for x in ('caca', 'masmorra', 'viagem') if x != sub]:
                    if isinstance((p.get('marca') or {}).get(outra), dict): return _erro(ef, f"{p['nome']} já está n{dict(masmorra='a descida', caca='uma saída ao ermo', viagem='a viagem')[outra]} aberta: feche-a antes")
                if sub == 'masmorra':
                    e = _descida_erro(E, val, pid)
                    if e: return _erro(ef, f'a descida (marca.masmorra) {e}')
                if sub == 'viagem':
                    e = _viagem_erro(E, val, pid)
                    if e: return _erro(ef, f'a viagem (marca.viagem) {e}')
            if raiz != 'marca' and sub not in T.FAMILIAS and sub not in M.OFICIOS: return _erro(ef, f'arma ou ofício desconhecido: "{sub}"')
            if raiz != 'marca' and not _num(val): return _erro(ef, f'"{campo}" é um número')
            d = p.setdefault(raiz, {})
            if raiz == 'marca' and sub.startswith('caderno.'): d = d.setdefault('caderno', {}); sub = sub.partition('.')[2]      # (variedade) a página do caderno mora dentro de marca.caderno: {página: {d, t}}
            if op == 'soma':
                if not _num(val) or not _num(d.get(sub, 0)): return _erro(ef, f'"{campo}" não é número: não se soma')
                d[sub] = d.get(sub, 0) + val
            elif op == 'poe': d[sub] = val
            else: return _erro(ef, 'a operação é "soma" ou "poe"')
            if raiz == 'maestria' and d[sub] not in T.MAESTRIAS: return _erro(ef, f'maestria fora da tabela: {d[sub]}')
            return
        if campo not in CAMPOS: return _erro(ef, f'campo desconhecido: "{campo}" (os que existem: {", ".join(CAMPOS)}, treino.ARMA, maestria.ARMA, marca.X, carga.BEM)')
        if op != CAMPOS[campo]: return _erro(ef, f'"{campo}" só aceita "{CAMPOS[campo]}"')
        if CAMPOS[campo] == 'soma' and not _num(val): return _erro(ef, f'"{campo}" soma um número')
        if campo == 'lugar':
            if val not in E['lugares']: return _erro(ef, f'não há o lugar "{val}"')
            p['lugar'] = val
        elif campo == 'estado':
            if val not in M.ESTADOS: return _erro(ef, f'estado desconhecido: "{val}"')
            if val == 'morto' and p['estado'] != 'morto': _morre(E, pid)
            if val == 'vivo': p.pop('morte', None)
            p['estado'] = val
        elif campo == 'grau_oficio':
            if val not in M.SALARIO: return _erro(ef, f'grau de ofício desconhecido: "{val}" (os que há: {", ".join(M.SALARIO)})')
            p['grau_oficio'] = val
        elif campo in M.MEDIDORES: p['corpo'][campo] = max(0, min(M.MED_MAX, p['corpo'][campo] + val))
        elif campo == 'nivel':                              # (a parte 2, fase 3) o nível que sobe tira os 100 da experiência que o fecharam (a variante A)
            if not _int(val) or p['nivel'] + val < 1: return _erro(ef, 'o nível é um número inteiro, de 1 para cima')
            p['nivel'] += val; x = p.get('experiencia') or 0
            if val > 0 and _int(x) and x >= _tdn().XP_NIVEL: p['experiencia'] = x - _tdn().XP_NIVEL * min(val, x // _tdn().XP_NIVEL)
        elif campo == 'pv':
            p['pv'] = max(0, min(pv_max(p), p['pv'] + val))
            if p['pv'] >= pv_max(p): p.pop('funda', None)        # a ferida funda some quando o PV enche
        elif campo == 'moedas':
            if not _int(val): return _erro(ef, 'a prata é inteira')
            if val > 0 and p['estado'] == 'morto': return _erro(ef, f'{p["nome"]} morreu: não recebe prata (quem morre não fica com nada)')
            if p['moedas'] + val < 0: return _erro(ef, f'{p["nome"]} tem {p["moedas"]} de prata e não paga {-val}')
            p['moedas'] += val
        else: p[campo] += val
        return
    if v == 'ferida':
        p = E['gente'].get(ef[1]) if len(ef) > 2 and isinstance(ef[1], str) else None
        if not p: return _erro(ef, 'não há essa pessoa')
        if ef[2] == 'abre' and len(ef) == 5:
            if ef[3] not in T.PARTES: return _erro(ef, f'parte desconhecida: "{ef[3]}"')
            p['feridas'].append(dict(parte=ef[3], grave=bool(ef[4]), dia=E['relogio']['dia'], repouso=0)); return
        if ef[2] == 'repousa' and len(ef) == 4 and _num(ef[3]):
            for f in p['feridas']: f['repouso'] += ef[3]
            return
        if ef[2] == 'repousa' and len(ef) == 5 and _num(ef[3]) and ef[3] >= 0:      # (a parte 2, fase 2) o repouso numa ferida só (o Ferro em Brasa fora da luta)
            if not _int(ef[4]) or not 0 <= ef[4] < len(p['feridas']): return _erro(ef, 'não há essa ferida')
            p['feridas'][ef[4]]['repouso'] += ef[3]; return
        if ef[2] == 'sara' and len(ef) == 4:
            if not _int(ef[3]) or not 0 <= ef[3] < len(p['feridas']): return _erro(ef, 'não há essa ferida')
            p['feridas'].pop(ef[3]); return
        return _erro(ef, "use ['ferida', id, 'abre', parte, grave], ['ferida', id, 'repousa', n[, indice]] ou ['ferida', id, 'sara', indice]")
    if v == 'maldicao': return _maldicao(E, ef)
    if v == 'lugar' and len(ef) > 1 and ef[1] == 'nasce': return _nasce_lugar(E, ef)
    if v == 'lugar':
        if len(ef) != 5 or ef[3] not in ('soma', 'poe') or not isinstance(ef[2], str): return _erro(ef, "use ['lugar', id, campo ou campo.sub, 'soma'|'poe', valor]")
        l = E['lugares'].get(ef[1]) if isinstance(ef[1], str) else None
        if not l: return _erro(ef, f'não há o lugar "{ef[1]}"')
        raiz, _, sub = ef[2].partition('.')
        if raiz in ('estoque', 'nome'): return _erro(ef, f'"{raiz}" não se muda por aqui (o estoque tem o verbo dele)')
        if sub and not isinstance(l.get(raiz, {}), dict): return _erro(ef, f'"{raiz}" não tem partes')
        d = l.setdefault(raiz, {}) if sub else l; k = sub or raiz
        if ef[3] == 'poe':
            e = _lugar_erro(E, raiz, sub, ef[4])
            if e: return _erro(ef, e)
            d[k] = copy.deepcopy(ef[4])
        else:
            if not _num(d.get(k, 0)) or not _num(ef[4]): return _erro(ef, f'"{ef[2]}" não é número')
            q = d.get(k, 0) + ef[4]
            if q < 0: return _erro(ef, f'{l["nome"]} só tem {d.get(k, 0)} de {ef[2]}')
            e = _lugar_erro(E, raiz, sub, q)
            if e: return _erro(ef, e)
            d[k] = q
        return
    if v == 'obra':
        O = E['itens'].setdefault('obras', {})
        if len(ef) == 3 and ef[1] == 'abre':
            o = copy.deepcopy(ef[2])
            if not isinstance(o, dict) or o.get('quem') not in E['gente']: return _erro(ef, 'a obra pede um registro com "quem" (uma pessoa que existe)')
            if o.get('lugar') not in E['lugares']: return _erro(ef, 'a obra pede o "lugar" onde está a bancada (um lugar que existe)')
            if not _num(o.get('pede')) or o['pede'] < 1 or not _num(o.get('blocos', 0)) or not 0 <= o.get('blocos', 0) <= o['pede']: return _erro(ef, 'a obra pede "pede" (blocos, 1 ou mais) e "blocos" entre zero e isso')
            if o.get('molde') is not None and not _molde_obra_ok(o['molde']): return _erro(ef, 'o molde da obra (a parte 2, fase 1a) é a chave de um efeito do catálogo (o molde de mestre: molde=CHAVE)')
            if o.get('rancor') is not None and o['rancor'] not in E['gente']: return _erro(ef, 'o rancor da obra (fase 5a: a Sede) é alguém com nome (uma pessoa que existe, viva ou morta)')
            E['itens']['oseq'] = E['itens'].get('oseq', 0) + 1; o['id'] = f"o{E['itens']['oseq']:04d}"; o.setdefault('blocos', 0); o.setdefault('dia', E['relogio']['dia']); O[o['id']] = o; return
        o = O.get(ef[1]) if len(ef) > 2 and isinstance(ef[1], str) else None
        if not o: return _erro(ef, 'não há essa obra')
        if len(ef) == 3 and ef[2] == 'fecha': del O[ef[1]]; return
        if len(ef) == 5 and ef[3] in ('soma', 'poe') and ef[2] in ('blocos', 'pede'):
            q = o.get(ef[2], 0) + ef[4] if ef[3] == 'soma' and _num(ef[4]) else ef[4]
            if not _num(q) or q < 0 or (ef[2] == 'blocos' and q > o.get('pede', q)) or (ef[2] == 'pede' and (q < 1 or q < o.get('blocos', 0))): return _erro(ef, 'os blocos da obra ficam entre zero e o que ela pede')
            o[ef[2]] = q; return
        if len(ef) == 5 and ef[3] == 'poe' and ef[2] in ('id', 'quem', 'lugar', 'tipo', 'materia', 'nucleo', 'item', 'para'):
            c, x = ef[2], ef[4]
            certo = (c == 'lugar' and x in E['lugares']) or (c == 'materia' and isinstance(x, dict) and all(bem_do_mundo(E, k) and _num(q) and q >= 0 for k, q in x.items())) \
                or (c == 'nucleo' and (x is None or E['itens']['itens'].get(x, {}).get('tipo') == 'nucleo')) or (c == 'item' and x in E['itens']['itens']) or (c == 'para' and x in E['gente'])      # (variedade) bem_do_mundo, na linha de cima
            if not certo: return _erro(ef, f'a obra não aceita "{c}" = {json.dumps(x, ensure_ascii=False)} (o lugar, a matéria, o núcleo, a peça e a pessoa têm de existir; quem a faz e o tipo dela não mudam)')
            o[c] = copy.deepcopy(x); return
        if len(ef) == 5 and ef[3] == 'soma' and _num(ef[4]) and _num(o.get(ef[2], 0)): o[ef[2]] = o.get(ef[2], 0) + ef[4]; return
        if len(ef) == 5 and ef[3] == 'poe': o[ef[2]] = ef[4]; return
        return _erro(ef, "use ['obra', 'abre', registro], ['obra', id, campo, 'soma'|'poe', valor] ou ['obra', id, 'fecha']")
    if v == 'estoque':
        if len(ef) != 5 or ef[3] != 'soma' or not _num(ef[4]) or not isinstance(ef[2], str): return _erro(ef, "use ['estoque', lugar, bem, 'soma', número]")
        l = E['lugares'].get(ef[1]) if isinstance(ef[1], str) else None
        if not l: return _erro(ef, f'não há o lugar "{ef[1]}"')
        if ef[2] == 'prata' and not _int(ef[4]): return _erro(ef, 'a prata é inteira')
        q = l['estoque'].get(ef[2], 0) + ef[4]
        if q < 0: return _erro(ef, f'{l["nome"]} só tem {l["estoque"].get(ef[2], 0)} de {ef[2]}')
        dm = (l.get('do_morto') or {}).get(ef[2], 0)
        if ef[4] < 0 and _num(dm) and q < dm:                    # a parte que ficou junto do corpo de um morto não sai do estoque sozinha: o Mestre a solta antes, no mesmo evento
            return _erro(ef, f'{dm:g} de {ef[2]} {de(E, ef[1])} ficaram junto do corpo de quem morreu ali: não mudam de mão sozinhos (o Mestre, no mesmo evento e antes disto: '
                             f"['lugar', '{ef[1]}', 'do_morto.{ef[2]}', 'soma', -N])")
        l['estoque'][ef[2]] = q; return
    if v == 'item' and len(ef) == 3 and ef[1] == 'nasce':
        it = copy.deepcopy(ef[2])
        if not isinstance(it, dict) or it.get('tipo') not in TIPOS_ITEM or 'dur' not in it or 'cat' not in it or not it.get('nome'): return _erro(ef, 'o registro tem de sair do itens.item() (ou ser um núcleo: tipo, cat, nome, dur)')
        if it['tipo'] == 'arma' and G.viva(E) and (av_ := da_etapa('armas_var')): av_.nasce_do_mundo(E, it)      # (variedade) a arma nova do mundo pode nascer de um tipo fino
        if not _int(it['cat']) or not 0 <= it['cat'] < len(T.CATS): return _erro(ef, f'categoria fora da tabela: {it["cat"]} (vai de 0, Comum, a {len(T.CATS) - 1})')
        e = _item_magia_erro(it, legado_1b(E)) or _item4b_erro(it) or _item_hab_erro(it)
        if e: return _erro(ef, e)
        if any(isinstance(x, dict) and x.get('chave') in ('critico_19', 'sangra') for x in it.get('efeitos') or []):       # (fase 1b) a peça nova segue o catálogo, antes ou depois da entrada (a resposta 2a)
            return _erro(ef, 'o efeito de antes (o critico_19, o sangra) não nasce em peça nova: fica só na peça que já o tem (a resposta 2a: o que nasceu, nasceu), e a peça nova leva o Crítico pela categoria ou a Sangria')
        if not (isinstance(it['dur'], list) and len(it['dur']) == 2 and all(_int(x) for x in it['dur']) and 0 <= it['dur'][0] <= it['dur'][1]): return _erro(ef, 'a durabilidade é [quanto tem, quanto cabe]')
        if it.get('dono') is not None and it['dono'] not in E['gente']: return _erro(ef, f'não há a pessoa "{it["dono"]}"')
        if it.get('dono') is not None and E['gente'][it['dono']]['estado'] != 'vivo': return _erro(ef, f'{E["gente"][it["dono"]]["nome"]} morreu: não recebe peça')
        if it.get('onde') is not None and it['onde'] not in E['lugares']: return _erro(ef, f'não há o lugar "{it["onde"]}"')
        if it.get('dono') is not None and it.get('onde') is not None: return _erro(ef, 'a peça nasce com dono OU num lugar, não os dois')
        if it.get('dono') is None and it.get('onde') is None: return _erro(ef, 'a peça nasce com dono (dono=) ou num lugar (onde=): solta no nada, não existe')
        if it.get('solto') and it.get('dono') is not None: return _erro(ef, 'peça com dono não está solta')
        if not it.get('solto'): it.pop('solto', None)
        E['itens']['seq'] += 1; it['id'] = f"i{E['itens']['seq']:04d}"; it['uso'] = None; E['itens']['itens'][it['id']] = it; return
    if v == 'item' and len(ef) == 3 and ef[2] == 'some':
        if ef[1] not in E['itens']['itens']: return _erro(ef, f'não há o item "{ef[1]}" no Livro de Itens')
        del E['itens']['itens'][ef[1]]; return
    if v == 'item':
        if len(ef) != 5: return _erro(ef, "use ['item', id, campo, 'poe'|'soma', valor], ['item', 'nasce', registro] ou ['item', id, 'some']")
        it = E['itens']['itens'].get(ef[1]) if isinstance(ef[1], str) else None
        if not it: return _erro(ef, f'não há o item "{ef[1]}" no Livro de Itens')
        _, _, campo, op, val = ef
        if campo in ('dono', 'uso') and op == 'poe' and it.get(campo) and val != it.get(campo) and _presa_mal(E, it):      # (variedade) só a maldição prende o Livro
            return _erro(ef, f'a mão não larga {it["nome"]}: a maldição que veio dela anda em {E["gente"][it["dono"]]["nome"]} (quebre-a antes, no mesmo evento)')
        if campo == 'encanto': return _encanto(E, it, op, val, ef)
        if campo in ('tecnica', 'legado') and op == 'poe':     # (a parte 2, fase 2) o escrito da técnica; a peça, o caderno ou a ferramenta de um mestre morto
            x = dict(it); x[campo] = val
            if val is None: x.pop(campo, None)
            e = _item_hab_erro(x)
            if e: return _erro(ef, e)
            if val is None: it.pop(campo, None)
            else: it[campo] = copy.deepcopy(val)
            return
        if campo in ('maldita', 'benta', 'veneno') and op == 'poe':
            if val is None: it.pop(campo, None); return
            x = dict(it); x[campo] = val; e = _item_magia_erro(x, legado_1b(E))
            if e: return _erro(ef, e)
            it[campo] = copy.deepcopy(val); return
        if campo == 'dono' and op == 'poe':
            if val is not None and val not in E['gente']: return _erro(ef, f'não há a pessoa "{val}"')
            if val is not None and E['gente'][val]['estado'] != 'vivo': return _erro(ef, f'{E["gente"][val]["nome"]} morreu: não recebe peça')
            it['dono'] = val; it['uso'] = None
            if val is not None: it['onde'] = None; it.pop('solto', None); it.pop('corpo', None)
            return
        if campo == 'onde' and op == 'poe':
            if val is not None and val not in E['lugares']: return _erro(ef, f'não há o lugar "{val}"')
            if val is not None and it.get('dono'): return _erro(ef, 'peça com dono não fica largada num lugar: tire o dono antes')
            it['onde'] = val
            if val is None: it.pop('solto', None); it.pop('corpo', None)
            return
        if campo == 'solto' and op == 'poe':
            if val and (it.get('dono') or it.get('onde') is None): return _erro(ef, 'só fica solta (caída no chão) a peça sem dono que está num lugar')
            if val: it['solto'] = True
            else: it.pop('solto', None); it.pop('corpo', None)
            return
        if campo == 'sob_medida' and op == 'poe':
            if val is not None and not (isinstance(val, dict) and val.get('dono') and _num(val.get('grau', 0)) and T.SOB_MEDIDA_GRAUS[0] <= val.get('grau', 0) <= T.SOB_MEDIDA_GRAUS[1]): return _erro(ef, 'o sob medida é {dono, grau de 1 a 4}, ou nada')
            if it['tipo'] == 'nucleo': return _erro(ef, 'núcleo não se ajusta')
            it['sob_medida'] = val; return
        if campo == 'talhe' and op == 'poe':                # O TALHE DA ARMADURA (etapa 4b): o corpo para que foi feita; sem o campo, de gente; "miúdo", do pequenino e do gnomo
            if it['tipo'] != 'armadura': return _erro(ef, 'só a armadura tem talhe (a arma e o escudo servem em todo corpo)')
            if val not in (None, 'miúdo'): return _erro(ef, 'o talhe da armadura é "miúdo", ou nada (de gente)')
            d = E['gente'].get(it.get('dono')) if it.get('dono') else None
            if it.get('uso') and isinstance(d, dict) and (val or 'gente') != corpo_de(d): return _erro(ef, f'{it["nome"]} está em uso e deixaria de servir em {d["nome"]}: tire-a de uso antes, no mesmo evento')
            if val is None: it.pop('talhe', None)
            else: it['talhe'] = val
            return
        if campo == 'historia' and op == 'junta': it.setdefault('historia', []).append(str(val)); return
        if isinstance(campo, str) and campo.startswith('unica.') and op == 'poe':      # (a etapa 310, a parte 10) A MARCA que uma única deixa na peça (o fio assentado, o forro, o óleo do altar...): {o que ela vale, ate}; None a tira
            import tabelas_unicas as TU
            k_ = campo[6:]
            if k_ not in TU.HABS: return _erro(ef, f'não há a habilidade única "{k_}"')
            if val is not None and not isinstance(val, dict): return _erro(ef, 'a marca da única na peça é um registro {...}, ou nada')
            if val is None: it.get('unicas', {}).pop(k_, None)
            else: it.setdefault('unicas', {})[k_] = copy.deepcopy(val)
            if not it.get('unicas'): it.pop('unicas', None)
            return
        if campo == 'efeito' and op == 'junta':              # (a etapa dos efeitos) um efeito novo na peça: {chave, cheio?, emprestado?, contra?} (de ferramenta e, da fase 1b, de luta: o catálogo)
            import itens as IT
            if not isinstance(val, dict) or val.get('chave') not in IT.EFEITOS: return _erro(ef, f'o efeito é {{chave, cheio?, emprestado?, contra?}}, com a chave de um dos que há ({", ".join(IT.EFEITOS)})')
            if it['tipo'] not in IT.EFEITOS[val['chave']][1]: return _erro(ef, f'o efeito "{val["chave"]}" não vale em {it["tipo"]} (vale em: {", ".join(IT.EFEITOS[val["chave"]][1])})')
            if any(isinstance(e, dict) and e.get('chave') == val['chave'] for e in it.get('efeitos') or []): return _erro(ef, f'{it["nome"]} já tem o efeito "{val["chave"]}"')
            e = _efeito_erro(it, val, novo=True, legado=legado_1b(E))
            if e: return _erro(ef, e)
            it.setdefault('efeitos', []).append(copy.deepcopy(val)); return
        if campo == 'efeito' and op in ('gasta', 'tira'):    # (fase 1b, 9.5) gasta: marca um uso do dia (o Imortal: um por dia; recusa se o dia já não dá) · tira: o efeito sai (o erro desfeito; na fase 5, o vidro partido, a Sede quebrada)
            import tabelas_efeitos as TE
            i = next((n for n, e in enumerate(it.get('efeitos') or []) if isinstance(e, dict) and e.get('chave') == val), None)
            if i is None: return _erro(ef, f'{it["nome"]} não tem o efeito "{val}"')
            if op == 'tira': it['efeitos'].pop(i); return
            x = it['efeitos'][i]
            if (TE.EFEITOS.get(val) or {}).get('usos') != 'dia': return _erro(ef, f'"{val}" não tem uso do dia (o Imortal tem um por dia; o que é por luta não volta ao estado)')
            g = x.get('gasto') if isinstance(x.get('gasto'), dict) else None; dia = E['relogio']['dia']
            if g and g.get('dia') == dia: return _erro(ef, f'o {TE.EFEITOS[val]["nome"]} de {it["nome"]} já foi gasto hoje (um por dia)')
            x['gasto'] = dict(dia=dia, n=1); return
        if campo == 'teto_efeitos' and op == 'poe':          # (a bancada inteira) a peça que cresce com o dono: uma casa a mais, até o da categoria mais 2
            x = dict(it, teto_efeitos=val); e = _campos_faixa_erro(x, legado_1b(E))
            if e: return _erro(ef, e)
            it['teto_efeitos'] = val; return
        if campo == 'efeitos_livres' and op in ('poe', 'soma'):     # os efeitos que a faixa (ou a obra-prima) ainda deixa escolher
            q = (val if op == 'poe' else (it.get('efeitos_livres') or 0) + val) if _int(val) else None
            if q is None or q < 0: return _erro(ef, 'os efeitos por escolher são um número inteiro, de zero para cima')
            if q and __import__('tabelas_vestes_coro').sem_efeito(it): return _erro(ef, f'{it["nome"]} vai por cima: não leva efeito')      # (variedade)
            if q < (it.get('cheios_livres') or 0): return _erro(ef, f'{it["nome"]} ficaria com mais cheios ({it.get("cheios_livres")}) do que efeitos por escolher ({q}): tire os cheios antes, no mesmo evento')
            if (len(it.get('efeitos') or []) + q) > _teto_ef(it): return _erro(ef, f'{it["nome"]} passaria do teto de efeitos dela ({_teto_ef(it)})')
            if q: it['efeitos_livres'] = q
            else: it.pop('efeitos_livres', None)
            return
        if campo == 'cheios_livres' and op in ('poe', 'soma'):      # (a parte 2, fase 1a) quantos dos efeitos por escolher podem ser cheios (o número da categoria de cima)
            q = (val if op == 'poe' else (it.get('cheios_livres') or 0) + val) if _int(val) else None
            if q is None or q < 0: return _erro(ef, 'os cheios por escolher são um número inteiro, de zero para cima')
            if q > (it.get('efeitos_livres') or 0): return _erro(ef, f'{it["nome"]} não tem tantos efeitos por escolher para encher ({it.get("efeitos_livres") or 0}): um cheio por efeito')
            if q: it['cheios_livres'] = q
            else: it.pop('cheios_livres', None)
            return
        if campo == 'nome' and op == 'poe' and val: it['nome'] = str(val); return
        if campo == 'uso' and op == 'poe':
            if val not in (None,) + PARTES_VESTE: return _erro(ef, f'uso desconhecido: "{val}" (arma, arma2, escudo, veste, foco, pescoco ou nada)')
            if val and not it.get('dono'): return _erro(ef, 'peça sem dono não se veste')
            if val and it['tipo'] != USO_DO_TIPO[val]: return _erro(ef, f'{it["nome"]} é {it["tipo"]}: não vai em "{val}"')
            if val == 'veste' and not serve(it, E['gente'][it['dono']]):
                d = E['gente'][it['dono']]
                return _erro(ef, f'{it["nome"]} é de {"gente miúda" if it.get("talhe") == "miúdo" else "gente grande"}: não serve no corpo de {d["nome"]}. Um ferreiro a ajusta (`oficio.py ajustar {it.get("id", "ITEM")} para={it["dono"]}`)')
            it['uso'] = val; return
        if campo == 'dur' and op == 'soma' and _num(val):
            if it['tipo'] in ('nucleo', 'elixir', 'escrito', 'chave'): return _erro(ef, f'{it["tipo"]} não gasta nem se conserta')
            it['dur'][0] = max(0, min(it['dur'][1], it['dur'][0] + int(val))); return
        if campo == 'dur_max' and op == 'soma' and G.vale(E):      # (variedade)
            if it['tipo'] in ('nucleo', 'elixir', 'escrito', 'chave'): return _erro(ef, f'{it["tipo"]} não gasta: não tem o que baixar')      # (variedade)
            if not _int(val) or val >= 0: return _erro(ef, 'o que a peça aguenta só baixa: um número inteiro, menor que zero')      # (variedade)
            it['dur'][1] = max(1, it['dur'][1] + val); it['dur'][0] = min(it['dur'][0], it['dur'][1]); return      # (variedade)
        return _erro(ef, 'no item muda-se: dono, uso, onde, solto, sob_medida, nome, maldita, benta, veneno, talhe, tecnica, legado (poe) · unica.CHAVE (poe) · dur (soma) · historia, efeito (junta, gasta, tira) · efeitos_livres, cheios_livres (poe, soma) · encanto (grava, gasta, apaga)')
    if v == 'mundo': return _mundo(E, ef)
    return _erro(ef, f'verbo desconhecido: "{v}" (os que existem: relogio, pessoa, ferida, estoque, lugar, item, obra, maldicao, mundo)')


# ---------- a etapa final no gravador (as formas: projeto/ETAPA_FINAL.md, seções 1 a 3) ----------
PESSOA_REGIAO = ('casa', 'pais', 'memoria', 'fama', 'querer', 'papel', 'guilda', 'rival', 'herdeiro', 'jogador')
NASCE_REGIAO = ('casa', 'pais', 'memoria', 'fama', 'querer', 'papel', 'guilda', 'rival')       # o que a pessoa pode trazer ao nascer (os laços, à parte)
REGIAO_EVENTOS = dict(casa=('gera', 'mestre', 'heranca'), pais=('gera', 'mestre'), papel=('gera', 'mestre'), rival=('gera', 'mestre'),
                      herdeiro=('herdeiro', 'mestre', 'heranca'), jogador=('heranca',))      # os campos que só entram em certos eventos (os outros: em todos)


def _secao(E, nome):
    """uma seção do mundo.json (o dicionário ou a lista; ausente: vazia)"""
    W = E.get('mundo') or {}
    return W.get(nome) or ([] if nome in M.SECOES_LISTA else {})


def _memoria_ok(x):
    return isinstance(x, dict) and _int(x.get('dia')) and isinstance(x.get('o_que'), str) and x['o_que'] and _int(x.get('peso')) and -M.MEMORIA_PESO <= x['peso'] <= M.MEMORIA_PESO \
        and (x.get('de') is None or isinstance(x['de'], str))


def _regiao_erro(E, pid, p, campo, v):
    """o que um campo da etapa final aceita na pessoa (None: aceita). Serve ao gravador, ao nascer e aos invariantes."""
    if campo == 'casa': return None if v is None or v in _secao(E, 'casas') else f'não há a casa "{v}" (mundo.casas)'
    if campo == 'pais': return None if isinstance(v, list) and len(v) <= 2 and all(isinstance(x, str) and x for x in v) else 'os pais são uma lista de até dois ids'
    if campo == 'memoria': return None if isinstance(v, list) and len(v) <= M.MEMORIA_MAX and all(_memoria_ok(x) for x in v) else f'a memória é uma lista de até {M.MEMORIA_MAX} fatos {{dia, de, o_que, peso de −{M.MEMORIA_PESO} a {M.MEMORIA_PESO}}}'
    if campo == 'fama': return None if _num(v) else 'a fama é um número'
    if campo == 'querer': return None if v is None or (isinstance(v, dict) and isinstance(v.get('o_que'), str) and v['o_que']) else 'o querer é {o_que, alvo, ate}, ou nada'
    if campo == 'papel': return None if v is None or v in M.PAPEIS else f'o papel é um de: {", ".join(M.PAPEIS)}'
    if campo == 'guilda': return None if v is None or v in _secao(E, 'guildas') else f'não há a guilda "{v}" (mundo.guildas)'
    if campo in ('rival', 'jogador'): return None if v in (None, True, False) else f'"{campo}" é sim (True) ou nada'
    if campo == 'herdeiro':
        if v is None: return None
        if not p.get('jogador'): return 'só o personagem do jogador nomeia herdeiro'
        q = E['gente'].get(v) if isinstance(v, str) else None
        if not isinstance(q, dict) or v == pid: return f'o herdeiro é outra pessoa que existe (veio "{v}")'
        if q.get('estado') != 'vivo': return f'{q["nome"]} morreu: não herda'
        return None
    return None


def _pessoa_regiao(E, pid, p, campo, raiz, sub, op, val, ef):
    """os verbos da etapa final na pessoa: os laços, a memória (junta), a fama (soma), o resto (poe)"""
    if raiz == 'lacos':
        if not sub or op != 'poe': return _erro(ef, "os laços mudam por ['pessoa', id, 'lacos.OUTRO', 'poe', tipo ou None]")
        if sub not in E['gente'] or sub == pid: return _erro(ef, f'o laço é com outra pessoa que existe (veio "{sub}")')
        if val is not None and val not in M.LACOS: return _erro(ef, f'o laço é um de: {", ".join(M.LACOS)}')
        d = p.setdefault('lacos', {})
        if val is None: d.pop(sub, None)
        else: d[sub] = val
        if not d: p.pop('lacos', None)
        return
    if campo == 'memoria' and op == 'junta':
        if not _memoria_ok(val): return _erro(ef, f'o fato da memória é {{dia, de, o_que, peso de −{M.MEMORIA_PESO} a {M.MEMORIA_PESO}}}')
        L = list(p.get('memoria') or []) + [copy.deepcopy(val)]
        while len(L) > M.MEMORIA_MAX: L.pop(min(range(len(L)), key=lambda i: (abs(L[i]['peso']), L[i]['dia'])))      # sai o de menor peso; entre iguais, o mais velho
        p['memoria'] = L; return
    if campo == 'fama' and op == 'soma':
        if not _num(val): return _erro(ef, 'a fama soma um número')
        p['fama'] = (p.get('fama') or 0) + val; return
    if op != 'poe': return _erro(ef, f'"{campo}" só aceita "poe"' + (' (e "junta")' if campo == 'memoria' else ' (e "soma")' if campo == 'fama' else ''))
    if campo == 'jogador' and val:
        if any(q.get('jogador') and q.get('estado') == 'vivo' for k, q in E['gente'].items() if k != pid and isinstance(q, dict)): return _erro(ef, 'o personagem do jogador está vivo: ninguém assume no lugar dele')
        if p.get('estado') != 'vivo': return _erro(ef, f'{p["nome"]} morreu: não assume')
    e = _regiao_erro(E, pid, p, campo, val)
    if e: return _erro(ef, e)
    if val is None: p.pop(campo, None)
    else: p[campo] = copy.deepcopy(val)


def _viagem_erro(E, v, pid=None):
    """a forma da viagem aberta (marca.viagem): o texto do erro, ou None"""
    if not isinstance(v, dict): return 'é um registro {estrada, sai, para, feitos, longe, com, fase...} (em quem vai junto: {de: quem comanda})'
    if v.get('de') is not None: return None if v['de'] in E['gente'] and v['de'] != pid else f'diz que foi junto com quem não há: "{v["de"]}"'
    s = E['lugares'].get(v.get('estrada')) if isinstance(v.get('estrada'), str) else None
    if not isinstance(s, dict) or s.get('tipo') != 'estrada': return f'não diz uma estrada que existe ("{v.get("estrada")}")'
    pt = s.get('ponta') or []
    if v.get('sai') not in pt or v.get('para') not in pt or v.get('sai') == v.get('para'): return 'não sai de uma ponta da estrada para a outra'
    if not (_int(v.get('longe')) and v['longe'] >= 1 and _int(v.get('feitos', 0)) and 0 <= v.get('feitos', 0) <= v['longe']): return 'tem os blocos fora da conta (feitos de zero até o longe)'
    if not isinstance(v.get('com', []), list) or any(c not in E['gente'] for c in v.get('com', [])): return 'tem em "com" quem não existe'
    if v.get('fase', 'anda') not in ('anda', 'encontro', 'luta'): return 'tem a fase torta (anda, encontro ou luta)'
    if v.get('fase') == 'luta' and not isinstance(v.get('luta'), str): return 'está em luta sem o arquivo dela'
    return None


def _mundo_forma(E, sec, rid, r):
    """a forma de um registro de uma seção do mundo.json (None: certo). As ligações com o resto do mundo são do valida."""
    Ls = E['lugares']
    if sec in M.SECOES_LISTA:
        if sec == 'cronica': return None if isinstance(r, dict) and _int(r.get('ano')) and isinstance(r.get('texto'), str) and r['texto'] else 'a crônica junta {ano, texto, onde, tags}'
        return None if isinstance(r, dict) and _int(r.get('dia')) and isinstance(r.get('texto'), str) and r['texto'] else 'a janela junta {dia, texto}'
    if not isinstance(r, dict): return f'o registro de "{sec}" é um dicionário'
    if sec in ('casas', 'reinos', 'guildas', 'fora') and not (isinstance(r.get('nome'), str) and r['nome']): return f'o registro de "{sec}" pede um nome'      # (variedade)
    if sec == 'casas' and r.get('tipo', 'comum') not in ('nobre', 'comum'): return 'a casa é nobre ou comum'
    if sec == 'guildas' and r.get('sede') not in Ls: return 'a guilda tem sede num lugar que existe'
    if sec == 'frentes':
        if r.get('tipo') not in M.FRENTE_TIPOS: return f'a frente é de um tipo: {", ".join(M.FRENTE_TIPOS)}'
        if not (_int(r.get('passo')) and 0 <= r['passo'] <= M.FRENTE_PASSOS): return f'o passo da frente vai de 0 a {M.FRENTE_PASSOS}'
        if not (isinstance(r.get('nome'), str) and r['nome']): return 'a frente pede um nome'
        if r.get('fim') not in (None,) + M.FRENTE_FINS: return 'o fim da frente é desfecho ou barrada, ou nada'
        if r.get('onde') is not None and r['onde'] not in Ls: return 'a frente acontece num lugar que existe'
        ps = r.get('passos')
        if not (isinstance(ps, list) and len(ps) == M.FRENTE_PASSOS and all(isinstance(x, str) for x in ps)): return f'a frente traz os {M.FRENTE_PASSOS} passos (textos)'
        return None
    if sec == 'missoes':
        if r.get('tipo') not in M.MISSAO_TIPOS: return f'a missão é de um tipo: {", ".join(M.MISSAO_TIPOS)}'
        if r.get('estado') not in M.MISSAO_ESTADOS: return f'o estado da missão é um de: {", ".join(M.MISSAO_ESTADOS)}'
        if r.get('onde') not in Ls: return 'a missão está num quadro de um lugar que existe'
        if not (_int(r.get('paga')) and r['paga'] >= 0 and _int(r.get('prazo'))): return 'a missão tem paga (prata, inteira) e prazo (o dia)'
        return __import__('porta').torta(r) if r.get('briga') is not None or r.get('troca') is not None else None      # (a equipe, porta) o que a missão de perto traz a mais: a conta da briga e a paga sem prata
    if sec == 'caixa':
        op = r.get('opcoes')
        if not (isinstance(r.get('pede'), str) and r['pede'] and _int(r.get('prazo'))): return 'o pedido da caixa tem o que pede e o prazo (o dia)'
        if not (isinstance(op, dict) and len(op) >= 2 and all(isinstance(k, str) and len(k) == 1 and k.isalpha() and isinstance(t, str) for k, t in op.items())): return 'o pedido tem pelo menos duas opções, cada uma com uma letra'
        if r.get('padrao') not in op: return 'o padrão do pedido é uma das opções dele'
        ef = r.get('efeitos') or {}
        if not (isinstance(ef, dict) and all(k in op and isinstance(v, list) for k, v in ef.items())): return 'os efeitos do pedido são {letra: [efeitos]}'
        if r.get('fim') is not None and r['fim'] not in op: return 'o pedido resolvido diz a letra que valeu'
        return None
    if sec == 'feitos':                                     # (a parte 2, fase 3) o feito primeiro ganho: {quem, dia, ev} (ou o morto da crônica: {quem: None, morto, ano, cronica: True})
        TD = _tdn()
        if rid not in TD.FEITOS: return f'o feito primeiro é um do banco ({", ".join(TD.FEITOS)})'
        if r.get('cronica'): return None if isinstance(r.get('morto'), str) and r['morto'] else 'o feito que a crônica fecha diz o morto que o fez'
        return None if isinstance(r.get('quem'), str) and r['quem'] in E['gente'] and _int(r.get('dia')) else 'o feito primeiro é {quem (uma pessoa que existe), dia, ev}'
    if sec == 'classes':                                    # (a parte 2, fase 4) só o que mudou: {dono, fechada, ofertas, ...} (as geradas se calculam na hora)
        if not _tcl().existe(rid): return f'não há a classe "{rid}"'
        return None if r.get('dono') is None or r['dono'] in E['gente'] else 'o dono da classe é uma pessoa que existe'
    if sec == 'medidas':
        if rid not in _tdn().MEDIDAS and rid not in _tcl().MEDIDAS: return f'a medida é uma de: {", ".join(list(_tdn().MEDIDAS) + list(_tcl().MEDIDAS))}'
        v = r.get('valores')
        if not (isinstance(v, dict) and all(isinstance(k, str) and _num(x) for k, x in v.items())): return 'a medida é {valores: {PID: n}, lider, desde}'
        return None if r.get('lider') is None or r['lider'] in E['gente'] else 'o líder da medida é uma pessoa que existe'
    if sec == 'noticias':
        if not (_int(r.get('dia')) and r.get('onde') in Ls and isinstance(r.get('texto'), str) and r['texto']): return 'a notícia é {dia, onde (um lugar que existe), texto, peso, chegou}'
        ch = r.get('chegou') or {}
        if not (isinstance(ch, dict) and all(k in Ls and isinstance(x, list) and len(x) == 2 and all(_int(y) for y in x) for k, x in ch.items())): return 'a notícia diz onde chegou: {lugar: [dia, saltos]}'
        return None
    return None


def _mundo(E, ef):
    """o verbo do mundo.json (a forma: projeto/ETAPA_FINAL.md, seção 1)"""
    W = E.setdefault('mundo', {})
    if len(ef) < 4 or ef[1] not in M.SECOES_MUNDO: return _erro(ef, f'a seção do mundo é uma de: {", ".join(M.SECOES_MUNDO)}')
    sec = ef[1]
    if sec in M.SECOES_LISTA:
        if len(ef) != 4 or ef[2] != 'junta': return _erro(ef, f"use ['mundo', '{sec}', 'junta', registro]")
        e = _mundo_forma(E, sec, None, ef[3])
        if e: return _erro(ef, e)
        W[sec] = list(W.get(sec) or []) + [copy.deepcopy(ef[3])]; return
    if sec in M.SECOES_UNICAS:
        if len(ef) != 5 or not isinstance(ef[2], str) or not ef[2] or ef[3] not in ('poe', 'soma'): return _erro(ef, f"use ['mundo', '{sec}', 'CAMPO', 'poe'|'soma', valor]")
        d = W.setdefault(sec, {}); raiz, _, sub = ef[2].partition('.')
        if sub and not isinstance(d.get(raiz, {}), dict): return _erro(ef, f'"{raiz}" não tem partes')
        alvo = d.setdefault(raiz, {}) if sub else d; k = sub or raiz
        if ef[3] == 'soma':
            if not _num(ef[4]) or not _num(alvo.get(k, 0)): return _erro(ef, f'"{ef[2]}" não é número: não se soma')
            alvo[k] = alvo.get(k, 0) + ef[4]
        elif ef[4] is None: alvo.pop(k, None)
        else: alvo[k] = copy.deepcopy(ef[4])
        return
    D = W.setdefault(sec, {})
    if len(ef) == 5:
        _, _, rid, op, reg = ef
        if op != 'poe' or not isinstance(rid, str) or not rid: return _erro(ef, f"use ['mundo', '{sec}', ID, 'poe', registro ou None]")
        if reg is None: D.pop(rid, None); return
        e = _mundo_forma(E, sec, rid, reg)
        if e: return _erro(ef, e)
        D[rid] = copy.deepcopy(reg); return
    if len(ef) == 6:
        _, _, rid, campo, op, val = ef
        r = D.get(rid) if isinstance(rid, str) else None
        if not isinstance(r, dict): return _erro(ef, f'não há "{rid}" em mundo.{sec}')
        if not isinstance(campo, str) or not campo or op not in ('poe', 'soma', 'junta'): return _erro(ef, f"use ['mundo', '{sec}', ID, 'CAMPO', 'poe'|'soma'|'junta', valor]")
        novo = copy.deepcopy(r); raiz, _, sub = campo.partition('.')
        if sub and not isinstance(novo.get(raiz, {}), dict): return _erro(ef, f'"{raiz}" não tem partes')
        alvo = novo.setdefault(raiz, {}) if sub else novo; k = sub or raiz
        if op == 'soma':
            if not _num(val) or not _num(alvo.get(k, 0)): return _erro(ef, f'"{campo}" não é número: não se soma')
            alvo[k] = alvo.get(k, 0) + val
        elif op == 'junta':
            if not isinstance(alvo.get(k, []), list): return _erro(ef, f'"{campo}" não é lista: não se junta')
            alvo[k] = list(alvo.get(k) or []) + [copy.deepcopy(val)]
        elif val is None: alvo.pop(k, None)
        else: alvo[k] = copy.deepcopy(val)
        e = _mundo_forma(E, sec, rid, novo)
        if e: return _erro(ef, e)
        D[rid] = novo; return
    return _erro(ef, f"use ['mundo', '{sec}', ID, 'poe', registro] ou ['mundo', '{sec}', ID, 'CAMPO', 'poe'|'soma'|'junta', valor]")


# ---------- a etapa da magia no gravador (as formas: projeto/ETAPA_MAGIA.md, seções 1 a 7) ----------
PESSOA_MAGIA = ('talento', 'dom', 'inclinacao', 'mana', 'feitico', 'tradicao', 'voto', 'laco', 'divida', 'funda', 'mana_funda')
NASCE_MAGIA = ('talento', 'dom', 'inclinacao', 'feiticos', 'tradicao', 'voto', 'laco', 'divida', 'mana')     # o que a pessoa pode trazer ao nascer (a Mana por último: o máximo depende do resto)


def _magia_erro(E, p, campo, v):
    """o que um campo da magia aceita (None: aceita). Serve ao gravador, ao nascer e aos invariantes."""
    if campo == 'talento':
        if v is None: return None
        return None if isinstance(v, dict) and all(k in TT.CAMINHOS and _int(g) and g in TT.TALENTO for k, g in v.items()) else f'o talento é {{caminho: grau de −2 a 2}} (os caminhos: {", ".join(TT.CAMINHOS)})'
    if campo == 'dom': return None if isinstance(v, dict) and len(v) <= 1 and all(k in TT.CAMINHOS and _int(g) and g in TT.DOM for k, g in v.items()) else 'o dom é {caminho: 1 ou 2}, num caminho só ({}: sem dom)'
    if campo == 'inclinacao':
        if v is not None and v not in TT.CAMINHOS: return f'a inclinação é um caminho ({", ".join(TT.CAMINHOS)})'
        return None if v is None or p.get('jogador') or p.get('estado') == 'morto' else 'só o personagem do jogador tem inclinação'      # o personagem que morreu (e passou a vez ao herdeiro) guarda a dele
    if campo == 'mana': return None if _num(v) and 0 <= v <= mana_max(p) else f'a Mana vai de 0 a {mana_max(p)}'
    if campo == 'feiticos': return None if isinstance(v, list) and all(x in T.FEITICOS for x in v) and len(set(v)) == len(v) else 'os feitiços sabidos são uma lista de nomes da tabela (tabelas.FEITICOS), sem repetir'
    if campo == 'tradicao': return None if v is None or v in T.TRADICOES else f'a tradição é uma de: {", ".join(T.TRADICOES)}'
    if campo == 'voto':
        return None if v is None or (isinstance(v, dict) and v.get('qual') in M.VOTOS and v.get('santuario') in E['lugares'] and _int(v.get('dia', 0))) else f'o voto é {{qual: {" | ".join(M.VOTOS)}, santuario: um lugar que existe, dia}}'
    if campo == 'laco': return None if v is None or (isinstance(v, dict) and v.get('ermo') in E['lugares'] and _int(v.get('dia', 0))) else 'o laço é {ermo: um lugar que existe, dia}'
    if campo == 'divida': return None if _num(v) and v >= 0 else 'a dívida é um número de zero para cima'
    if campo == 'funda': return None if v is None or (_int(v) and 0 <= v < len(T.CATS)) else 'a ferida funda é uma categoria (0 a 7), ou nada'
    if campo == 'mana_funda': return None if v is None or (_int(v) and v >= 0) else 'a Mana funda (o preço do grau 5) é o dia em que ela acaba (um inteiro), ou nada'
    return None


def _pessoa_magia(E, pid, p, campo, op, val, ef):
    """os verbos da magia na pessoa (seção 7 do contrato)"""
    if campo == 'feitico':
        if op not in ('aprende', 'esquece') or val not in T.FEITICOS: return _erro(ef, f'use ["pessoa", id, "feitico", "aprende"|"esquece", NOME] (os feitiços: {", ".join(T.FEITICOS)})')
        L = p.setdefault('feiticos', [])
        if op == 'aprende' and val not in L: L.append(val)
        if op == 'esquece' and val in L: L.remove(val)
        return
    if campo == 'voto' and op == 'quebra':
        v = p.get('voto')
        if not isinstance(v, dict): return _erro(ef, f'{p["nome"]} não tem voto para quebrar')
        if v.get('quebrado') is None: v['quebrado'] = E['relogio']['dia']; v['como'] = str(val)
        return
    if campo in ('mana', 'divida') and op == 'soma':
        if not _num(val): return _erro(ef, f'"{campo}" soma um número')
        if campo == 'mana': p['mana'] = max(0, min(mana_max(p), mana(p, dorme=False) + val)); return      # (variedade) a que dorme continua lá, e volta inteira com o nome
        q = (p.get('divida') or 0) + val
        if q < 0: return _erro(ef, f'{p["nome"]} só deve {p.get("divida") or 0}')
        p['divida'] = q; return
    if op != 'poe': return _erro(ef, f'"{campo}" só aceita "poe"' + (' (e "soma")' if campo in ('mana', 'divida') else ' (e "quebra")' if campo == 'voto' else ''))
    if campo in ('talento', 'divida') and val is None: return _erro(ef, f'"{campo}" não se põe em nada')
    e = _magia_erro(E, p, campo, val)
    if e: return _erro(ef, e)
    if campo == 'talento': p['talento'] = {k: g for k, g in val.items() if g}
    elif val is None and campo in ('funda', 'mana_funda'): p.pop(campo, None)
    else: p[campo] = copy.deepcopy(val)
    if campo == 'mana_funda' and _num(p.get('mana')) and p['mana'] > mana_max(p): p['mana'] = mana_max(p)      # (fase 5b) a Mana funda: a de agora cabe na máxima nova


# ---------- a parte 2, fase 2: as habilidades (DESENHO 9.1 e 9.5; os números no tabelas_habilidades.py) ----------
HAB_GRAU_EVENTOS = ('gera', 'mestre', 'entrada', 'classe', 'arvore')      # só nestes eventos a habilidade nasce acima do Iniciante (a vida que a mão explica; a mão do Mestre; (fase 4) a classe põe a assinatura no grau da raridade)
# (9.5, com os tipos que o motor usa de fato) em que eventos cada verbo de habilidade entra: a marca e a de dia usada, nas cenas com risco (a luta, a obra que remata, a fala,
# o tratamento) e na subida; o feito, nas cenas que podem ter dureza 5 (a luta, a obra, a fala); o grau, só na subida (o evento "habilidade") e na mão do Mestre; nascer e
# esquecer, nos eventos das origens (o estalo e o legado vão no evento da luta; o livro, no do estudo). Fora do "mestre", a marca de uma cena vai de 0 a 6 por habilidade e por
# pessoa, e o feito é um só (os freios 2 e 6 no gravador).
HAB_MARCA_EVENTOS = ('luta', 'forjar', 'fala', 'cura', 'habilidade', 'mestre')
HAB_FEITO_EVENTOS = ('luta', 'forjar', 'fala', 'mestre')
HAB_SOBE_EVENTOS = ('habilidade', 'mestre')
HAB_APRENDE_EVENTOS = ('habilidade', 'classe', 'mestre', 'gera', 'entrada', 'luta', 'estudar', 'arvore')
HAB_COPIA_EVENTOS = ('habilidade', 'mestre')


def _hab_tipo_erro(tipo, ef):
    """o verbo de habilidade cabe neste tipo de evento? (None: cabe)"""
    campo, op = ef[2], ef[3]; raiz = campo.partition('.')[0]
    if campo == 'habilidade': ok = HAB_APRENDE_EVENTOS; o_que = 'nascer ou esquecer uma habilidade'
    elif campo == 'talho' or raiz == 'copia': ok = HAB_COPIA_EVENTOS; o_que = 'a tentativa de cópia e o talho'
    elif op == 'grau': ok = HAB_SOBE_EVENTOS; o_que = 'o grau'
    elif op == 'feito': ok = HAB_FEITO_EVENTOS; o_que = 'o feito'
    elif op == 'pendor': ok = HAB_SOBE_EVENTOS; o_que = 'o jeito da técnica'      # (a equipe, evolui)
    else: ok = HAB_MARCA_EVENTOS; o_que = 'a marca e a de dia usada'
    return None if tipo in ok else f'{o_que} só entra em evento ' + ', '.join(ok)


def _feito_da_marca(tipo, ef, efeitos):
    """(a equipe, catálogo) o feito das habilidades de ofício (a caça, a estrada, a bancada) entra no evento 'habilidade' em que a marca daquela cena entra; o feito sozinho, fora de uma cena, continua recusado"""
    return tipo == 'habilidade' and ef[3] == 'feito' and any(isinstance(x, (list, tuple)) and len(x) == 5 and x[:4] == ['pessoa', ef[1], ef[2], 'soma'] and _int(x[4]) and x[4] > 0 for x in efeitos)


def _th():
    import tabelas_habilidades as H
    return H


def _hab_kind(org): return str(org or '').split(':')[0]


def _hab_reg_erro(p, k, r, E=None):      # (variedade)
    """o que um registro de habilidade aceita (None: aceita). Serve ao gravador e aos invariantes."""
    H = _th()
    if k not in H.HABILIDADES: return f'habilidade desconhecida: "{k}"'
    if H.HABILIDADES[k].get('gesto'): return f'{k}: o gesto é de quem tem a arma na mão, e não se aprende'      # (a equipe, novas)
    if not isinstance(r, dict): return f'{k}: o registro é {{grau, marcas, origem, desde, dia_grau, feitos, usada}}'
    g = r.get('grau', 0); kind = _hab_kind(r.get('origem'))
    if not _int(g) or not 0 <= g <= H.GM: return f'{k}: o grau vai de 0 (Iniciante) a {H.GM} (Grão-Mestre)'
    if not _num(r.get('marcas', 0)) or r.get('marcas', 0) < 0: return f'{k}: as marcas nunca ficam abaixo de zero'
    if kind not in H.ORIGEM_TETO or kind == 'criada' and E is not None and not G.vale(E): return f'{k}: a origem é uma de: classe:X, mestre[:PID], licao, estalo, livro[:IID], legado[:PID], copia (veio "{r.get("origem")}")'      # (variedade) `criada`: só no mundo que já recebeu a etapa
    if H.apelao(k) and (kind not in H.APELAO_SO_DE or (kind == 'classe' and not _classe_lendaria(r.get('origem')))): return f'{k}: o apelão de habilidade só nasce de legado ou de classe Lendária, sem exceção'
    if g > H.ORIGEM_TETO[kind]: return f'{k}: a origem ({H.ORIGEM_DIZ[kind]}) para no {H.GRAUS[H.ORIGEM_TETO[kind]]}'
    if kind == 'classe' and g > _teto_classe(p, k, r.get('origem')): return f'{k}: a classe ({_tcl().raridade(str(r.get("origem")).split(":", 1)[-1]) or "?"}) para no {H.GRAUS[_teto_classe(p, k, r.get("origem"))]}'
    if not isinstance(r.get('feitos', []), list): return f'{k}: os feitos são uma lista'
    if r.get('pendor') is not None and __import__('evolui').reg_erro(k, r): return __import__('evolui').reg_erro(k, r)      # (a equipe, evolui) o jeito que a técnica ganhou
    if g >= 4 and len(r.get('feitos') or []) < g - 3 - (1 if kind == 'arvore' else 0): return f'{k}: o {H.GRAUS[g]} pede o feito ({H.FEITO_DO_GRAU[g]}): {len(r.get("feitos") or [])} de {g - 3}'      # (a build) o nó IV dá o Mestre sem o feito
    if p is not None and isinstance(p.get('maestria'), dict):
        import habilidade, talento
        tt = H.TETO_TALENTO.get(talento.grau(p, habilidade.caminho_hab(p, k)))
        if tt is not None and g > tt: return f'{k}: o talento em {habilidade.caminho_hab(p, k)} para no {H.GRAUS[tt]}'
    return None


def _grau_erro(E, pid, k):
    """(depois do evento ensaiado) o grau novo da habilidade cabe? as marcas vezes o talento, a mão no caminho, o feito do Mestre e do Grão-Mestre, o teto da origem e do talento"""
    import habilidade
    H = _th(); p = E['gente'][pid]; r = (p.get('habilidades') or {}).get(k) or {}; g = r.get('grau', 0)
    if g > habilidade.teto_de(p, k, r): return f'{H.HABILIDADES[k]["nome"]} para no {H.GRAUS[habilidade.teto_de(p, k, r)]} nesta pessoa (a origem ou o talento)'
    if r.get('marcas', 0) < habilidade.pede_marcas(p, k, g): return f'{H.HABILIDADES[k]["nome"]}: o {H.GRAUS[g]} pede {habilidade.pede_marcas(p, k, g)} marcas (tem {r.get("marcas", 0)})'
    if habilidade.mao_no(p, k) < H.MAO_DO_GRAU[g]: return f'{H.HABILIDADES[k]["nome"]}: o {H.GRAUS[g]} pede a mão de {T.MAESTRIAS[H.MAO_DO_GRAU[g]]} em {habilidade.caminho_hab(p, k)}'
    if g >= 4 and len(r.get('feitos') or []) < g - 3 - (1 if _hab_kind(r.get('origem')) == 'arvore' else 0): return f'{H.HABILIDADES[k]["nome"]}: o {H.GRAUS[g]} pede o feito ({H.FEITO_DO_GRAU[g]})'
    return None


ARVORE_EVENTOS = ('arvore', 'mestre', 'gera', 'entrada')


def _pessoa_arvore(E, pid, p, op, val, ef):
    """(a build, REGRAS 37) ['pessoa', id, 'arvore', 'poe', CHAVE]: o nó comprado (tudo conferido: a forquilha, o degrau, a mão, os pontos, a vaga). Nada se desfaz (4a)."""
    import arvore
    if _TIPO[0] not in ARVORE_EVENTOS: return _erro(ef, 'o nó da árvore só entra em evento ' + ', '.join(ARVORE_EVENTOS))
    if op != 'poe': return _erro(ef, "use ['pessoa', id, 'arvore', 'poe', CHAVE] (a escolha é para a vida: nada se tira)")
    r = arvore.recusa(p, val)
    if r: return _erro(ef, r)
    p.setdefault('arvore', []).append(val)


def _pessoa_hab(E, pid, p, campo, raiz, sub, op, val, ef):
    """os verbos das habilidades na pessoa (9.5): aprende, esquece, a marca, o grau (só +1 e um por dia), o feito, a de dia usada, a cópia (3 fecha), o talho"""
    H = _th(); dia = E['relogio']['dia']; hb = p.get('habilidades') if isinstance(p.get('habilidades'), dict) else None
    if p.get('estado') == 'morto' and op not in ('esquece',): return _erro(ef, f'{p["nome"]} morreu: não aprende nem sobe')
    if campo == 'habilidade':
        if op == 'esquece':
            if not hb or val not in hb: return _erro(ef, f'{p["nome"]} não tem a habilidade "{val}"')
            hb.pop(val); return
        if op != 'aprende' or not isinstance(val, dict): return _erro(ef, "use ['pessoa', id, 'habilidade', 'aprende', {chave, origem, grau?}] ou 'esquece', CHAVE")
        k = val.get('chave'); org = val.get('origem'); kind = _hab_kind(org); g = val.get('grau', 0)
        if k not in H.HABILIDADES: return _erro(ef, f'habilidade desconhecida: "{k}" (o catálogo: tabelas_habilidades.HABILIDADES)')
        if H.HABILIDADES[k].get('gesto'): return _erro(ef, f'{H.HABILIDADES[k]["nome"]} é o gesto de quem tem a arma na mão: ninguém o aprende, e ele não ocupa vaga')      # (a equipe, novas)
        if kind not in H.ORIGEM_TETO or kind == 'criada' and not G.vale(E): return _erro(ef, f'a origem é uma de: classe:X, mestre[:PID], licao, estalo, livro[:IID], legado[:PID], copia (veio "{org}")')      # (variedade) `criada`: só no mundo que já recebeu a etapa
        if kind not in H.letras_origem(k) + ('classe', 'copia', 'arvore') and not (kind == 'licao' and _TIPO[0] in CLASSE_EVENTOS['deixa']): return _erro(ef, f'{H.HABILIDADES[k]["nome"]} não nasce {H.ORIGEM_DIZ[kind]} (as origens dela: {", ".join(H.ORIGEM_DIZ[x] for x in H.letras_origem(k))})')
        if kind == 'copia' and H.apelao(k): return _erro(ef, 'o apelão não se copia')
        if kind == 'mestre' and ':' in str(org) and str(org).split(':', 1)[1] not in E['gente']: return _erro(ef, f'o mestre "{str(org).split(":", 1)[1]}" não existe')
        if p.get('trancas') and kind != 'classe' and __import__('evolui').recusa_aprende(p, k): return _erro(ef, __import__('evolui').recusa_aprende(p, k))      # (a equipe, evolui) a técnica que virou trança não volta
        hb = p.setdefault('habilidades', {})
        if kind == 'arvore' and _int(g): g = min(g, __import__('arvore').tranca(p, k))      # (a equipe, acertos) o talento que tranca (o Negado, o Lerdo) recebe a habilidade do nó até onde pode: o evento recusava, ou o save ficava torto
        if k in hb:
            velha = _hab_kind(hb[k].get('origem'))
            if kind == 'arvore':                            # (a build) o nó dá a que já existe: a origem passa à árvore, o grau sobe ao do degrau (as marcas, no mínimo as do grau)
                r0 = hb[k]; r0['origem'] = org; tinha = r0.get('marcas', 0)
                if _int(g) and g > r0.get('grau', 0): r0['grau'] = g; r0['marcas'] = max(r0.get('marcas', 0), H.MARCAS[g])
                if _int(val.get('marcas')) and 0 < val['marcas'] <= H.MARCAS[4]: r0['marcas'] = max(r0.get('marcas', 0), tinha + val['marcas'])      # (a junção) no teto do nó, as marcas dele somam às que ela já tinha: o ponto nunca se perde
                return
            if kind in ('classe', 'legado') and (H.ORIGEM_TETO[kind] >= H.ORIGEM_TETO.get(velha, 0) or kind == 'classe'):      # (fase 4) a classe toma a habilidade que a pessoa já tem:
                if H.apelao(k) and kind == 'classe' and not _classe_lendaria(org): return _erro(ef, 'o apelão de habilidade só nasce de legado ou de classe Lendária, sem exceção')
                r0 = hb[k]; r0['origem'] = org                  # a origem passa à classe (o teto da raridade; sem vaga), e o grau sobe ao da raridade se estava abaixo (as marcas ficam, no mínimo as do grau)
                if kind == 'classe': r0['classe'] = True
                else: r0.pop('classe', None)
                if _int(g) and g > r0.get('grau', 0): r0['grau'] = g; r0['marcas'] = max(r0.get('marcas', 0), H.MARCAS[g])
                return
            if H.ORIGEM_TETO[kind] > H.ORIGEM_TETO.get(velha, 0): hb[k]['origem'] = org; return      # a mesma habilidade por origem maior: o teto sobe e as marcas ficam (6.5)
            return _erro(ef, f'{p["nome"]} já tem {H.HABILIDADES[k]["nome"]}')
        import arvore as _arv
        if kind != 'classe' and not H.HABILIDADES[k].get('fora') and _arv.cabe(p, [k]):      # (variedade) a conta é a da árvore, uma só (a passiva entra primeiro na vaga dela; a ativa de fora vai na vaga do que se leva)
            return _erro(ef, f'{p["nome"]} já guarda {_arv.vagas(p)} habilidades (as vagas: {"as do nível" if _arv.PROPRIA else "4, +1 a cada 10 níveis"}): a nova pede esquecer uma')
        if not _int(g) or not 0 <= g <= H.GM: return _erro(ef, 'o grau vai de 0 a 5')
        fs = val.get('feitos') or []
        if not isinstance(fs, list) or not all(isinstance(x, dict) and _int(x.get('dia')) and isinstance(x.get('como'), str) for x in fs): return _erro(ef, 'os feitos ao nascer são uma lista de {dia, como}')
        reg = dict(grau=g, marcas=H.MARCAS[g], origem=org, desde=dia, dia_grau=None, feitos=[dict(x) for x in fs])
        if kind == 'classe': reg['classe'] = True
        if H.HABILIDADES[k].get('fora'): reg['fora'] = True      # (variedade)
        e = _hab_reg_erro(p, k, reg, E)      # (variedade)
        if e: return _erro(ef, e)
        hb[k] = reg; return
    if campo == 'talho':
        import tabelas_efeitos as TE
        if op != 'junta' or not TE.de_luta(val) or TE.de_numero(val): return _erro(ef, "use ['pessoa', id, 'talho', 'junta', CHAVE] (um efeito de regra do catálogo)")
        L = p.setdefault('talhos', [])
        if val not in L: L.append(val)
        return
    k = sub
    if k not in H.HABILIDADES: return _erro(ef, f'habilidade desconhecida: "{k}"')
    if raiz == 'copia':
        if op != 'soma' or val != 1: return _erro(ef, "a tentativa de cópia é ['pessoa', id, 'copia.CHAVE', 'soma', 1]")
        c = p.setdefault('copias', {})
        if c.get(k, 0) >= H.COPIA['tentativas']: return _erro(ef, f'{p["nome"]} já tentou {H.COPIA["tentativas"]} vezes copiar {H.HABILIDADES[k]["nome"]}: fechou para sempre')
        c[k] = c.get(k, 0) + 1; return
    if not hb or k not in hb: return _erro(ef, f'{p["nome"]} não tem {H.HABILIDADES[k]["nome"]}')
    r = hb[k]
    if op == 'soma':
        if not _int(val): return _erro(ef, 'as marcas são um número inteiro')
        if r.get('marcas', 0) + val < 0: return _erro(ef, 'as marcas nunca ficam abaixo de zero')
        r['marcas'] = r.get('marcas', 0) + val; return
    if op == 'grau':
        if not _int(val) or val != r.get('grau', 0) + 1 or val > H.GM: return _erro(ef, f'o grau sobe só +1 por evento (de {r.get("grau", 0)} a {r.get("grau", 0) + 1})')
        if r.get('dia_grau') == dia: return _erro(ef, 'um grau por dia: o que sobra espera o dia seguinte (DESENHO 6.2, o freio 5)')
        r['grau'] = val; r['dia_grau'] = dia; return
    if op == 'feito':
        if not isinstance(val, dict) or not _int(val.get('dia')) or not isinstance(val.get('como'), str): return _erro(ef, 'o feito é {dia, como}')
        r.setdefault('feitos', []).append(dict(val)); return
    if op == 'usada':
        if not _int(val): return _erro(ef, 'a de dia guarda o dia em que foi usada')
        r['usada'] = val; return
    if op == 'pendor': return __import__('evolui').verbo_pendor(E, p, k, r, val, ef, _TIPO[0])      # (a equipe, evolui) o jeito que a técnica ganha no Adepto
    return _erro(ef, 'use soma (as marcas), grau, feito ou usada')


# ---------- a parte 2, fase 4: as classes (DESENHO 8 e 9; os números no tabelas_classes.py; classe.py) ----------
PESSOA_CLASSE = ('classe', 'classe2', 'classes_fechadas')
CLASSE_EVENTOS = dict(toma=('classe', 'gera', 'entrada', 'mestre'), degrau=('classe', 'mestre'), apaga=('classe', 'luta', 'mestre'), acende=('classe', 'mestre'),
                      deixa=('classe', 'luta', 'gera', 'mestre', 'virada'), fecha=('classe', 'luta', 'mestre', 'virada'))      # (9.5) em que eventos cada verbo de classe entra (a morte leva todas: o "virada")
CLASSE_VIAS = ('oferta', 'prova', 'segredo', 'medida', 'legado', 'torto', 'gera', 'entrada', 'mestre')


def _tcl():
    import tabelas_classes as TC
    return TC


def _classe_lendaria(org):
    """a origem "classe:CHAVE" é de uma classe Lendária ou maior? (o apelão de habilidade só nasce de legado ou de classe Lendária)"""
    TC = _tcl(); k = str(org or '').split(':', 1)[-1] if ':' in str(org or '') else ''
    if not TC.existe(k): return True        # a origem de classe que não é do catálogo (o rótulo livre de antes da fase 4): a regra de antes, a origem decide
    return TC.nivel(k) >= TC.NIVEL['Lendária']


def _teto_classe(p, k, org):
    """o teto da assinatura de classe nesta pessoa: o da raridade (Comum Perito, Incomum Mestre, Rara para cima Grão-Mestre), a exceção da ficha (o Brado do Alferes no Mestre)
    e o TRIBUTO da segunda classe (para no Mestre)"""
    TC = _tcl(); ck = str(org or '').split(':', 1)[-1] if ':' in str(org or '') else ''
    if not TC.existe(ck): return 5
    t = TC.teto(ck)
    if ck in TC.NUCLEO: t = min(t, TC.NUCLEO[ck]['teto'].get(k, 5))
    c2 = (p or {}).get('classe2') if isinstance((p or {}).get('classe2'), dict) else None
    if c2 and c2.get('chave') == ck: t = min(t, TC.SEGUNDA_TETO)
    return t


def _classe_reg_erro(E, p, campo, v):
    """o que o campo de classe aceita na pessoa (None: aceita). Serve ao gravador e aos invariantes."""
    TC = _tcl()
    if campo == 'classes_fechadas': return None if isinstance(v, list) and all(isinstance(x, str) and TC.existe(x) for x in v) else 'as classes fechadas são uma lista de chaves'
    if not isinstance(v, dict) or not TC.existe(v.get('chave')): return f'a {campo} é {{chave (uma classe que existe), nome, rar, desde, via, degrau 0–2, voto, apagada, linha}}'
    if v.get('degrau', 0) not in (0, 1, 2): return 'o degrau da classe é 0 (Recebida), 1 (Firmada) ou 2 (Plena)'
    if v.get('via') not in TC_VIAS(): return f'a via da classe é uma de: {", ".join(CLASSE_VIAS)}'
    if v.get('voto') is not None and v['voto'] not in TC.VOTOS: return f'o voto da classe é um de: {", ".join(TC.VOTOS)}'
    if not isinstance(v.get('linha', []), list): return 'a linha da classe é uma lista de chaves'
    a = v.get('apagada')
    if a is not None and not (isinstance(a, dict) and _int(a.get('dia')) and _int(a.get('ate'))): return 'a classe apagada é {dia, ate, motivo}'
    return None


def TC_VIAS(): return CLASSE_VIAS


def _dono_de(E, k, menos=None):
    """quem tem viva a classe k (a Única e a Lendária têm um dono só)"""
    for q, x in E['gente'].items():
        if q == menos or not isinstance(x, dict) or x.get('estado') != 'vivo': continue
        for c in ('classe', 'classe2'):
            if isinstance(x.get(c), dict) and x[c].get('chave') == k: return q
    return None


def _pessoa_classe(E, pid, p, campo, op, val, ef):
    """os verbos das classes na pessoa (9.5): toma, degrau (só +1), apaga, acende (um degrau abaixo, nunca abaixo de Recebida), deixa, fecha"""
    TC = _tcl(); tipo = _TIPO[0]; dia = E['relogio']['dia']
    if campo == 'classes_fechadas':
        return _erro(ef, "as classes fecham por ['pessoa', id, 'classe', 'fecha', CHAVE]")
    if op not in CLASSE_EVENTOS: return _erro(ef, f"use ['pessoa', id, '{campo}', 'toma'|'degrau'|'apaga'|'acende'|'deixa'|'fecha', valor]")
    if tipo not in CLASSE_EVENTOS[op]: return _erro(ef, f'o verbo de classe "{op}" só entra em evento ' + ', '.join(CLASSE_EVENTOS[op]))
    if p.get('estado') == 'morto' and op not in ('deixa', 'fecha'): return _erro(ef, f'{p["nome"]} morreu: a morte leva todas as classes')
    if op == 'fecha':
        if not TC.existe(val): return _erro(ef, f'não há a classe "{val}"')
        L = p.setdefault('classes_fechadas', [])
        if val not in L: L.append(val)
        return
    c = p.get(campo) if isinstance(p.get(campo), dict) else None
    if op == 'toma':
        if not isinstance(val, dict) or not TC.existe(val.get('chave')): return _erro(ef, f"use ['pessoa', id, '{campo}', 'toma', {{chave, via, voto?, linha?}}] com uma classe que existe")
        k = val['chave']; rar = TC.raridade(k)
        if c: return _erro(ef, f'{p["nome"]} já tem {"a segunda classe" if campo == "classe2" else "uma classe"} ({c.get("nome") or c["chave"]}): aceitar outra deixa a de antes (o "deixa" vem antes, no mesmo evento)')
        if k in (p.get('classes_fechadas') or []): return _erro(ef, f'a classe {k} fechou para {p["nome"]}: nada fechado volta a abrir')
        if val.get('via', 'oferta') not in CLASSE_VIAS: return _erro(ef, f'a via da classe é uma de: {", ".join(CLASSE_VIAS)}')
        if rar in ('Única', 'Lendária') and _dono_de(E, k, menos=pid): return _erro(ef, f'a classe {k} ({rar}) já tem dono vivo: uma viva por vez')
        if rar in ('Mítica', 'Primordial') and tipo != 'mestre': return _erro(ef, f'a classe {rar} só chega por evento do Mestre')
        if campo == 'classe2':
            c1 = p.get('classe') if isinstance(p.get('classe'), dict) else None
            if not c1 or TC.nivel(c1['chave']) < TC.SEGUNDA_DESDE or TC.nivel(k) < TC.SEGUNDA_DESDE or c1.get('degrau', 0) < 2:
                return _erro(ef, 'a segunda classe só com as duas Rara ou maior e a primeira Plena (DESENHO 8.3)')
            if c1['chave'] == k: return _erro(ef, 'a segunda classe é outra')
        elif isinstance(p.get('classe2'), dict) and p['classe2'].get('chave') == k: return _erro(ef, 'esta já é a segunda classe')
        if p.get('jogador') and tipo == 'classe':           # (9.5) do personagem, só com a oferta aberta e o "aceito" dele (o comando classe.py aceita)
            of = ((p.get('marca') or {}).get('ofertas') or {}).get(k)
            if not isinstance(of, dict) or not of.get('pronta'): return _erro(ef, f'não há oferta aberta de {k} para {p["nome"]}: nada entra sem a oferta e o "aceito"')
        voto = val.get('voto')
        if voto is not None and voto not in TC.VOTOS: return _erro(ef, f'o voto é um de: {", ".join(TC.VOTOS)}')
        reg = dict(chave=k, nome=val.get('nome') or (TC.NUCLEO[k]['nome'] if k in TC.NUCLEO else k), rar=rar, desde=dia, via=val.get('via', 'oferta'), degrau=0, voto=voto,
                   apagada=None, linha=list(val.get('linha') or []))
        if val.get('de'): reg['de'] = val['de']
        for x in ('P', 'ps'):                               # a gerada guarda as próprias e as passivas (a luta as lê sem a semente)
            if isinstance(val.get(x), list) and all(TC._assin(x, y) for y in val[x]): reg[x] = list(val[x])
        p[campo] = reg; return
    if not c: return _erro(ef, f'{p["nome"]} não tem {"a segunda classe" if campo == "classe2" else "classe"}')
    if op == 'degrau':
        if not _int(val) or val != c.get('degrau', 0) + 1 or val > 2: return _erro(ef, f'o degrau sobe só +1 (de {c.get("degrau", 0)} a {c.get("degrau", 0) + 1}; Plena é o 2)')
        if c.get('apagada'): return _erro(ef, 'a classe apagada não sobe de degrau')
        c['degrau'] = val; return
    if op == 'apaga':
        if not isinstance(val, dict) or not isinstance(val.get('motivo'), str): return _erro(ef, "use ['pessoa', id, 'classe', 'apaga', {motivo, ate?}]")
        if c.get('apagada'): return _erro(ef, 'a classe já está apagada')
        c['apagada'] = dict(dia=dia, ate=val.get('ate') if _int(val.get('ate')) else dia + TC.PENITENCIA['dias'], motivo=val['motivo']); return
    if op == 'acende':
        if not c.get('apagada'): return _erro(ef, 'a classe não está apagada')
        c['apagada'] = None; c['degrau'] = max(0, c.get('degrau', 0) - 1); return
    if op == 'deixa':
        if campo == 'classe' and isinstance(p.get('classe2'), dict) and tipo != 'virada': return _erro(ef, 'deixar a primeira classe com a segunda viva: deixe a segunda antes')
        p.pop(campo, None); return
    return _erro(ef, 'verbo de classe desconhecido')


# ---------- a etapa do peso: o afeto e o rancor (projeto/etapa_peso/DESENHO.md, a parte B; os números no tabelas_lacos.py) ----------
def _afeto_reg_erro(E, reg):
    """o registro do afeto de alguém por outro: {a: 0–100, r: 0–100, da: o dia do último fato bom, pago?: o dia da última paga do querer}. None: certo."""
    import tabelas_lacos as TL
    if not isinstance(reg, dict) or not all(_int(reg.get(k)) and 0 <= reg[k] <= TL.TETO for k in ('a', 'r')): return f'o afeto é {{a, r}} (de 0 a {TL.TETO} cada), com da e pago (dias)'
    if any(reg.get(k) is not None and not _int(reg[k]) for k in ('da', 'pago', 'presente')): return 'o dia do último fato bom, da última paga e do último presente são números'
    return None


def _pessoa_afeto(E, pid, p, sub, op, val, ef):
    """['pessoa', PID, 'afeto.OUTRO', 'soma', {a, r}] (soma no afeto e no rancor, de 0 a 100; o afeto que sobe marca o dia: da) ·
    ['pessoa', PID, 'afeto.OUTRO', 'poe', {a, r, da, pago} ou None] · ['pessoa', PID, 'afeto.OUTRO', 'pago'|'presente', DIA] (o dia da paga do querer, do presente)"""
    import tabelas_lacos as TL
    if not sub or sub == pid or (sub not in E['gente'] and op != 'poe'): return _erro(ef, f"o afeto é por outra pessoa que existe: ['pessoa', id, 'afeto.OUTRO', ...] (veio \"{sub}\")")
    d = p.setdefault('afeto', {}); r = dict(d.get(sub) or dict(a=0, r=0))
    if op == 'soma':
        if not isinstance(val, dict) or not all(_int(val.get(k, 0)) for k in ('a', 'r')): return _erro(ef, "o afeto soma {a: n, r: n}")
        if val.get('a', 0) > 0: r['da'] = E['relogio']['dia']
        r['a'] = max(0, min(TL.TETO, r.get('a', 0) + val.get('a', 0))); r['r'] = max(0, min(TL.TETO, r.get('r', 0) + val.get('r', 0)))
    elif op in ('pago', 'presente'):
        if not _int(val): return _erro(ef, f'"{op}" é o dia')
        r[op] = val
    elif op == 'poe':
        if val is None: d.pop(sub, None); r = None
        else:
            e = _afeto_reg_erro(E, val)
            if e: return _erro(ef, e)
            r = copy.deepcopy(val)
    else: return _erro(ef, 'o afeto aceita soma, poe, pago e presente')
    if r is not None: d[sub] = r
    if not d: p.pop('afeto', None)


# ---------- a parte 2, fase 3: os dons e o nível (DESENHO 9.1 e 9.5; os números no tabelas_dons.py) ----------
PESSOA_DONS = ('experiencia', 'pontos', 'dom_raro', 'dons_feito', 'juramento', 'alcunha', 'vicio')
_TIPO = [None]              # o tipo do evento que o aplica está ensaiando (o ponto de subida sem pontos só no gera, no talento e na entrada)
NASCE_DONS = ('dom_raro', 'experiencia', 'pontos', 'vicios', 'alcunhas', 'juramento', 'dons_feito')
XP_EVENTOS = ('luta', 'forjar', 'encantar', 'alquimia', 'treinar', 'viagem', 'masmorra', 'missao', 'rival', 'mestre', 'nivel', 'venda', 'despojo', 'cacar')      # onde a experiência entra (o evento do feito)
XP_EVENTOS += ('duelo',)      # (a equipe, duelo) o duelo vencido com o outro de pé: a experiência de quem venceu sai no acerto do duelo
SUBIDA_LIVRE = ('gera', 'talento', 'entrada')         # o ponto de atributo sem pontos (o Sangue Largo de quem nasce, ou de quem rola o dom no evento "talento")
JURA_EVENTOS = dict(poe=('jura', 'gera', 'mestre', 'entrada'), quebra=('jura', 'luta', 'venda', 'viagem', 'cacar', 'coletar', 'masmorra', 'mestre'), desfaz=('jura', 'mestre'))      # (o conserto: a fuga da estrada e da caça quebra o Corpo de Pedra no evento dela; a conferência do Dia 59: o recuo da masmorra, também)
VICIO_EVENTOS = XP_EVENTOS + ('vicio', 'gera', 'entrada')      # (o vício do caminho entra junto com a mão de Treinado, no evento em que ela sobe)


def _tdn():
    import tabelas_dons as TD
    return TD


def _postos(p): d = (p.get('marca') or {}).get('postos'); return {k: v for k, v in d.items() if isinstance(v, int)} if isinstance(d, dict) else {}


def _dons_erro(E, p, campo, v):
    """o que um campo da fase 3 aceita na pessoa (None: aceita). Serve ao nascer e aos invariantes."""
    TD = _tdn()
    if campo == 'experiencia': return None if _int(v) and 0 <= v < TD.XP_NIVEL else f'a experiência vai de 0 a {TD.XP_NIVEL - 1} (o que passa vira nível)'
    if campo == 'pontos': return None if _int(v) and v >= 0 else 'os pontos por pôr são um número inteiro, de zero para cima'
    if campo == 'dom_raro': return None if v in TD.RAROS else f'o dom raro é um de: {", ".join(TD.RAROS)}'
    if campo == 'dons_feito': return None if isinstance(v, list) and len(v) <= TD.FEITOS_POR_PESSOA and all(k in TD.FEITOS for k in v) and len(set(v)) == len(v) else f'os dons de feito são uma lista de até {TD.FEITOS_POR_PESSOA} chaves do banco (sem repetir)'
    if campo == 'juramento':
        return None if isinstance(v, dict) and v.get('chave') in TD.JURAS and _int(v.get('dia', 0)) and (v.get('onde') is None or v['onde'] in E['lugares']) else f'a jura é {{chave: uma de {", ".join(TD.JURAS)}, dia, onde, testemunha?, quebra?}}'
    if campo == 'alcunhas':
        return None if isinstance(v, list) and len(v) <= TD.ALCUNHA_MAX and all(isinstance(a, dict) and isinstance(a.get('nome'), str) and a['nome'] and isinstance(a.get('boa'), bool) for a in v) and len({a['nome'] for a in v}) == len(v) \
            else f'as alcunhas são uma lista de até {TD.ALCUNHA_MAX} {{nome, boa, dia, tipo}}, sem repetir'
    if campo == 'vicios':
        import dons
        if not isinstance(v, list) or any(k not in TD.VICIO_DE for k in v) or len(set(v)) != len(v): return 'os vícios são uma lista de chaves do tabelas_dons.VICIOS (sem repetir)'
        if len(v) > dons.vagas(p): return f'os vícios passam das vagas ({dons.vagas(p)}: três, +1 no primeiro Mestre)'
        fora = [k for k in v if k not in dons.devidos(p)]
        return f'o vício "{fora[0]}" é do caminho {TD.VICIO_DE[fora[0]]}, e a pessoa não tem a mão de Treinado nele' if fora else None
    return None


def _pessoa_dons(E, pid, p, campo, raiz, sub, op, val, ef):
    """os verbos da fase 3 na pessoa (9.5): a experiência e os pontos, o ponto de subida (atributos.X), o dom raro, o dom de feito, a jura, a alcunha, o vício"""
    TD = _tdn()
    if p.get('estado') == 'morto' and campo not in ('alcunha',) and not (raiz == 'atributos' and op == 'poe' and _TIPO[0] == 'entrada'): return _erro(ef, f'{p["nome"]} morreu: não sobe, não jura, não ganha dom')
    if campo == 'experiencia':
        if op != 'soma' or not _int(val) or not 1 <= val <= TD.XP_EVENTO: return _erro(ef, f"a experiência entra por ['pessoa', id, 'experiencia', 'soma', n], com n de 1 a {TD.XP_EVENTO}")
        p['experiencia'] = (p.get('experiencia') or 0) + val; return       # (passar de 99 só com o nível que sobe no mesmo evento: o aplica confere no fim)
    if campo == 'pontos':
        if op != 'soma' or not _int(val) or not val: return _erro(ef, "os pontos mudam por ['pessoa', id, 'pontos', 'soma', ±n]")
        q = (p.get('pontos') or 0) + val
        if q < 0: return _erro(ef, f'{p["nome"]} tem {p.get("pontos") or 0} pontos por pôr')
        if q: p['pontos'] = q
        else: p.pop('pontos', None)
        return
    if raiz == 'atributos':
        if sub not in T.ATRIBUTOS: return _erro(ef, f'atributo desconhecido: "{sub}" (os doze: {", ".join(T.ATRIBUTOS)})')
        if op == 'poe':
            if not _int(val) or val < 1: return _erro(ef, 'o atributo é um número inteiro, de 1 para cima')
            if _TIPO[0] == 'entrada' and (sub not in TA.NOVOS or sub in p['atributos']): return _erro(ef, f'a entrada dos atributos só dá os seis novos a quem não os tem ({sub} não entra)')
            if sub not in p['atributos'] and sub in TA.NOVOS and _TIPO[0] != 'entrada': return _erro(ef, f'{p["nome"]} ainda não tem os seis novos: eles entram pela entrada dos atributos (`python3 atributos.py entrada`)')
            p['atributos'][sub] = val; return              # (o Mestre: a base, fora da subida; o tipo do evento o aplica confere; a entrada dos atributos: os seis novos)
        if sub not in p['atributos'] or (sub in TA.NOVOS and not doze(E)):
            return _erro(ef, f'{sub} é um dos seis novos: vale depois da entrada dos atributos (`python3 atributos.py entrada`)')
        if op == 'perde':                                   # (a etapa 310, a parte 10) o preço que não volta: a única que leva um ponto do atributo de vez (a Obra de uma Vez)
            if not _int(val) or val < 1 or p['atributos'][sub] - val < 1: return _erro(ef, "o ponto que se perde é ['pessoa', id, 'atributos.X', 'perde', n] (n de 1 para cima, e o atributo não desce de 1)")
            p['atributos'][sub] -= val; p['pv'] = min(p['pv'], pv_max(p)); return      # (o PV não passa do que o corpo que ficou aguenta)
        if op == 'orgulho':                                 # (a equipe, nome) O ORGULHO DA OBRA: o ponto que a primeira peça de cada categoria deixa (fora da subida e do uso); a peça vendida na loja o leva
            if not _int(val) or not val or p['atributos'][sub] + val < 1 or (val > 0 and p['atributos'][sub] + val > TD.TETO_ATRIBUTO): return _erro(ef, f"o ponto do orgulho é ['pessoa', id, 'atributos.X', 'orgulho', ±n] (o atributo fica de 1 a {TD.TETO_ATRIBUTO})")
            p['atributos'][sub] += val; p['pv'] = min(p['pv'], pv_max(p)); tr = p.get('treino_at') or {}
            if p.get('mana') is not None: p['mana'] = min(p['mana'], mana_max(p))
            if tr.get(sub, 0) >= TA.custo(p['atributos'][sub]): tr[sub] = TA.custo(p['atributos'][sub]) - 1      # (o treino guardado não passa do custo do valor que ficou)
            return
        if op == 'uso':                                     # (a etapa dos atributos) O PONTO DO USO: o treino de X paga o custo do valor de agora, um ponto por vez; mora em marca.uso
            if not _int(val) or val < 1: return _erro(ef, "o ponto do uso é ['pessoa', id, 'atributos.X', 'uso', n] (n de 1 para cima)")
            if not isinstance(p.get('marca'), dict): p['marca'] = {}
            tr = p.setdefault('treino_at', {}); u = dict(p['marca'].get('uso') or {})
            for _ in range(val):
                v = p['atributos'][sub]; c = TA.custo(v)
                if v + 1 > TA.TETO_USO: return _erro(ef, f'{sub} já está em {v}: o uso não leva atributo acima de {TA.TETO_USO}')
                if tr.get(sub, 0) < c: return _erro(ef, f'{p["nome"]} tem {tr.get(sub, 0)} de treino em {sub}: o ponto do uso pede {c} (o custo de {v} para {v + 1})')
                tr[sub] -= c; p['atributos'][sub] = v + 1; u[sub] = u.get(sub, 0) + 1
            p['marca']['uso'] = u; return
        if op != 'soma' or not _int(val) or val < 1: return _erro(ef, "o ponto de subida é ['pessoa', id, 'atributos.X', 'soma', n] (n de 1 para cima)")
        if not isinstance(p.get('marca'), dict): p['marca'] = {}
        m = p['marca']; po = dict(_postos(p))
        if p['atributos'][sub] + val > TD.TETO_ATRIBUTO: return _erro(ef, f'{sub} passaria de {TD.TETO_ATRIBUTO} pela subida (o ponto vai ao outro do par)')
        if not TD.metade_ok(po, sub, val): return _erro(ef, f'a metade: {sub} levaria mais da metade dos pontos de subida (os dois primeiros são livres)')
        if _TIPO[0] not in SUBIDA_LIVRE:                  # (no gera, no talento e na entrada: o ponto de quem nasce não gasta pontos nem par)
            custo = val * (2 if p.get('dom_raro') == 'couro_bigorna' and sub in ('Força', 'Agilidade') else 1)
            if (p.get('pontos') or 0) < custo: return _erro(ef, f'{p["nome"]} não tem pontos de subida por pôr ({p.get("pontos") or 0}; este pede {custo})')
            pr = [list(x) for x in m.get('par') or [] if isinstance(x, (list, tuple))]
            for _ in range(val):
                i = next((j for j, y in enumerate(pr) if sub in y or y == ['*']), None)
                if pr and i is None: return _erro(ef, f'o ponto por pôr é do par {" ou ".join(pr[0])} (o caminho do feito que fechou o nível): {sub} não entra')
                if i is not None: pr.pop(i)
                if custo > val and pr: pr.pop(0)            # (o conserto da fase 3) o ponto do Couro de Bigorna que custa dois gasta também o par do outro ponto: os pontos e os pares andam juntos
            p['pontos'] = (p.get('pontos') or 0) - custo
            if not p['pontos']: p.pop('pontos')
            if pr: m['par'] = pr
            else: m.pop('par', None)
        po[sub] = po.get(sub, 0) + val; m['postos'] = po; p['atributos'][sub] += val; return
    if campo == 'dom_raro':
        if op == 'poe' and val is None and _TIPO[0] == 'mestre': p.pop('dom_raro', None); return      # o Mestre tira o dom raro à mão (a correção; nenhum outro evento o tira)
        if op != 'poe' or val not in TD.RAROS: return _erro(ef, f"o dom raro é ['pessoa', id, 'dom_raro', 'poe', CHAVE] (os 14: {', '.join(TD.RAROS)}; só o evento do Mestre o tira, com None)")
        if p.get('dom_raro') and p['dom_raro'] != val: return _erro(ef, f'{p["nome"]} já tem um dom raro ({p["dom_raro"]}): um por pessoa, de nascença ou desperto')
        p['dom_raro'] = val; return
    if campo == 'dons_feito':
        if op != 'junta' or val not in TD.FEITOS: return _erro(ef, f"o dom de feito é ['pessoa', id, 'dons_feito', 'junta', CHAVE] (o banco: {', '.join(TD.FEITOS)})")
        L = list(p.get('dons_feito') or [])
        if val in L: return _erro(ef, f'{p["nome"]} já tem esse dom de feito')
        if len(L) >= TD.FEITOS_POR_PESSOA: return _erro(ef, f'{p["nome"]} já tem {TD.FEITOS_POR_PESSOA} dons de feito: o terceiro feito dá a experiência e a alcunha, não o dom')
        p['dons_feito'] = L + [val]; return
    if campo == 'juramento':
        j = p.get('juramento')
        if op == 'poe':
            if val is None:                                 # (o conserto da fase 3) só o Mestre apaga o registro da jura; a quebrada vai às fechadas (aquela jura não se faz de novo)
                if _TIPO[0] != 'mestre': return _erro(ef, 'o registro da jura só o Mestre apaga (a quebra e o desfaz têm o verbo deles)')
                if isinstance(j, dict) and j.get('quebra') and j.get('chave'):
                    if not isinstance(p.get('marca'), dict): p['marca'] = {}
                    fe = list(p['marca'].get('juras_fechadas') or [])
                    if j['chave'] not in fe: p['marca']['juras_fechadas'] = fe + [j['chave']]
                p.pop('juramento', None); return
            e = _dons_erro(E, p, 'juramento', val)
            if e: return _erro(ef, e)
            if isinstance(j, dict) and not j.get('quebra') and not j.get('desfeita'): return _erro(ef, f'{p["nome"]} já tem uma jura: uma por pessoa')
            if val['chave'] in ((p.get('marca') or {}).get('juras_fechadas') or []) or (isinstance(j, dict) and j.get('quebra') and j.get('chave') == val['chave']): return _erro(ef, 'aquela jura já se quebrou: não se faz de novo')
            p['juramento'] = copy.deepcopy(val); return
        if op in ('quebra', 'desfaz'):
            if not isinstance(j, dict) or j.get('quebra') or j.get('desfeita'): return _erro(ef, f'{p["nome"]} não tem jura de pé')
            j['quebra' if op == 'quebra' else 'desfeita'] = dict(dia=E['relogio']['dia'], como=str(val)); return
        return _erro(ef, "a jura: ['pessoa', id, 'juramento', 'poe', {chave, dia, onde}] · 'quebra' · 'desfaz', 'como'")
    if campo == 'alcunha':
        L = [dict(a) for a in p.get('alcunhas') or []]
        if op == 'junta':
            if not (isinstance(val, dict) and isinstance(val.get('nome'), str) and val['nome'] and isinstance(val.get('boa'), bool)): return _erro(ef, 'a alcunha é {nome, boa, dia, tipo}')
            if any(a['nome'] == val['nome'] for a in L): return _erro(ef, f'{p["nome"]} já tem a alcunha {val["nome"]}')
            if len(L) >= TD.ALCUNHA_MAX: return _erro(ef, f'{p["nome"]} já tem {TD.ALCUNHA_MAX} alcunhas (a quarta boa tira a boa mais velha, no mesmo evento)')
            p['alcunhas'] = L + [copy.deepcopy(val)]; return
        if op == 'tira':
            if not any(a['nome'] == val for a in L): return _erro(ef, f'{p["nome"]} não tem a alcunha "{val}"')
            L = [a for a in L if a['nome'] != val]
            if L: p['alcunhas'] = L
            else: p.pop('alcunhas', None)
            return
        return _erro(ef, "a alcunha: ['pessoa', id, 'alcunha', 'junta', {nome, boa, dia, tipo}] · 'tira', NOME")
    if campo == 'vicio':
        if op != 'poe': return _erro(ef, "os vícios: ['pessoa', id, 'vicio', 'poe', [CHAVE, ...]]")
        e = _dons_erro(E, p, 'vicios', val)
        if e: return _erro(ef, e)
        if val: p['vicios'] = list(val)
        else: p.pop('vicios', None)
        return
    return _erro(ef, f'campo desconhecido: "{campo}"')


def _pessoa_treino(E, pid, p, sub, op, val, ef):
    """(a etapa dos atributos) o TREINO de um atributo: ['pessoa', id, 'treino_at.X', 'soma', n] (n de 1 para cima), no evento do ato que treina. Só na regra dos doze, só em quem
    tem o atributo e está vivo. O treino que chega ao custo vira ponto no mesmo evento (['pessoa', id, 'atributos.X', 'uso', 1]: o aplica confere no fim)"""
    if sub not in T.ATRIBUTOS: return _erro(ef, f'atributo desconhecido: "{sub}" (os doze: {", ".join(T.ATRIBUTOS)})')
    if not doze(E): return _erro(ef, 'o treino dos atributos vale depois da entrada dos atributos (`python3 atributos.py entrada`)')
    if sub not in p['atributos']: return _erro(ef, f'{p["nome"]} não tem {sub}: a entrada dos atributos dá os seis novos a todos')
    if p.get('estado') == 'morto': return _erro(ef, f'{p["nome"]} morreu: não treina')
    if op != 'soma' or not _int(val) or val < 1: return _erro(ef, "o treino de um atributo entra por ['pessoa', id, 'treino_at.X', 'soma', n] (n de 1 para cima)")
    tr = p.setdefault('treino_at', {}); tr[sub] = tr.get(sub, 0) + val


def _uso_evento_erro(ensaio, efeitos):
    """(a etapa dos atributos, depois do evento ensaiado) o treino que chegou ao custo virou ponto no mesmo evento: quem teve treino ou ponto do uso neste evento sai dele com o treino
    de cada atributo abaixo do custo do valor de agora (o teto 100 guarda o treino)"""
    for pid in sorted({ef[1] for ef in efeitos if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and isinstance(ef[2], str)
                       and (ef[2].startswith('treino_at.') or (ef[2].startswith('atributos.') and ef[3] == 'uso'))}):
        p = ensaio['gente'].get(pid)
        if not isinstance(p, dict): continue
        for a, t in sorted((p.get('treino_at') or {}).items()):
            v = (p.get('atributos') or {}).get(a)
            if _int(v) and v < TA.TETO_USO and _int(t) and t >= TA.custo(v):
                return f'{p["nome"]}: o treino de {a} ({t}) chegou ao custo de {v} para {v + 1} ({TA.custo(v)}): o ponto do uso entra no mesmo evento (["pessoa", id, "atributos.{a}", "uso", 1])'
    return None


def _ano_da_jura(E, efeitos, ef):
    """(o conserto da fase 3) este efeito de idade é o ANO DE VIDA que paga o desfaz da jura no mesmo evento? (a idade de agora +1, e o desfaz da mesma pessoa no evento)"""
    q = E['gente'].get(ef[1]) if isinstance(ef[1], str) else None
    return ef[2] == 'idade' and ef[3] == 'poe' and isinstance(q, dict) and _int(q.get('idade')) and ef[4] == q['idade'] + 1 \
        and any(isinstance(x, (list, tuple)) and len(x) == 5 and list(x[:4]) == ['pessoa', ef[1], 'juramento', 'desfaz'] for x in efeitos)


def _ano_da_unica(E, efeitos, ef):
    """(a etapa 310, a parte 10) este efeito de idade é o ANO DE VIDA que paga a Marca-Mãe? (a idade de agora +1, e o uso da única da mesma pessoa no evento)"""
    q = E['gente'].get(ef[1]) if isinstance(ef[1], str) else None
    return ef[2] == 'idade' and ef[3] == 'poe' and isinstance(q, dict) and _int(q.get('idade')) and ef[4] == q['idade'] + 1 \
        and any(isinstance(x, (list, tuple)) and len(x) == 5 and list(x[:4]) == ['pessoa', ef[1], 'marca.unicas', 'soma'] and isinstance(x[4], dict) and any(str(k).split('@')[0] == 'marca_mae' for k in x[4]) for x in efeitos)


def _anos_do_grau5(E, ef):
    """(fase 5b) este efeito de idade é o preço do grau 5 pago em anos (no evento "luta")? A idade de agora mais um décimo da vida do povo (no máximo, o máximo do povo: quem passa
    morre no fim da luta), de quem sabe um feitiço de grau 5"""
    import tabelas_magia_mundo as W
    q = E['gente'].get(ef[1]) if isinstance(ef[1], str) else None
    if not (ef[2] == 'idade' and ef[3] == 'poe' and isinstance(q, dict) and _int(q.get('idade')) and _int(ef[4])): return False
    if not any(k in T.FEITICOS and T.FEITICOS[k]['grau'] >= 5 for k in q.get('feiticos') or []): return False
    mx = (_povo_reg(q).get('vida') or _tp().POVOS['humano']['vida'])[2]
    return ef[4] == min(q['idade'] + W.anos_grau5(mx), mx)


def _desfaz_pago(E, pid, efeitos):
    """(o conserto da fase 3, DESENHO 7.8) o desfaz da jura traz o preço no mesmo evento? O ano de vida (a idade +1) ou um núcleo da pessoa, Épico ou melhor, que some"""
    q = E['gente'].get(pid) or {}
    for x in efeitos:
        if not (isinstance(x, (list, tuple)) and len(x) >= 3): continue
        if len(x) == 5 and list(x[:4]) == ['pessoa', pid, 'idade', 'poe'] and _int(q.get('idade')) and x[4] == q['idade'] + 1: return True
        if len(x) == 3 and x[0] == 'item' and x[2] == 'some':
            it = E['itens']['itens'].get(x[1]) if isinstance(x[1], str) else None
            if isinstance(it, dict) and it.get('tipo') == 'nucleo' and it.get('dono') == pid and (it.get('cat') or 0) >= 3 \
                    and x[1] not in {o.get('nucleo') for o in E['itens'].get('obras', {}).values()}: return True      # (a conferência do Dia 59) o núcleo de uma obra aberta não paga
    return False


def _dons_tipo_erro(tipo, ef):
    """o verbo da fase 3 cabe neste tipo de evento? (None: cabe)"""
    campo, op = ef[2], ef[3]; raiz = campo.partition('.')[0]
    if campo == 'experiencia' or campo == 'pontos':
        ok = XP_EVENTOS + (('gera', 'talento', 'entrada') if campo == 'pontos' else ()); o_que = 'a experiência e os pontos'
    elif raiz == 'atributos' and op == 'uso': return None           # (a etapa dos atributos) o ponto do uso vai no evento do ato que o treinou, seja qual for
    elif raiz == 'atributos': ok = (('mestre', 'entrada') if op == 'poe' else XP_EVENTOS + SUBIDA_LIVRE); o_que = 'o atributo' + (' posto (a base)' if op == 'poe' else ' (o ponto de subida)')
    elif campo == 'juramento': ok = JURA_EVENTOS.get(op, ('jura', 'mestre')); o_que = 'a jura'
    elif campo == 'vicio': ok = VICIO_EVENTOS; o_que = 'o vício'
    else: return None
    return None if tipo in ok else f'{o_que} só entra em evento ' + ', '.join(ok)


def _dons_evento_erro(E, ensaio, tipo, efeitos):
    """(depois do evento ensaiado) o que a fase 3 confere no evento inteiro: a experiência não passa de 99 sem o nível; o dom raro fora do gera, do talento e do Mestre só pelo desperto
    (a conta fechada); o dom de feito com o feito do mundo no mesmo evento, e o feito com um dono só"""
    TD = _tdn()
    for pid in sorted({ef[1] for ef in efeitos if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] in ('experiencia', 'nivel', 'dom_raro', 'dons_feito')}):
        p = ensaio['gente'].get(pid)
        if not isinstance(p, dict): continue
        x = p.get('experiencia') or 0
        if x >= TD.XP_NIVEL: return f'{p["nome"]} ficaria com {x} de experiência: o que passa de {TD.XP_NIVEL - 1} vira nível, no mesmo evento (["pessoa", id, "nivel", "soma", 1])'
        k = p.get('dom_raro'); antes = (E['gente'].get(pid) or {}).get('dom_raro')
        if k and k != antes and tipo not in ('gera', 'talento', 'mestre'):
            import dons
            d = TD.RAROS[k]['desperta']; n = ((p.get('marca') or {}).get('desperta') or {}).get(d['conta'], 0); quer = dons.desperta_n(ensaio, p, k)      # (a etapa dos atributos) a Sorte 70 pede menos
            if n < quer: return f'{p["nome"]}: o dom raro, fora do gera, do talento e do Mestre, só desperta pelo feito ({d["como"]}: {n} de {quer})'
        for k2 in set(p.get('dons_feito') or []) - set((E['gente'].get(pid) or {}).get('dons_feito') or []):
            f = ((ensaio.get('mundo') or {}).get('feitos') or {}).get(k2)
            if not isinstance(f, dict) or f.get('quem') != pid: return f'{p["nome"]}: o dom de feito ({k2}) entra com o feito no mundo, no mesmo evento (["mundo", "feitos", CHAVE, "poe", {{quem, dia, ev}}])'
    if tipo not in ('mestre', 'gera', 'talento', 'entrada'):        # (o conserto da fase 3, DESENHO 9.5) O NÍVEL, A EXPERIÊNCIA E OS PONTOS ANDAM JUNTOS: de 1 a 100 de experiência por evento;
        xp = {}; nv = {}; pt = {}                                   # o nível só +1, só no evento do feito, com os 100 fechados e os pontos dele; os pontos só com o nível
        for ef in efeitos:
            if not (isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[3] == 'soma' and _int(ef[4])): continue
            if ef[2] == 'experiencia': xp[ef[1]] = xp.get(ef[1], 0) + ef[4]
            elif ef[2] == 'nivel': nv[ef[1]] = nv.get(ef[1], 0) + ef[4]
            elif ef[2] == 'pontos': pt[ef[1]] = pt.get(ef[1], 0) + ef[4]
        for pid in sorted(set(xp) | set(nv) | set(pt)):
            q = ensaio['gente'].get(pid) or {}; q0 = E['gente'].get(pid) or {}; nome = q.get('nome', pid)
            if xp.get(pid, 0) > TD.XP_EVENTO: return f'{nome}: {xp[pid]} de experiência num evento só (no máximo {TD.XP_EVENTO}: nunca mais de um nível de uma vez)'
            if nv.get(pid, 0):
                if tipo not in XP_EVENTOS: return f'{nome}: o nível só sobe no evento do feito ({", ".join(XP_EVENTOS)})'
                if nv[pid] != 1: return f'{nome}: o nível sobe de um em um ({nv[pid]:+d} num evento só)'
                if (q0.get('experiencia') or 0) + xp.get(pid, 0) < TD.XP_NIVEL: return f'{nome}: o nível sobe só com os {TD.XP_NIVEL} de experiência fechados no mesmo evento'
                if pt.get(pid, 0) < 1: return f'{nome}: o nível que sobe traz os pontos dele, no mesmo evento (["pessoa", id, "pontos", "soma", 1])'
            if pt.get(pid, 0):
                teto = TD.PONTOS_NIVEL + (1 if q.get('dom_raro') == 'sangue_largo' else 0)
                if not nv.get(pid, 0) or not 1 <= pt[pid] <= teto: return f'{nome}: os pontos de subida só entram com o nível que sobe, {TD.PONTOS_NIVEL} por nível ({TD.PONTOS_NIVEL + 1} com o Sangue Largo)'
    if tipo != 'mestre':                                    # (o conserto da fase 3) desfazer a jura por vontade custa um ano de vida ou um núcleo Épico ou melhor, NO MESMO EVENTO
        for ef in efeitos:
            if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] == 'juramento' and ef[3] == 'desfaz' and not _desfaz_pago(E, ef[1], efeitos):
                return f'desfazer a jura custa {TD.JURA_DESFAZ}, no mesmo evento (["pessoa", id, "idade", "poe", a idade +1] ou ["item", NÚCLEO, "some"], o núcleo fora de obra aberta)'
    for ef in efeitos:
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[:2] == ['mundo', 'feitos'] and isinstance(ef[4], dict):
            velho = ((E.get('mundo') or {}).get('feitos') or {}).get(ef[2])
            if isinstance(velho, dict) and velho != ef[4] and tipo != 'mestre': return f'o feito primeiro "{ef[2]}" já tem dono: o primeiro do mundo leva, e ninguém mais'
    return None


# ---------- a etapa 4b na pessoa e no item (as formas: projeto/ETAPA_4B.md, seções 1, 3 e 6) ----------
PESSOA_4B = ('povo', 'idade', 'inclinacao2')     # o povo primeiro: a idade e a segunda inclinação dependem dele
POVO_EVENTOS = ('gera', 'mestre')               # só nestes eventos se grava o povo e a idade (a segunda inclinação: os do talento)


def _pessoa4b_erro(E, p, campo, v):
    """o que o povo, a idade e a segunda inclinação aceitam (None: aceita). Serve ao gravador, ao nascer e aos invariantes."""
    if campo == 'povo':
        TP = _tp()
        return None if TP is not None and v in TP.POVOS else 'o povo é um da tabela (' + (', '.join(TP.POVOS) if TP else 'não há a página dos povos') + ')'
    if campo == 'idade':
        if not _int(v) or v < 0: return 'a idade é um número inteiro de anos, de zero para cima'
        vida = _povo_reg(p).get('vida'); mx = vida[2] if isinstance(vida, (list, tuple)) and len(vida) > 2 else None
        return None if mx is None or v <= mx else f'{p.get("nome", "?")} não vive {v} anos: o povo {povo(p)} vive até {mx}'
    if campo == 'inclinacao2':
        if v not in TT.CAMINHOS: return f'a segunda inclinação é um caminho ({", ".join(TT.CAMINHOS)})'
        if not p.get('jogador') and p.get('estado') != 'morto': return 'só o personagem do jogador tem inclinação'
        if povo(p) != 'humano': return 'a segunda inclinação é só do personagem humano (E2 b)'
        if v == p.get('inclinacao'): return 'a segunda inclinação é outro caminho, não o da primeira'
    return None


def _descida_erro(E, d, pid=None):
    """a forma da descida aberta (marca.masmorra; a frente M guarda o resto dos campos): o texto do erro, ou None"""
    if not isinstance(d, dict): return 'é um registro {masmorra, sala, com, ordem, lances, luz, fase, luta...} (em quem vai junto: {de: quem comanda})'
    if d.get('de') is not None: return None if d['de'] in E['gente'] and d['de'] != pid else f'diz que foi junto com quem não há: "{d["de"]}"'
    m = E['lugares'].get(d.get('masmorra')) if isinstance(d.get('masmorra'), str) else None
    if not isinstance(m, dict) or m.get('tipo') != 'masmorra': return f'não diz uma masmorra que existe ("{d.get("masmorra")}")'
    s = E['lugares'].get(d.get('sala')) if isinstance(d.get('sala'), str) else None
    if not isinstance(s, dict) or s.get('tipo') != 'sala' or s.get('masmorra') != d['masmorra']: return f'não diz uma sala daquela masmorra ("{d.get("sala")}")'
    if not isinstance(d.get('com', []), list) or any(c not in E['gente'] for c in d.get('com', [])): return 'tem em "com" quem não existe'
    if not (_int(d.get('lances', 0)) and d.get('lances', 0) >= 0): return 'tem os lances fora da conta (um inteiro de zero para cima)'
    if not isinstance(d.get('fase', ''), str): return 'tem a fase torta (é texto)'
    if d.get('fase') == 'luta' and not isinstance(d.get('luta'), str): return 'está em luta sem o arquivo dela'
    return None


def _item_hab_erro(it):
    """(a parte 2, fase 2; 9.2) o escrito da técnica (`tecnica`: uma habilidade que nasce do livro) e a peça, o caderno ou a ferramenta do legado (`legado`: {tecnica, de, classe?},
    de um mestre morto: uma habilidade que nasce do legado). None: aceita."""
    H = _th()
    if it.get('tecnica') is not None:
        k = it['tecnica']
        if it.get('tipo') != 'escrito': return 'só o escrito traz a técnica (tecnica)'
        if k not in H.HABILIDADES or 'Lv' not in H.HABILIDADES[k]['origens']: return f'o escrito traz uma técnica que nasce do livro (veio "{k}")'
    if it.get('legado') is not None:
        lg = it['legado']
        if not isinstance(lg, dict) or lg.get('tecnica') not in H.HABILIDADES or 'Lg' not in H.HABILIDADES[lg['tecnica']]['origens']: return 'o legado é {tecnica (uma que nasce do legado), de (o mestre morto), classe?}'
        if not isinstance(lg.get('de'), str) or not lg['de']: return 'o legado diz de quem era (de: o mestre morto)'
        if lg.get('classe') is not None and not isinstance(lg['classe'], str): return 'a classe do legado é um nome'
    return None


def _item4b_erro(it):
    """o que a gazua, a chave e o talhe da armadura pedem (None: certo)"""
    if it.get('talhe') is not None and (it.get('tipo') != 'armadura' or it['talhe'] != 'miúdo'): return 'o talhe só existe em armadura, e é "miúdo" (sem o campo: de gente)'
    if it.get('tipo') == 'chave' and (not isinstance(it.get('abre'), str) or not it['abre']): return 'a chave diz o que abre: a porta ("SALA_A|SALA_B") ou o guardado de uma sala ("SALA")'
    return None


def _abre_ok(E, a):
    """a chave abre uma porta que existe (das portas da masmorra das duas salas) ou o guardado de uma sala que existe?"""
    if not isinstance(a, str) or not a: return False
    if '|' in a:
        s = E['lugares'].get(a.split('|', 1)[0])
        return isinstance(s, dict) and s.get('tipo') == 'sala' and a in ((E['lugares'].get(s.get('masmorra')) or {}).get('portas') or {})
    s = E['lugares'].get(a)
    return isinstance(s, dict) and isinstance(s.get('guardado'), dict)


def _so_acrescenta(p, novo):
    """o talento novo só ACRESCENTA os caminhos que faltam à pessoa (talento.falta), sem mexer nos outros? (o caminho novo de quem já nasceu entra em gera ou talento)"""
    import talento
    falta = talento.falta(p)
    if not falta or not isinstance(novo, dict) or any(k not in TT.CAMINHOS for k in novo): return False
    velho = p.get('talento') or {}
    return all(novo.get(c, 0) == velho.get(c, 0) for c in TT.CAMINHOS if c not in falta)


def _molde_erro(m):
    """o MOLDE de uma maldição (o que mora numa peça maldita ou num lugar maldito): {nome, cat, tipo, condicao}. None: certo."""
    if not isinstance(m, dict): return 'o molde da maldição é {nome, cat, tipo, condicao}'
    if not isinstance(m.get('nome'), str) or not m['nome']: return 'a maldição pede um nome'
    if not _int(m.get('cat')) or not 0 <= m['cat'] < len(T.CATS): return 'a categoria da maldição vai de 0 a 7'
    if m.get('tipo') not in M.MALDICAO_TIPOS: return f'o tipo da maldição é um de: {", ".join(M.MALDICAO_TIPOS)}'
    c = m.get('condicao')
    if not isinstance(c, dict) or c.get('tipo') not in M.CONDICOES_VALEM: return f'a condição é {{tipo: {" | ".join(M.MALDICAO_CONDICOES)}, ...}}'
    if m.get('anda') is not None and m['anda'] != 'uso': return '"anda" da maldição é "uso" (a Sede: anda pelo uso, não na virada), ou não vem'
    if m.get('desce') is not None and not (_int(m['desce']) and m['desce'] >= 1): return '"desce" da maldição é um número de dias (a Sede: um passo a menos a cada 7 dias sem ela)'
    if c.get('tipo') == 'contrapeca' and not (_int(c.get('cat')) and 0 <= c['cat'] < len(T.CATS)): return 'a contrapeça pede a categoria (cat)'
    return None


def _maldicao_erro(E, r):
    """o REGISTRO de uma maldição que anda numa pessoa (seção 6 do contrato). None: certo."""
    e = _molde_erro(r)
    if e: return e
    if not isinstance(r.get('id'), str) or not r['id']: return 'a maldição pede um id'
    if not _int(r.get('passo')) or not 1 <= r['passo'] <= len(M.MALDICAO_PASSOS): return f'o passo vai de 1 a {len(M.MALDICAO_PASSOS)}'
    if r.get('de') not in M.MALDICAO_ORIGENS: return f'a origem é uma de: {", ".join(M.MALDICAO_ORIGENS)}'
    if r.get('quem') is not None and r['quem'] not in E['gente']: return f'não há a pessoa "{r["quem"]}" (quem rogou)'
    if not _int(r.get('sabe', 0)) or not 0 <= r.get('sabe', 0) <= M.MALDICAO_SABE: return f'o saber vai de 0 a {M.MALDICAO_SABE}'
    if r.get('suspensa') is not None and not _int(r['suspensa']): return '"suspensa" é um dia, ou nada'
    if r.get('desde') is not None and not _int(r['desde']): return '"desde" é um dia'
    if r.get('usada') is not None and not _int(r['usada']): return '"usada" é um dia (a Sede: o último dia em que acordou)'
    return None


def _maldicao(E, ef):
    """o verbo maldicao: ['maldicao', pessoa, 'poe', registro] ou ['maldicao', pessoa, MID, campo, valor]"""
    p = E['gente'].get(ef[1]) if len(ef) > 2 and isinstance(ef[1], str) else None
    if not p: return _erro(ef, 'não há essa pessoa')
    if len(ef) == 4 and ef[2] == 'poe':
        if p['estado'] != 'vivo': return _erro(ef, f'{p["nome"]} morreu: não pega maldição')
        r = copy.deepcopy(ef[3])
        if not isinstance(r, dict) or 'id' in r: return _erro(ef, 'o registro da maldição vem sem "id" (o gravador dá)')
        E['itens']['mseq'] = E['itens'].get('mseq', 0) + 1; r['id'] = f"m{E['itens']['mseq']:04d}"
        for k, v in (('passo', 1), ('desde', E['relogio']['dia']), ('sabe', 0), ('suspensa', None), ('quem', None), ('fonte', None)): r.setdefault(k, v)
        e = _maldicao_erro(E, r)
        if e: return _erro(ef, e)
        p.setdefault('maldicoes', []).append(r); return
    if len(ef) != 5: return _erro(ef, "use ['maldicao', id, 'poe', registro] ou ['maldicao', id, MID, 'passo'|'quebra'|'sabe'|'suspensa'|'condicao', valor]")
    _, _, mid, campo, val = ef; L = p.get('maldicoes') or []
    i = next((k for k, m in enumerate(L) if isinstance(m, dict) and m.get('id') == mid), None)
    if i is None: return _erro(ef, f'{p["nome"]} não tem a maldição "{mid}"')
    m = L[i]
    if campo == 'passo':
        if not _int(val) or not val: return _erro(ef, 'o relógio anda um número inteiro de passos (+1; a poção: −2)')
        m['passo'] = max(1, min(len(M.MALDICAO_PASSOS), m['passo'] + val)); return
    if campo == 'quebra': L.pop(i); return
    if campo == 'sabe':
        if not _int(val) or not 0 <= val <= M.MALDICAO_SABE: return _erro(ef, f'o saber é de 0 a {M.MALDICAO_SABE}')
        if val < m.get('sabe', 0): return _erro(ef, 'o saber só sobe')
        m['sabe'] = val; return
    if campo == 'suspensa':
        if val is not None and not _int(val): return _erro(ef, '"suspensa" é um dia, ou nada')
        m['suspensa'] = val; return
    if campo == 'usada':                                   # (fase 5a) a Sede: o dia em que acordou pela última vez (desce um passo a cada 7 dias sem ela)
        if not _int(val): return _erro(ef, '"usada" é um dia')
        m['usada'] = val; return
    if campo == 'condicao':
        if not isinstance(val, dict) or val.get('tipo') not in M.CONDICOES_VALEM: return _erro(ef, f'a condição é {{tipo: {" | ".join(M.MALDICAO_CONDICOES)}, ...}}')
        m['condicao'] = copy.deepcopy(val); return
    return _erro(ef, 'na maldição muda-se: passo, quebra, sabe, suspensa, condicao, usada')


def _encanto_erro(x): return not (isinstance(x, dict) and x.get('feitico') in T.FEITICOS and T.FEITICOS[x['feitico']]['grau'] < 5 and _int(x.get('grau'))      # (fase 5b) o grau 5 não se grava
                                      and 0 <= x['grau'] <= 4 and (x.get('gasto') is None or _int(x['gasto'])))


def _item_magia_erro(it, legado=True):
    """o que os tipos e os campos novos de item pedem (None: certo)"""
    t = it.get('tipo')
    if t == 'foco' and it.get('forma') not in T.FOCOS: return f'o foco pede a forma ({", ".join(T.FOCOS)})'
    if t == 'elixir' and (it.get('pocao') not in M.POCAO_NOME or not _int(it.get('cat')) or it['cat'] <= M.POCAO_ATE): return 'o elixir é uma poção da tabela, do Épico para cima (abaixo disso a poção é bem, na carga)'
    if t == 'escrito' and (not isinstance(it.get('feiticos'), list) or not it['feiticos'] or any(x not in T.FEITICOS for x in it['feiticos'])): return 'o escrito ensina feitiços da tabela (uma lista com pelo menos um)'
    enc = it.get('encantos')
    if enc is not None:
        if t not in COM_ENCANTO: return 'só arma, armadura e escudo levam encanto (o foco e o amuleto já são magia)'
        mx = M.encantos_max(it['cat']) if _int(it.get('cat')) else 1
        if not isinstance(enc, list) or len(enc) > mx or any(_encanto_erro(x) for x in enc): return f'os encantos de uma peça são uma lista de até {mx}, cada um {{feitico, grau de 0 a 4, feito_por, dia, gasto}}'
    if it.get('maldita') is not None:
        e = _molde_erro(it['maldita'])
        if e: return 'a peça maldita leva um molde de maldição: ' + e
    if t == 'ferramenta':                                    # (a etapa dos efeitos, parte 1) a ferramenta do ofício
        import tabelas_oficio as TO
        if it.get('oficio') not in TO.FERRAMENTA_OFICIOS: return f'a ferramenta é de um ofício ({", ".join(TO.FERRAMENTA_OFICIOS)})'
        if it.get('forma') is not None and it['forma'] not in TO.FERRAMENTA_FORMAS: return f'a forma da ferramenta é uma de: {", ".join(TO.FERRAMENTA_FORMAS)}'
    el = it.get('efeitos_livres')
    if el is not None and (not _int(el) or el < 0): return 'os efeitos por escolher são um número inteiro, de zero para cima'
    e = _campos_faixa_erro(it, legado)                       # (a parte 2, fases 1a e 1b) o teto de efeitos, os cheios, o sinete, o degrau, e cada efeito na porta dele
    if e: return e
    if it.get('benta') is not None and (t != 'arma' or not _int(it['benta'])): return 'só a arma fica benta (até um bloco)'
    v = it.get('veneno')
    if v is not None and (t != 'arma' or not isinstance(v, dict) or not _int(v.get('cat')) or not 0 <= v['cat'] <= M.POCAO_ATE or not _int(v.get('ate'))): return f'o veneno na lâmina é {{cat: de 0 a {M.POCAO_ATE}, ate: um bloco}}, só em arma'
    return None


def _molde_obra_ok(k):
    import itens as IT
    return isinstance(k, str) and k in IT.EFEITOS and k not in IT.ESCOLHE_NAO


def _teto_ef(it):
    """(a parte 2, fase 1a) o teto de efeitos da peça: o gravado ao nascer; a peça antiga sem o campo, o da categoria (tabelas_oficio.EFEITOS_MAX)"""
    import tabelas_oficio as TO
    t = it.get('teto_efeitos'); return t if _int(t) else TO.efeitos_max(it['cat'] if _int(it.get('cat')) else 0)


def _efeito_erro(it, val, novo=False, legado=True):
    """(a parte 2, fases 1a e 1b) o que um efeito pede para estar nesta peça (None: certo). O de FERRAMENTA: a porta pela força (com o degrau emprestado, uma acima: só com o direito
    que a peça trouxe ao nascer, um só, e em peça de até 4 efeitos); o cheio só em efeito de número. O de LUTA (fase 1b): o catálogo (itens.efeito_erro: o tipo, a arma certa,
    a porta, a Caçadora com `contra`, o cheio só em número, um apelão de regra, uma porta adiantada); os de antes (o devolve fixo, o sangra) até o evento de entrada da 1b
    (`legado`), e o critico_19 sempre, na peça que já o tem (a resposta 2a). `novo`: o efeito está entrando (conta ele no teto de efeitos)."""
    import tabelas_oficio as TO
    k = val.get('chave'); cat = it['cat'] if _int(it.get('cat')) else 0
    if k in TO.FERRAMENTA_EFEITOS:
        sobra = set(val) - {'chave', 'cheio', 'emprestado', 'runa'}
        if val.get('runa') is not None and val['runa'] is not True: return 'a runa de ofício é True, ou não vem'
        if val.get('runa') and (val.get('cheio') or val.get('emprestado')): return 'a runa de ofício grava o efeito na porta da peça: nem cheio, nem emprestado'
        if sobra: return f'o efeito de ferramenta "{k}" é {{chave, cheio?, emprestado?}} (veio também: {", ".join(sorted(sobra))}): o número nunca se guarda, sai da categoria'
        forca = TO.FERRAMENTA_EFEITOS[k][0]; emp = bool(val.get('emprestado'))
        forma = it.get('forma')
        if not TO.cabe_efeito(k, cat, forma, emp) and (k in TO.COLETA_EFEITOS or forma in TO.FERRAMENTA_COLETA): return f'"{k}" {TO.porque_nao_cabe(k, forma)}'      # (o Dia 417) a de coleta tem os dela
        if not TO.cabe_efeito(k, cat, forma, emp): return f'"{k}" é {forca}: a porta da peça {T.CATS[cat]} não abre essa força' + (' (nem com o degrau emprestado)' if emp else ' (fraco na Comum, normal na Incomum, forte na Épica, apelão na Lendária)')
        if emp:
            if not it.get('degrau'): return f'"{k}" emprestado pede o degrau emprestado, que a peça traz ao nascer (a ferramenta que o dá em uso na forja)'
            if TO.cabe_efeito(k, cat, forma): return f'"{k}" já cabe na porta da peça: não é do degrau emprestado'
            outros = [e for e in it.get('efeitos') or [] if isinstance(e, dict) and e.get('emprestado') and e is not val]
            if outros: return 'a peça já tem um efeito do degrau emprestado: a porta adiantada é uma só'
            livres = it.get('efeitos_livres') or 0
            if len(it.get('efeitos') or []) + (max(livres, 1) if novo else livres) > TO.DEGRAU_ATE: return f'o degrau emprestado só entra em peça de até {TO.DEGRAU_ATE} efeitos'      # (o que entra está entre os por escolher; o gravado, entre os efeitos)
        if val.get('cheio') is not None and val['cheio'] is not True: return 'o cheio é True, ou não vem'
        if val.get('cheio') and not TO.de_numero(k): return f'"{k}" não tem número: o cheio só vale em efeito de número (o prumo, a têmpera)'
        if novo and val.get('cheio') and not (it.get('cheios_livres') or 0) >= 1: return f'"{k}" cheio pede um cheio por escolher na peça (o cheio nasce do que passa do teto de efeitos, e da têmpera): ela não tem'
        if TO.apelao_de_regra(k):                            # UM APELÃO DE REGRA POR PEÇA (4.5 e 9.5 do contrato): o molde de mestre e o degrau emprestado não andam juntos
            outros = [e.get('chave') for e in it.get('efeitos') or [] if isinstance(e, dict) and e is not val and e.get('chave') != k and TO.apelao_de_regra(e.get('chave'))]
            if outros: return f'"{k}" é apelão de regra, e a peça já leva um ({outros[0]}): um apelão de regra por peça'
        if k == 'poupa_ferro' and it.get('oficio') == 'couro': return 'o poupa-ferro poupa o metal, e a obra do couro (a armadura de couro) não leva metal: na ferramenta de couro ele nunca agiria'
    else:
        import itens as IT
        x = IT.efeito_erro(it, val, novo=novo, legado=legado)
        if x: return x
        if novo and val.get('cheio') and not (it.get('cheios_livres') or 0) >= 1: return f'"{k}" cheio pede um cheio por escolher na peça (o cheio nasce do que passa do teto de efeitos, e da têmpera): ela não tem'
    if novo and not _lenda_k(k) and _n_ef(it) + 1 > _teto_ef(it): return f'a peça já tem os efeitos que o teto dela deixa ({_teto_ef(it)})'
    return None


def _lenda_k(k): return isinstance(k, str) and k.startswith('lenda_')      # (fase 5a) o poder de lenda fica fora do teto de efeitos (como o molde: é da peça da história)
def _n_ef(it): return sum(1 for e in it.get('efeitos') or [] if not (isinstance(e, dict) and (_lenda_k(e.get('chave')) or e.get('runa'))))      # (o turno 77) a RUNA DE OFÍCIO fica fora do teto de efeitos


def _campos_faixa_erro(it, legado=True):
    """(a parte 2, fase 1a) os campos novos do item: teto_efeitos (de o da categoria a ele mais 2: a obra-prima no teto e o molde), cheios_livres (até os por escolher), sinete,
    degrau; os efeitos (escolhidos e por escolher) até o teto; cada efeito de ferramenta na porta dele. O save de antes (sem os campos) passa como está."""
    import tabelas_oficio as TO
    cat = it['cat'] if _int(it.get('cat')) else 0; te = it.get('teto_efeitos')
    if te is not None and not (_int(te) and TO.efeitos_max(cat) <= te <= TO.efeitos_max(cat) + 2): return f'o teto de efeitos de uma peça {T.CATS[cat]} vai de {TO.efeitos_max(cat)} a {TO.efeitos_max(cat) + 2} (a obra-prima no teto e o molde)'
    ch = it.get('cheios_livres')
    if ch is not None and (not _int(ch) or ch < 0 or ch > (it.get('efeitos_livres') or 0)): return 'os cheios por escolher são um número inteiro, de zero até os efeitos por escolher'
    if it.get('sinete') is not None and not (isinstance(it['sinete'], str) and it['sinete']): return 'o sinete é o id de quem forjou a peça'
    if it.get('degrau') is not None and it['degrau'] is not True: return 'o degrau emprestado da peça é True, ou não vem'
    efs = it.get('efeitos')
    if efs is None: return None
    if not isinstance(efs, list) or not all(isinstance(e, dict) for e in efs): return 'os efeitos da peça são uma lista de {chave, ...}'
    if _n_ef(it) + (it.get('efeitos_livres') or 0) > _teto_ef(it): return f'a peça tem mais efeitos (escolhidos e por escolher: {_n_ef(it) + (it.get("efeitos_livres") or 0)}) do que o teto dela ({_teto_ef(it)})'
    if sum(1 for e in efs if e.get('runa')) > 1: return 'a peça leva mais de uma runa de ofício (uma por ferramenta)'
    if any(e.get('runa') for e in efs) and it.get('tipo') != 'ferramenta': return 'a runa de ofício é de ferramenta'
    if sum(1 for e in efs if e.get('emprestado')) > 1: return 'a peça tem mais de um efeito do degrau emprestado'
    if sum(1 for e in efs if e.get('emprestado') or e.get('vidro') or e.get('chave') == 'sede') > 1: return 'a peça tem mais de uma porta adiantada (o vidro, a Sede, o degrau emprestado: uma por peça)'
    import itens as IT
    for e in efs:
        if e.get('chave') in TO.FERRAMENTA_EFEITOS:
            if it.get('tipo') != 'ferramenta': return f'o efeito "{e["chave"]}" é de ferramenta'
            x = _efeito_erro(it, e)
            if x: return x
        elif e.get('chave') in IT.EFEITOS:                    # (fase 1b) os de luta, pelo catálogo; os de antes, até a entrada da 1b (o critico_19, sempre)
            x = _efeito_erro(it, e, legado=legado)
            if x: return x
        else: return f'o efeito "{e.get("chave")}" não está no catálogo'
    if sum(1 for e in efs if IT.EFEITOS.get(e.get('chave')) and __import__('tabelas_efeitos').apelao_de_regra(e.get('chave'))) > 1: return 'a peça leva mais de um apelão de regra (um por peça)'
    return None


def _presa(E, it):      # (variedade) a que ficou na casa dele, longe dele (a parede, a guarda, a arca), também não a leva quem o prende, o rouba ou aposta com ele
    return _presa_mal(E, it) or (it.get('dono') == eu(E) and bool(it.get('dono')) and bool(__import__('oficina_viva').fora_da_mao(E, it['dono'], it.get('id'))))


def _presa_mal(E, it):
    """o dono desta peça tem uma maldição andando que veio dela? (a peça maldita não sai de uso nem muda de dono enquanto a maldição dura)"""
    d = E['gente'].get(it.get('dono')) if it.get('dono') else None
    return isinstance(d, dict) and any(isinstance(m, dict) and m.get('de') == 'peça' and m.get('fonte') == it.get('id') for m in d.get('maldicoes') or [])


def _encanto(E, it, op, val, ef):
    """['item', id, 'encanto', 'grava', registro] · ['item', id, 'encanto', 'gasta'|'apaga', indice]"""
    if it['tipo'] not in COM_ENCANTO: return _erro(ef, f'{it["nome"]} não leva encanto (só arma, armadura e escudo: o foco e o amuleto já são magia)')
    L = it.get('encantos') or []
    if op == 'grava':
        x = copy.deepcopy(val)
        if not isinstance(x, dict): return _erro(ef, 'o encanto é {feitico, grau, feito_por, dia}')
        x.setdefault('feito_por', None); x.setdefault('dia', E['relogio']['dia']); x['gasto'] = None
        if _encanto_erro(x): return _erro(ef, 'o encanto é {feitico: um da tabela, grau: de 0 a 4, feito_por, dia}')
        if len(L) >= M.encantos_max(it['cat']): return _erro(ef, f'{it["nome"]} já tem os encantos que cabem numa peça {T.CATS[it["cat"]]} ({M.encantos_max(it["cat"])})')
        it['encantos'] = L + [x]; return
    if op in ('gasta', 'apaga'):
        if not _int(val) or not 0 <= val < len(L): return _erro(ef, f'{it["nome"]} não tem esse encanto')
        if op == 'gasta': L[val]['gasto'] = agora(E)
        else:
            L.pop(val)
            if not L: it.pop('encantos', None)
        return
    return _erro(ef, "use ['item', id, 'encanto', 'grava', registro] ou ['item', id, 'encanto', 'gasta'|'apaga', indice]")


# O ENSAIO COPIA SÓ O QUE O EVENTO MEXE (etapa final: o mundo grande). Cada efeito diz o que pode tocar; o registro que nenhum efeito toca segue sendo o mesmo objeto,
# só lido (ninguém o muda em lugar: quem muda, muda a cópia). O efeito que pode mexer em mais coisas (a morte, a maldição, o encanto...) copia tudo, como antes.
_ITEM_LEVE = ('dono', 'uso', 'onde', 'solto', 'dur', 'dur_max', 'historia', 'nome', 'sob_medida', 'talhe', 'maldita', 'benta', 'veneno', 'efeito', 'efeitos_livres', 'cheios_livres', 'teto_efeitos')      # (variedade) dur_max


def _toca(ef):
    """o que um efeito pode mexer: [(arquivo, chave)] (chave None: o arquivo inteiro; '+': só a lista do arquivo, para nascer ou sumir alguém), ou None (copia tudo)"""
    if not isinstance(ef, (list, tuple)) or not ef: return None
    v = ef[0]; n = len(ef)
    if v == 'relogio': return [('relogio', None)]
    if v == 'estoque' and n == 5 and isinstance(ef[1], str): return [('lugares', ef[1])]
    if v == 'lugar' and n >= 3: return [('lugares', '+')] if ef[1] == 'nasce' else [('lugares', ef[1])] if isinstance(ef[1], str) else None
    if v == 'pessoa' and n >= 3:
        if ef[1] == 'nasce': return [('gente', '+')]
        if n == 5 and isinstance(ef[1], str) and isinstance(ef[2], str) and ef[2] != 'estado': return [('gente', ef[1])]
        return None
    if v == 'ferida' and n >= 3 and isinstance(ef[1], str): return [('gente', ef[1])]
    if v == 'item' and n >= 3:
        if ef[1] == 'nasce' or (n == 3 and ef[2] == 'some'): return [('itens', '+')]
        if n == 5 and isinstance(ef[1], str) and (ef[2] in _ITEM_LEVE or str(ef[2]).startswith('unica.')): return [('itens', ef[1])]
        return None
    if v == 'obra': return [('itens', 'obras')]
    if v == 'mundo' and n >= 4 and isinstance(ef[1], str):
        return [('mundo', (ef[1], ef[2] if n in (5, 6) and ef[1] not in M.SECOES_UNICAS and ef[1] not in M.SECOES_LISTA and isinstance(ef[2], str) else None))]
    return None


def _ensaio(E, efeitos):
    """a cópia de ensaio do estado: só o que os efeitos podem mexer é copiado a fundo; o resto é o mesmo objeto (só se lê)"""
    alvo = {}
    for ef in efeitos:
        t = _toca(ef)
        if t is None: return {k: copy.deepcopy(E[k]) for k in ARQS}
        for arq, chave in t: alvo.setdefault(arq, set()).add(chave)
    ens = {k: E[k] for k in ARQS}
    for arq, chaves in alvo.items():
        if None in chaves and arq != 'mundo': ens[arq] = copy.deepcopy(E[arq]); continue
        if arq == 'itens':
            d = dict(E['itens'])
            if 'obras' in chaves: d['obras'] = copy.deepcopy(E['itens'].get('obras', {}))
            resto = chaves - {'obras'}
            if resto:
                d['itens'] = dict(E['itens']['itens'])
                for k in resto - {'+'}:
                    if k in d['itens']: d['itens'][k] = copy.deepcopy(d['itens'][k])
            ens['itens'] = d
        elif arq == 'mundo':
            d = dict(E['mundo'])
            for sec, rid in chaves:
                velho = E['mundo'].get(sec)
                if rid is None: d[sec] = copy.deepcopy(velho) if velho is not None and sec not in M.SECOES_LISTA else (list(velho) if velho is not None else velho)
                else:
                    if d.get(sec) is velho: d[sec] = dict(velho) if isinstance(velho, dict) else velho
                    if isinstance(d.get(sec), dict) and rid in d[sec]: d[sec][rid] = copy.deepcopy(d[sec][rid])
                if d.get(sec) is None: d.pop(sec, None)
            ens['mundo'] = d
        else:
            d = dict(E[arq])
            for k in chaves - {'+'}:
                if k in d: d[k] = copy.deepcopy(d[k])
            ens[arq] = d
    return ens


def aplica(E, tipo, efeitos, onde=None, quem=(), texto=''):
    """A ÚNICA PORTA. Ensaia todos os efeitos numa cópia; se um falha, NADA muda e o erro sai com o motivo.
    O evento cujos efeitos não mudam nada (somar no que já está no teto, pôr o que já está posto) não aconteceu: não entra no registro, e devolve None.
    COM UMA LUTA ABERTA no mundo, só entram a luta que volta ao estado, a mão do Mestre e a nota da saída de caça que está naquela luta (tabelas_mundo.NA_LUTA)."""
    if tipo not in M.EVENTOS: sys.exit(f'evento desconhecido: "{tipo}" (os que existem: {", ".join(M.EVENTOS)})')
    if not efeitos: sys.exit(f'evento "{tipo}" sem efeito: recusado. O que não muda número não aconteceu.')
    if tipo not in M.NA_LUTA and luta_aberta(E) and not _nota_da_luta(E, efeitos): sys.exit(luta_diz(E))
    E.setdefault('mundo', {})
    pend = E.get('_uso') or []
    if pend:                                                # (a etapa dos atributos) o teste rolado treina o atributo dele: o treino vai no evento do ato que vem logo depois
        import atributos
        efeitos = list(efeitos) + atributos.dos_testes(E, pend, efeitos)
    ensaio = _ensaio(E, efeitos); _TIPO[0] = tipo
    for ef in efeitos:
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] in REGIAO_EVENTOS and tipo not in REGIAO_EVENTOS[ef[2]]:
            sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "este campo só se grava em evento " + " ou ".join(REGIAO_EVENTOS[ef[2]]))}')
        if isinstance(ef, (list, tuple)) and len(ef) >= 4 and ef[0] == 'mundo' and tipo not in M.NASCE and (ef[1] in M.SECOES_GERA or (ef[1] == 'meta' and str(ef[2]).split('.')[0] in ('ano0', 'anos', 'nome'))) \
                and not (tipo == 'entrada' and ef[1:3] == ['cronica', 'junta']):      # (a parte 2, fase 3) a entrada junta à crônica a linha do feito primeiro que ela fecha
            sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "a história (as casas, os reinos, a crônica, o ano) só se escreve em evento " + " ou ".join(M.NASCE))}')
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] in ('talento', 'dom'):
            if tipo not in TALENTO_EVENTOS: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "o talento e o dom só se gravam em evento " + ", ".join(TALENTO_EVENTOS))}')
            q = E['gente'].get(ef[1]) if isinstance(ef[1], str) else None
            if ef[2] == 'talento' and isinstance(q, dict) and q.get('talento') is not None and tipo != 'mestre' and not _so_acrescenta(q, ef[4]):
                sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, q["nome"] + " já tem o talento rolado: só o Mestre o troca (o caminho novo que falta entra pelo talento.rola_caminho)")}')
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] in PESSOA_4B and tipo not in (TALENTO_EVENTOS if ef[2] == 'inclinacao2' else POVO_EVENTOS) \
                and not (tipo == 'jura' and _ano_da_jura(E, efeitos, ef)) \
                and not (tipo == 'encantar' and _ano_da_unica(E, efeitos, ef)) \
                and not (tipo == 'luta' and _anos_do_grau5(E, ef)):      # (o conserto da fase 3) o ano de vida que desfaz a jura: a idade +1, no evento "jura" com o desfaz; (fase 5b) os anos do grau 5
            sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "este campo só se grava em evento " + " ou ".join(TALENTO_EVENTOS if ef[2] == "inclinacao2" else POVO_EVENTOS))}')
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and isinstance(ef[2], str) and (ef[2] in ('habilidade', 'talho') or ef[2].partition('.')[0] in ('hab', 'copia')):
            e = None if _feito_da_marca(tipo, ef, efeitos) else _hab_tipo_erro(tipo, ef)      # (a equipe, catálogo) o feito de ofício entra com a marca da cena dele
            if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, e)}')
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and isinstance(ef[2], str) and (ef[2] in PESSOA_DONS or ef[2].startswith('atributos.')):
            e = _dons_tipo_erro(tipo, ef)                   # (a parte 2, fase 3) o verbo dos dons e do nível no tipo de evento certo
            if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, e)}')
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and ef[2] == 'habilidade' and ef[3] == 'aprende' and isinstance(ef[4], dict) and ef[4].get('grau') and tipo not in HAB_GRAU_EVENTOS:
            sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "a habilidade nasce no Iniciante: o grau ao nascer, só em evento " + ", ".join(HAB_GRAU_EVENTOS) + " (depois, sobe pelo uso)")}')
        if tipo not in M.NASCE and isinstance(ef, (list, tuple)) and len(ef) > 1 and ef[0] in ('pessoa', 'lugar') and ef[1] == 'nasce' \
                and not (tipo == 'entrada' and ef[0] == 'pessoa' and len(ef) == 4 and isinstance(ef[3], dict) and ((ef[3].get('marca') or {}).get('fio_de')) and not ef[3].get('moedas')):      # (a etapa do peso) o herdeiro do erro que nasce na entrada (sem prata: a dele sai do lugar)
            sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "gente e lugar só nascem em evento " + " ou ".join(M.NASCE))}')
        try: e = _um(ensaio, ef)
        except (TypeError, KeyError, IndexError, AttributeError, ValueError) as x: e = _erro(ef, f'efeito malformado ({type(x).__name__})')
        if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. {e}')
    graus = [(ef[1], ef[2]) for ef in efeitos if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and isinstance(ef[2], str) and ef[2].startswith('hab.') and ef[3] == 'grau']
    if len(graus) != len(set(graus)): sys.exit(f'evento "{tipo}" recusado, nada mudou: o grau de uma habilidade sobe só +1 por evento (DESENHO 9.5)')
    if tipo != 'mestre':                                    # (a parte 2, fase 2) os freios 2 e 6 no gravador: a marca de uma cena vai de 0 a 6, e o feito é um só, por pessoa e habilidade
        somas = {}; feitos = {}
        for ef in efeitos:
            if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and isinstance(ef[2], str) and ef[2].startswith('hab.'):
                if ef[3] == 'soma' and _int(ef[4]):
                    if ef[4] < 0: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "a marca de uma cena nunca é negativa (só o Mestre tira marcas)")}')
                    somas[(ef[1], ef[2])] = somas.get((ef[1], ef[2]), 0) + ef[4]
                    if somas[(ef[1], ef[2])] > _th().MARCA_MAX: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, f"a marca de uma cena vai de 0 a {_th().MARCA_MAX} (o freio 2: uma por cena)")}')
                if ef[3] == 'feito':
                    feitos[(ef[1], ef[2])] = feitos.get((ef[1], ef[2]), 0) + 1
                    if feitos[(ef[1], ef[2])] > 1: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, "um feito por cena")}')
    e = _dons_evento_erro(E, ensaio, tipo, efeitos)        # (a parte 2, fase 3) a experiência que passa de 99 sem o nível; o dom desperto sem o feito; o dom de feito sem o feito do mundo
    if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. {e}')
    e = _uso_evento_erro(ensaio, efeitos)                   # (a etapa dos atributos) o treino que chega ao custo vira ponto no mesmo evento
    if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. {e}')
    for ef in efeitos:                                      # o grau conferido com o resto do evento (depois das marcas e do feito do mesmo evento), no evento do Mestre também
        if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'pessoa' and isinstance(ef[2], str) and ef[2].startswith('hab.') and ef[3] == 'grau':
            e = _grau_erro(ensaio, ef[1], ef[2][4:])
            if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. {_erro(ef, e)}')
    # (a parte 2, fase 1a) O EVENTO INTEIRO DEIXA A PEÇA CERTA: a peça cujos efeitos o evento mexe (o efeito que entra, os por escolher, os cheios) tem de sair dele dentro da regra:
    # os efeitos escolhidos e os por escolher até o teto dela, os cheios até os por escolher, o degrau em peça de até 4, um apelão de regra. A escolha (o efeito entra e sai um por
    # escolher, no mesmo evento) passa; o efeito do Mestre que entra a mais numa peça que ainda tem os seus por escolher, não.
    tocadas = sorted({ef[1] for ef in efeitos if isinstance(ef, (list, tuple)) and len(ef) == 5 and ef[0] == 'item' and isinstance(ef[1], str) and ef[2] in ('efeito', 'efeitos_livres', 'cheios_livres')})
    for iid in tocadas:
        it = ensaio['itens']['itens'].get(iid)
        e = _campos_faixa_erro(it, legado_1b(ensaio)) if isinstance(it, dict) else None
        if e: sys.exit(f'evento "{tipo}" recusado, nada mudou. A peça {iid} ({it.get("nome")}) sairia do evento fora da regra: {e}')
    if pend: E['_uso'] = []                                 # (a etapa dos atributos) o treino dos testes foi neste evento (ou não mudava nada)
    if all(ensaio[k] == E[k] for k in ARQS): return None
    if sum(1 for p in ensaio['gente'].values() if isinstance(p, dict) and p.get('jogador')) > 1 and tipo == 'heranca': sys.exit(f'evento "{tipo}" recusado, nada mudou: ficariam dois personagens do jogador (tire o do morto no mesmo evento)')
    for pid, p in ensaio['gente'].items() if tipo != 'casa' else ():       # quem não é o personagem guarda O BLOCO EM QUE o corpo foi mexido pela última vez (o bloco deste evento: o relógio de antes de ele andar): o descanso em casa conta daí (em_cena).
        a = E['gente'].get(pid)                             # O próprio acerto do descanso (evento "casa") não é "estar em cena": ele não marca o bloco (as noites já contadas, o corpo.casa desconta à parte)
        if a is p: continue                                 # o registro que o evento não tocou é o mesmo objeto (o ensaio só copia o que muda)
        if isinstance(a, dict) and isinstance(p, dict) and not p.get('jogador') and p.get('estado') == 'vivo' and (any(a.get(k) != p.get(k) for k in ('corpo', 'feridas', 'mana'))      # a Mana gasta também é estar em cena: as noites de antes não voltam a encher
                                                                                                             or (a.get('pv') != p.get('pv') and _falta(a) != _falta(p))):      # (o conserto F) o PV que só acompanha o máximo (a subida do nível, 31.2) não é corpo mexido: o que conta é o quanto falta
            if not isinstance(p.get('marca'), dict): p['marca'] = {}
            p['marca']['cena'] = agora(E)
    ev = dict(id=E['relogio']['eventos'] + 1, dia=E['relogio']['dia'], bloco=E['relogio']['bloco'], tipo=tipo, onde=onde, quem=list(quem), efeitos=[list(x) for x in efeitos], texto=texto)
    for k in ARQS: E[k] = ensaio[k]
    E['relogio']['eventos'] = ev['id']; E['_novos'].append(ev)
    if any(isinstance(x, (list, tuple)) and list(x[:3]) == ['mundo', 'oculto', G.MARCO] for x in efeitos): da_etapa_registra(E)      # (variedade) a etapa acaba de entrar: vale já
    if tipo != 'gera' and G.ha('morte') and G.vale(E): E.setdefault('_mortes', []).extend(x[1] for x in efeitos if isinstance(x, (list, tuple)) and len(x) == 5 and x[0] == 'pessoa' and list(x[2:]) == ['estado', 'poe', 'morto'])      # (variedade) quem morreu espera o fim do ato: estado.mortes
    return ev


def mortes(E):      # (variedade)
    """(variedade) as linhas do ponto `morte` para quem morreu e ainda não foi contado. Chama-se onde o ato já acabou (a luta fechada, o dia virado, a gravação), nunca no meio de um evento;
    com uma luta aberta, a fila espera no caderno do turno"""
    fila = (E['turno'].pop('mortes', None) or []) + (E.pop('_mortes', None) or [])
    if not fila: return []
    if luta_aberta(E): E['turno']['mortes'] = fila; return []
    return [x for pid in dict.fromkeys(fila) for x in G.junta('morte', E, pid)] + mortes(E)


# ---------- ler o estado (ninguém guarda cópia: tudo sai daqui) ----------
def pv_max(p):
    b = T.pv_max(p['atributos']['Vigor'], p['nivel'])
    if p.get('arvore'):                                     # (a build) o PV dos nós (o mesmo número da ficha da luta)
        import arvore; b = int(b * (1 + arvore.pv_frac(p)))
    return max(1, b - pv_preso(p)) if isinstance(p.get('marca'), dict) and p['marca'].get('pv_preso') else b
def pv_preso(p): return sum(x.get('q', 0) for x in ((p.get('marca') or {}).get('pv_preso') or []) if isinstance(x, dict))      # (a etapa 310, a parte 10) o PV que uma única levou e que só volta no prazo dela: o máximo fica menor até lá (o unica_oficio.virada o solta)
def _falta(p):
    """(o conserto F) o quanto falta para o PV cheio: a marca da cena olha isto, e não o PV (a subida que sobe o máximo e o atual juntos não é corpo mexido)"""
    try: return pv_max(p) - p['pv']
    except (KeyError, TypeError): return None


def mana_max(p, visivel=False):
    """a Mana máxima da pessoa: (Afinidade + Vontade) ÷ 10, mais a melhor tradição dela (a maestria e o dom nela).
    `visivel`: só o dom que a pessoa já viu (a conta que vai à mesa); sem ele, o dom de verdade (a regra)."""
    import talento
    at = p['atributos']; ma = p.get('maestria') or {}; dm = talento.doms_vistos(p) if visivel else talento.doms(p)
    melhor = max([(ma.get(t, 0) if isinstance(ma, dict) else 0) + dm.get(t, 0) for t in T.TRADICOES] + [0])
    mx = T.mana_max(at['Afinidade'], at['Vontade'], melhor) + (_tdn().RESERVA if 'reserva' in (p.get('vicios') or []) else 0)      # (fase 3) o vício do arcano: a reserva
    if p.get('povo'): import povos; mx += povos.mod(p, 'mana')      # (a etapa do Dia 310) o gnomo tem mais Mana
    if p.get('arvore'): import arvore; mx += arvore.mod(p, 'mana')      # (a equipe, acertos) a Mana dos nós da build entra no máximo de verdade (só a ficha da luta a somava, e o primeiro feitiço a perdia)
    if p.get('mana_funda') is not None:                     # (fase 5b) A MANA FUNDA: o preço do grau 5 deixa a máxima à metade até o dia (a virada a tira)
        import tabelas_magia_mundo as W
        mx = int(mx * W.GRAU5['mana'])
    if (p.get('marca') or {}).get('mat.sem_mana'): mx = 0      # (variedade) o lírio que apagou a Mana de quem o forjou: 30 dias (materiais._abre a põe, a virada da área a tira)
    return mx


def sem_nome(p):      # (variedade)
    """(variedade) um lugar guardou o nome dele (terras.py, marca.terra_fica): enquanto dura, a Mana e as passivas dormem"""
    f = (p.get('marca') or {}).get('terra_fica'); return isinstance(f, dict) and 'nome' in f      # (variedade)


def mana(p, visivel=False, dorme=True):      # (variedade) dorme
    """a Mana de agora (a que não está escrita vale a cheia). `visivel`: como a pessoa a vê (nunca acima da máxima que ela conhece)"""
    v = p.get('mana'); mx = mana_max(p)
    if dorme and sem_nome(p): return 0      # (variedade)
    m = mx if not _num(v) else max(0, min(mx, v))
    return min(m, mana_max(p, True)) if visivel else m


def firmeza(E, pid, visivel=False):
    """A FIRMEZA da pessoa fora da luta (contra a maldição e o lugar maldito; a base comum, tabelas.firmeza): a Vontade, a maior maestria, o dom de tradição, o amuleto que
    veste (sem amuleto, metade do bônus da armadura do tronco), com a poção de guarda valendo amuleto da categoria dela enquanto dura. A CONTA ÚNICA: o maldicao.firmeza
    é esta. `visivel`: só o dom que a pessoa já viu (a conta que vai à mesa). A luta soma o calejo por cima."""
    import talento
    p = E['gente'][pid]; eq = pecas(E, pid); ma = p.get('maestria') or {}
    maior = max([v for v in ma.values() if _num(v)] + [0]) if isinstance(ma, dict) else (ma if _num(ma) else 0)
    if p.get('arvore'): maior += 2 * __import__('arvore').mod(p, 'firmeza', (eq['arma'] or {}).get('familia'))      # (a equipe, acertos) a Firmeza dos nós vale também fora da luta (a maldição, o lugar maldito); em dobro porque a conta divide a maestria por dois
    amu = eq['pescoco']['cat'] if eq['pescoco'] and eq['pescoco']['dur'][0] > 0 else None
    g = (p.get('marca') or {}).get('guarda')                # a poção de guarda bebida: amuleto da categoria dela até o bloco que marca
    if isinstance(g, dict) and _int(g.get('ate')) and g['ate'] > agora(E) and _int(g.get('cat')): amu = max(g['cat'], amu if amu is not None else -1)
    tronco = max((it['cat'] for it in eq['veste'] if 'tronco' in (it.get('cobre') or []) and it['dur'][0] > 0), default=None)
    dm = talento.doms_vistos(p) if visivel else talento.doms(p)
    return T.firmeza(p['atributos']['Vontade'], maior, amu, tronco, max([dm.get(t, 0) for t in T.TRADICOES] + [0])) + __import__('catalogo').benzido(E, p)      # (a equipe, catálogo) o Benzimento do dia


def hoje(E, p, chave):
    """o contador de hoje de uma marca {dia, n} (as poções bebidas: 'doses'; o PV devolvido por cura: 'curado'); de outro dia, zero"""
    m = (p.get('marca') or {}).get(chave)
    return m.get('n', 0) if isinstance(m, dict) and m.get('dia') == E['relogio']['dia'] and _num(m.get('n')) else 0


def encanto_carregado(E, enc):
    """o encanto está carregado? (solto, volta a carregar ENCANTO_VOLTA blocos depois, fora da luta)"""
    g = enc.get('gasto') if isinstance(enc, dict) else None
    return not _num(g) or agora(E) - g >= M.ENCANTO_VOLTA


def pecas(E, pid):
    """{'arma': item, 'arma2': item, 'escudo': item, 'veste': [itens]} do que a pessoa veste agora (sai do Livro de Itens)"""
    out = dict(arma=None, arma2=None, escudo=None, veste=[], foco=None, pescoco=None)
    for it in E['itens']['itens'].values():
        if it.get('dono') == pid and it.get('uso'):
            if it['uso'] == 'veste': out['veste'].append(it)
            else: out[it['uso']] = it
    return out


def lutador(E, pid, visivel=False, **mais):
    """a pessoa pronta para o pessoas.ficha e o luta.nova: quem é, o que veste hoje, o PV, as feridas e a pena do corpo (com a da maldição).
    Da etapa da magia: os feitiços, a Mana, a tradição, o dom, a pena da maldição, as maldições, a ferida funda, as poções de hoje, a carga de poções e os elixires;
    no equip, o foco e o amuleto. As cópias das peças vêm sem o que venceu (a bênção, o veneno da lâmina) e com cada encanto dizendo se está carregado.
    O que foi feito antes da luta e ainda vale: a bênção (marca.bencao: benzido), a poção de guarda (marca.guarda: guarda_p, amuleto da categoria dela), e o laço do druida
    com o ermo caçado até o fim (pena_laco, na Conjuração do verde).
    `visivel`: só o dom que a pessoa já viu (a ficha que vai à MESA; também a Mana máxima); sem ele, o dom de verdade (a luta), e `mana_vista` para a mesa da luta."""
    import corpo, talento
    p = E['gente'][pid]; eq = pecas(E, pid); t = agora(E)
    def copia(it):                                          # cópia: a luta não mexe no Livro
        if it is None: return None
        c = copy.deepcopy(it)
        if _num(c.get('benta')) and c['benta'] < t: c.pop('benta')
        if 'veneno' in c and not (isinstance(c['veneno'], dict) and _num(c['veneno'].get('ate')) and c['veneno']['ate'] >= t): c.pop('veneno')
        for enc in c.get('encantos') or []: enc['carregado'] = encanto_carregado(E, enc)
        if (((p.get('marca') or {}).get('laco') or {}).get(c.get('id')) or {}).get('grau'): c['laco'] = True      # (a bancada inteira) a peça que conhece a mão DESTA pessoa assenta nela (pessoas._assenta); no Livro nada muda: a outra pessoa, e na loja, ela serve e vale o mesmo
        return c
    d = dict(id=pid, nome=p['nome'], nivel=p['nivel'], atributos=dict(p['atributos']), maestria=dict(p.get('maestria', {})), pv=p['pv'],
             feridas=[[f['parte'], f['grave']] for f in p['feridas']], pena=corpo.pena(p, t), fol_menos=corpo.folego_menos(p),
             equip=dict(arma=copia(eq['arma']), arma2=copia(eq['arma2']), escudo=copia(eq['escudo']), armaduras=[copia(x) for x in eq['veste']], foco=copia(eq['foco']), amuleto=copia(eq['pescoco'])))
    d.update(feiticos=[f for f in p.get('feiticos') or [] if f not in T.TRUQUES], mana=mana(p, visivel), mana_max=mana_max(p, visivel), tradicao=p.get('tradicao'), dom=dict(talento.doms_vistos(p) if visivel else talento.doms(p)),
             pena_magia=corpo.pena_maldicao(p), maldicoes=copy.deepcopy(p.get('maldicoes') or []), funda=p.get('funda'), doses=hoje(E, p, 'doses'), curado=hoje(E, p, 'curado'),
             carga={b: q for b, q in (p.get('carga') or {}).items() if e_pocao(b) and _num(q) and q > 0},
             elixires=[dict(id=i, pocao=it.get('pocao'), cat=it['cat'], nome=it['nome']) for i, it in E['itens']['itens'].items() if it.get('dono') == pid and it.get('tipo') == 'elixir'])
    m = p.get('marca') or {}; bz = m.get('bencao'); gd = m.get('guarda')
    if isinstance(p.get('habilidades'), dict) and p['habilidades']:
        d['habilidades'] = copy.deepcopy(p['habilidades'])      # (a parte 2, fase 2) as habilidades vão à luta; e as de dia já gastas hoje (o Sopro de Volta: uma por dia, não uma por luta)
        H = _th(); dd = [k for k, r in p['habilidades'].items() if k in H.HABILIDADES and H.HABILIDADES[k]['ritmo'] == 'dia' and isinstance(r, dict) and r.get('usada') == E['relogio']['dia']]
        if dd: d['hab_dia'] = dd
        __import__('evolui').leva(E, pid, p, d, visivel)        # (a equipe, evolui) o jeito de cada técnica vai à luta com ele
    tg = m.get('trunfos')
    if isinstance(tg, dict) and tg.get('em') == t and _int(tg.get('n')): d['trunfos_gastos'] = tg['n']       # os trunfos gastos voltam com um bloco (o bloco seguinte ao da luta)
    if isinstance(bz, dict) and _num(bz.get('ate')) and bz['ate'] >= t: d['benzido'] = True                      # a bênção dada antes da luta (vale do bloco em que foi dada ao seguinte)
    if isinstance(gd, dict) and _num(gd.get('ate')) and gd['ate'] > t and _int(gd.get('cat')): d['guarda_p'] = gd['cat']      # a poção de guarda: amuleto da categoria dela enquanto dura
    if not visivel and mana_max(p, True) != d['mana_max']: d['mana_vista'] = mana_max(p, True)                # o dom de tradição escondido: a luta usa a Mana de verdade, a mesa mostra a que a pessoa conhece
    pl = sum(m.pena_laco(E, pid) for m in modulos('pena_laco'))
    if pl: d['pena_laco'] = pl                                                              # o laço do druida com o ermo caçado até o fim tira da Conjuração dele
    dia = E['relogio']['dia']                               # (fase 1b) o salvamento de 1 PV é um só por dia, venha de onde vier: o Imortal gasto hoje, em qualquer peça da pessoa, tira os outros
    if any(isinstance(x, dict) and x.get('chave') == 'imortal' and isinstance(x.get('gasto'), dict) and x['gasto'].get('dia') == dia
           for it in E['itens']['itens'].values() if it.get('dono') == pid for x in it.get('efeitos') or []): d['salvo_dia'] = True
    import dons                                             # (a parte 2, fase 3) o dom raro (e se já se mostrou), a jura, os dons de feito, os vícios, os usos do dia, o sinal das feridas
    for k in ('dom_raro', 'juramento', 'dons_feito', 'vicios'):        # (a conferência do Dia 59) a ficha da MESA (visivel) só leva o dom raro que já se mostrou
        if p.get(k) and not (k == 'dom_raro' and visivel and not m.get('raro_visto')): d[k] = copy.deepcopy(p[k])
    if d.get('dom_raro'): d['marca'] = {x: m[x] for x in ('raro_visto', 'raro_n') if x in m}
    if m.get('osso') == dia: d['osso_dia'] = True
    if dons.usos_hoje(E, p, 'voz_dobra'): d['voz_dia'] = dons.usos_hoje(E, p, 'voz_dobra')
    if dons.usos_hoje(E, p, 'maos_puxam'): d['maos_dia'] = dons.usos_hoje(E, p, 'maos_puxam')
    if dons.usos_hoje(E, p, 'ferro_nao_matou'): d['salvo_dia'] = True        # o salvamento de 1 PV é um só por dia, venha de onde vier (P5)
    if dons.sinal(E, pid, 'feridas'): d['sinal'] = 'feridas'
    for k in ('classe', 'classe2'):                         # (a parte 2, fase 4) a classe vai à luta (as passivas, as próprias, o voto; a apagada dorme)
        if isinstance(p.get(k), dict): d[k] = copy.deepcopy(p[k])
    if d.get('classe') or d.get('classe2'):                 # (a etapa 310, a parte 10) as únicas: a luta de casa (o Posto), o que o dia já comeu dos usos, e a única do trio de um save de antes (tirada pela semente)
        import unica
        if not fora(E, pid): d['no_posto'] = True
        import unica_luta; d['unicas_traz'] = unica_luta.traz(E, pid)
        ud = unica.do_dia(E, pid)
        if ud: d['unicas_dia'] = ud
        if (m.get('veio_unica') or {}).get('v') not in (None, 'comum'): d['marca'] = dict(d.get('marca') or {}, veio_unica=copy.deepcopy(m['veio_unica']))      # (a equipe, veio) o veio da única dele vai à luta (unica.ficha o lê); quem não tem veio não leva nada
        for k in ('classe', 'classe2'):
            if d.get(k) and str(d[k].get('chave')).count('+') == 2: d[k]['P'] = list(_tcl().do_registro(d[k], E['relogio']['semente'])[0])
    if p.get('jogador') and m.get('vistos_ev') and (d.get('classe') or ((E.get('mundo') or {}).get('oculto') or {}).get('entrada/4') is not None): d['conta_golpes'] = True
    if any(isinstance(x, dict) and x.get('chave') == 'lenda_juramento' for it in (eq['arma'], eq['arma2'], eq['escudo'], eq['foco'], eq['pescoco'], *eq['veste']) if it for x in it.get('efeitos') or []):
        import pecas as PC                                      # (fase 5a) o voto que segura: quem o dono jurou vai à luta
        j = PC.jurados(E, pid)
        if j: d['jurados'] = j
    if any(k in T.FEITICOS and T.FEITICOS[k]['grau'] >= 5 for k in d['feiticos']): d.update(grau5_da_luta(E, pid))      # (fase 5b) o preço do grau 5 e a dívida
    if m.get('pv_preso'): d['pv_menos'] = pv_preso(p)        # (a etapa 310, a parte 10) o PV que uma única levou e ainda não voltou
    if m.get('presa') or m.get('coruja') or m.get('marca_ser') or m.get('doses_boas'): import unica_oficio; unica_oficio.leva_a_luta(E, pid, d, p)      # (a parte 10) a presa jurada, as flechas de coruja, a parte que a Marca despe, as doses do meio da fervura
    if m.get('voltou'): d['voltou'] = True                  # (fase 5b) o Chamado de Volta: uma vez na vida de cada um
    rp = _povo_reg(p)                                       # O POVO (etapa 4b): os traços e a coragem dele vão à luta (o nome vai em `povo_p`: o "povo" do lutador é o corpo das criaturas)
    if p.get('arvore'): d['arvore'] = list(p['arvore'])      # (a equipe, acertos) os nós da build vão à luta: o acerto, o dano, a Defesa, o PV, o fôlego... (a pessoa do mundo pagava o nó e a ficha não o via)
    if rp.get('tracos'): d['tracos'] = list(rp['tracos'])
    if rp.get('coragem'): d['coragem'] = rp['coragem']
    if rp and povo(p) != 'humano': d['povo_p'] = povo(p)    # (a etapa do Dia 310) o que o povo soma na luta (povos.ficha) lê esta chave; o humano não soma nada nela e não a leva
    if m.get('benzimento'): d['coragem'] = d.get('coragem', 0) + __import__('catalogo').benzido(E, p)      # (a equipe, catálogo) o Benzimento do dia, na coragem
    import bancada; bancada.leva(E, p, d, m, t)              # (a bancada inteira) as pedras de feitiço à mão, e a pele e os olhos de quem bebeu antes da luta
    tt = __import__('nome_lamina').na_luta(E, pid)           # (a equipe, nome) o título que vale: a coragem, ou o dano contra o que ele mata
    if tt: d['titulo'] = tt
    d.update(mais)
    ja = set(d); G.avisa('ficha.gente', E, p, d); novos = [k for k in d if k not in ja]      # (variedade)
    if (G.ha('ficha.peca') or G.ha('passiva')) and G.vale(E): d['var'] = True      # (variedade) pessoas.ficha: a peça só de essência também é fonte, e a passiva de quem não tem classe também conta
    if novos: d['da_var'] = novos                           # (variedade) os campos novos, que a pessoas.ficha copia para a ficha com o mesmo nome
    return d


def grau5_da_luta(E, pid):
    """(fase 5b) o que o grau 5 leva à luta de quem sabe um: as moedas do preço que a pessoa pode pagar agora (g5_moedas: o núcleo Lendário ou maior que é dela e não está
    numa obra aberta; os anos, um décimo da vida do povo, se a idade está escrita, com `mata` se passam do máximo; a Mana funda, se não está paga) e a dívida de agora (divida0)"""
    import tabelas_magia_mundo as W
    p = E['gente'][pid]; G = W.GRAU5; ms = []; obras = {o.get('nucleo') for o in E['itens'].get('obras', {}).values()}
    nu = sorted((it['cat'], i) for i, it in E['itens']['itens'].items() if isinstance(it, dict) and it.get('dono') == pid and it.get('tipo') == 'nucleo'
                and _int(it.get('cat')) and it['cat'] >= G['nucleo'] and i not in obras)
    if nu: ms.append(dict(m='nucleo', item=nu[0][1], nome=E['itens']['itens'][nu[0][1]]['nome']))      # o menor que paga
    vida = _povo_reg(p).get('vida') or _tp().POVOS['humano']['vida']
    if _int(p.get('idade')): n = W.anos_grau5(vida[2]); ms.append(dict(m='anos', anos=n, mata=p['idade'] + n > vida[2]))
    if p.get('mana_funda') is None: ms.append(dict(m='mana', dias=G['mana_dias']))
    return dict(g5_moedas=ms, divida0=p.get('divida') or 0)


def valida(E):
    """os invariantes: o que nunca pode ser verdade. Devolve a lista dos problemas (vazia: tudo certo). Nunca quebra: o que tem o tipo errado é um problema da lista."""
    P = []
    def tenta(nome, f):
        try: f()
        except Exception as x: P.append(f'{nome}: registro torto, não dá para conferir ({type(x).__name__}: {x})')
    def relogio():
        r = E['relogio']
        if not (r['dia'] >= 1 and 0 <= r['bloco'] < M.BLOCOS_DIA): P.append(f'relógio fora: dia {r["dia"]}, bloco {r["bloco"]}')
    tenta('o relógio', relogio)
    if sum(1 for p in E['gente'].values() if isinstance(p, dict) and p.get('jogador')) > 1: P.append('há mais de um personagem do jogador')
    L = E['itens']['itens']; O = E['itens'].get('obras', {})
    def pessoa(pid, p):
        n = p.get('nome', pid)
        if p['lugar'] not in E['lugares']: P.append(f'{n} está num lugar que não existe: {p["lugar"]}')
        if not _int(p['moedas']) or p['moedas'] < 0: P.append(f'{n} tem prata errada: {p["moedas"]}')
        if p['estado'] not in M.ESTADOS: P.append(f'{n} tem estado desconhecido: {p["estado"]}')
        if not 0 <= p['pv'] <= pv_max(p): P.append(f'{n} tem PV fora da faixa: {p["pv"]} de {pv_max(p)}')
        if p['estado'] == 'vivo' and p['pv'] <= 0: P.append(f'{n} consta entre os vivos com PV zero')
        for m in M.MEDIDORES:
            if not 0 <= p['corpo'][m] <= M.MED_MAX: P.append(f'{n} tem {m} fora da faixa: {p["corpo"][m]}')
        for b, q in (p.get('carga') or {}).items():
            if not _int(q) or q < 0: P.append(f'{n} carrega quantidade errada de {b}: {q}')
            if not bem_do_mundo(E, b): P.append(f'{n} carrega o que não existe: "{b}"')      # (variedade) bem_do_mundo
        if p.get('grau_oficio', 'diarista') not in M.SALARIO: P.append(f'{n} tem grau de ofício desconhecido: {p.get("grau_oficio")}')
        for k, v in (p.get('maestria') or {}).items():
            if v not in T.MAESTRIAS: P.append(f'{n} tem maestria fora da tabela em {k}: {v}')
        for k in ('talento', 'dom', 'inclinacao', 'tradicao', 'voto', 'laco', 'divida', 'funda', 'mana_funda', 'feiticos'):       # a etapa da magia
            if p.get(k) is not None:
                e = _magia_erro(E, p, k, p[k])
                if e: P.append(f'{n}: {e}')
        if p.get('mana') is not None and not (_num(p['mana']) and 0 <= p['mana'] <= mana_max(p)): P.append(f'{n} tem Mana fora da faixa: {p["mana"]} de {mana_max(p)}')
        mal = p.get('maldicoes') or []
        if not isinstance(mal, list): P.append(f'{n} tem as maldições tortas (não é uma lista)'); mal = []
        for m in mal:
            e = _maldicao_erro(E, m) if isinstance(m, dict) else 'o registro não é um dicionário'
            if e: P.append(f'{n} tem uma maldição torta ({m.get("id", "?") if isinstance(m, dict) else m}): {e}')
        if len({m.get('id') for m in mal if isinstance(m, dict)}) != len(mal): P.append(f'{n} tem duas maldições com o mesmo id')
        if p['estado'] == 'morto' and mal: P.append(f'{n} morreu e ainda tem maldição andando (elas vão para a morte dele)')
        usos = [it.get('uso') for it in L.values() if isinstance(it, dict) and it.get('dono') == pid and it.get('uso') in ('arma', 'arma2', 'escudo', 'foco', 'pescoco')]
        for u in set(usos):
            if usos.count(u) > 1: P.append(f'{n} tem duas peças em "{u}"')
        hb = p.get('habilidades')                           # (a parte 2, fase 2) as habilidades: o catálogo, o grau e a origem, as 6 vagas, as 3 cópias
        if hb is not None:
            if not isinstance(hb, dict): P.append(f'{n} tem as habilidades tortas (não é um dicionário)')
            else:
                for k, r in hb.items():
                    e = _hab_reg_erro(p, k, r, E)      # (variedade)
                    if e: P.append(f'{n}: {e}')
                if __import__('arvore').habs_ocupam(p) > max(_th().VAGAS, __import__('arvore').vagas(p)): P.append(f'{n} guarda mais habilidades que as vagas')      # (variedade)
        P.extend(f'{n}: {e}' for e in __import__('evolui').erros(p))      # (a equipe, evolui) as tranças
        if any(not _int(v) or v > _th().COPIA['tentativas'] for v in (p.get('copias') or {}).values()): P.append(f'{n} tem tentativas de cópia fora da conta (até {_th().COPIA["tentativas"]})')
        for k in NASCE_DONS:                                # (a parte 2, fase 3) a experiência, os pontos, o dom raro, os dons de feito, a jura, as alcunhas, os vícios
            if p.get(k) is not None:
                e = _dons_erro(E, p, k, p[k])
                if e: P.append(f'{n}: {e}')
        if p.get('afeto') is not None:                      # (a etapa do peso) o afeto e o rancor
            if not isinstance(p['afeto'], dict): P.append(f'{n}: o afeto é {{OUTRO: {{a, r, da}}}}')
            else:
                for q, reg in p['afeto'].items():
                    e = _afeto_reg_erro(E, reg)
                    if e or q not in E['gente']: P.append(f'{n}: o afeto por "{q}": {e or "não há essa pessoa"}')
        for k in PESSOA_CLASSE:                             # (a parte 2, fase 4) a classe, a segunda, as fechadas
            if p.get(k) is not None:
                e = _classe_reg_erro(E, p, k, p[k])
                if e: P.append(f'{n}: {e}')
        if isinstance(p.get('classe2'), dict) and not isinstance(p.get('classe'), dict): P.append(f'{n} tem a segunda classe sem a primeira')
        at_ = p.get('atributos') if isinstance(p.get('atributos'), dict) else {}      # (a etapa dos atributos) os doze, o treino de cada um e o uso
        if any(a not in T.ATRIBUTOS or not _int(v) or v < 1 for a, v in at_.items()) or set(at_) not in (set(TA.ANTIGOS), set(T.ATRIBUTOS)): P.append(f'{n} tem os atributos tortos (os doze, ou os seis de antes)')
        elif doze(E) and set(at_) != set(T.ATRIBUTOS): P.append(f'{n} não tem os doze atributos: a entrada dos atributos dá os seis novos a todos (`atributos.py entrada`)')
        tra = p.get('treino_at')
        if tra is not None:
            if not isinstance(tra, dict) or any(a not in at_ or not _int(t) or t < 0 for a, t in tra.items()): P.append(f'{n} tem o treino dos atributos torto (treino_at)')
            else:
                for a, t in tra.items():
                    if at_[a] < TA.TETO_USO and t >= TA.custo(at_[a]): P.append(f'{n} tem {t} de treino em {a}, acima do custo de {at_[a]} ({TA.custo(at_[a])}): o ponto do uso não entrou')
        if (p.get('marca') or {}).get('unicas') is not None:      # (a etapa 310, a parte 10) a conta das únicas
            import unica
            P.extend(f'{n}: {e}' for e in unica.valida(E, pid, p))
        if (p.get('marca') or {}).get('veio_unica') is not None: import veio; P.extend(f'{n}: {e}' for e in veio.valida(E, pid, p))      # (a equipe, veio) o veio da única
        uso_ = (p.get('marca') or {}).get('uso')
        if uso_ is not None and (not isinstance(uso_, dict) or any(a not in at_ or not _int(q) or q < 0 for a, q in uso_.items())): P.append(f'{n} tem o uso dos atributos torto (marca.uso)')
        elif 'Afinidade' in at_ and at_['Afinidade'] - _postos(p).get('Afinidade', 0) - (uso_ or {}).get('Afinidade', 0) < 1: P.append(f'{n} tem a Afinidade de base abaixo de 1 (a subida e o uso passam do que ela tem)')
        for a, q in _postos(p).items():
            if a not in T.ATRIBUTOS or q < 0: P.append(f'{n} tem os pontos de subida tortos (marca.postos: {a} {q})')
            elif q and p['atributos'].get(a, 0) > _tdn().TETO_ATRIBUTO: P.append(f'{n} tem {a} {p["atributos"][a]}, acima de {_tdn().TETO_ATRIBUTO}, com pontos de subida nele (a subida para em {_tdn().TETO_ATRIBUTO})')
        for k in p.get('dons_feito') or []:
            f = ((E.get('mundo') or {}).get('feitos') or {}).get(k)
            if E.get('mundo') and not (isinstance(f, dict) and f.get('quem') == pid): P.append(f'{n} tem o dom de feito "{k}" e o mundo não diz que o feito é dele (mundo.feitos)')
        for k in PESSOA_4B:                                 # a etapa 4b: o povo, a idade, a segunda inclinação
            if p.get(k) is not None:
                e = _pessoa4b_erro(E, p, k, p[k])
                if e: P.append(f'{n}: {e}')
        mm = (p.get('marca') or {}).get('masmorra')         # A DESCIDA (etapa 4b)
        if mm is not None:
            if isinstance((p.get('marca') or {}).get('caca'), dict): P.append(f'{n} tem saída ao ermo e descida abertas ao mesmo tempo')
            e = _descida_erro(E, mm, pid)
            if e: P.append(f'{n} tem a descida (marca.masmorra) torta: {e}')
            elif mm.get('de') is not None:
                d = E['gente'].get(mm['de']); dd = (d.get('marca') or {}).get('masmorra') if isinstance(d, dict) else None
                if p['estado'] == 'morto' or not isinstance(dd, dict) or dd.get('de') is not None or pid not in (dd.get('com') or []) or d.get('estado') != 'vivo':
                    P.append(f'{n} foi junto numa descida que não existe mais (marca.masmorra)')
            elif p['estado'] == 'morto': P.append(f'{n} morreu com a descida aberta: `masmorra.py sair quem={pid}` faz as contas e fecha (ou `masmorra.py larga "por quê" quem={pid}`)')
        s = (p.get('marca') or {}).get('caca')
        if p['estado'] == 'morto':
            if p['moedas'] or p.get('carga'): P.append(f'{n} morreu e ainda tem prata ou carga (quem morre não fica com nada)')
            if s is not None: P.append(f'{n} morreu com a saída aberta: `caca.py volta quem={pid}` faz as contas e fecha (ou `caca.py larga "por quê" quem={pid}`)')
        if s is not None:
            if not isinstance(s, dict) or s.get('ermo') not in E['lugares']: P.append(f'{n} tem a saída (marca.caca) torta: não diz um ermo que existe'); return
            if s.get('de') is not None:
                d = E['gente'].get(s['de']); sd = (d.get('marca') or {}).get('caca') if isinstance(d, dict) else None
                if not isinstance(sd, dict) or pid not in (sd.get('com') or []): P.append(f'{n} foi junto numa saída que não existe mais (marca.caca)')
            else:
                if s.get('fase') not in ('procura', 'encontro', 'luta') or not _int(s.get('restam')) or s['restam'] < 0 or s.get('casa') not in E['lugares'] or not isinstance(s.get('com', []), list):
                    P.append(f'{n} tem a saída (marca.caca) torta')
                elif s['fase'] == 'encontro' and not (isinstance(s.get('encontro'), dict) and especie(s['encontro'].get('especie')) and _int(s['encontro'].get('n')) and s['encontro']['n'] >= 1):
                    P.append(f'{n} tem um bicho à frente que a saída não descreve (marca.caca)')
                elif s['fase'] == 'luta' and not isinstance(s.get('luta'), str): P.append(f'{n} está em luta de caça sem o arquivo dela (marca.caca)')
    for pid, p in E['gente'].items(): tenta(f'a pessoa {pid}', lambda: pessoa(pid, p))
    def item_(iid, it):
        n = f'{it.get("nome", "?")} ({iid})'; dono = it.get('dono')
        if it.get('tipo') not in TIPOS_ITEM: P.append(f'{n} tem tipo desconhecido: {it.get("tipo")}')
        e = _item_magia_erro(it, legado_1b(E)) if it.get('tipo') in TIPOS_ITEM else None
        if e: P.append(f'{n}: {e}')
        if it.get('uso') in USO_DO_TIPO and it.get('tipo') != USO_DO_TIPO[it['uso']]: P.append(f'{n} é {it.get("tipo")} e está em "{it["uso"]}"')
        if not _int(it['cat']) or not 0 <= it['cat'] < len(T.CATS): P.append(f'{n} tem categoria fora da tabela: {it["cat"]}')
        if dono is not None and dono not in E['gente']: P.append(f'{n} tem dono que não existe: {dono}')
        if it.get('uso') and not dono: P.append(f'{n} está em uso sem dono')
        if dono in E['gente'] and E['gente'][dono]['estado'] == 'morto': P.append(f'{n} ' + ('está em uso com alguém que morreu' if it.get('uso') else 'é de alguém que morreu (quem morre não fica com nada)'))
        if not 0 <= it['dur'][0] <= it['dur'][1]: P.append(f'{n} tem durabilidade fora da faixa')
        if it.get('onde') is not None and it['onde'] not in E['lugares']: P.append(f'{n} está num lugar que não existe: {it["onde"]}')
        if it.get('onde') is not None and dono: P.append(f'{n} tem dono e está largada num lugar ao mesmo tempo')
        if it.get('onde') is None and dono is None and not (G.vale(E) and da_etapa('oficina_viva') and da_etapa('oficina_viva').em_arca(E, iid)): P.append(f'{n} não tem dono nem lugar: não está em parte nenhuma')      # (variedade)
        if it.get('solto') and (dono or it.get('onde') is None): P.append(f'{n} consta no chão (sem dono) e tem dono, ou não tem lugar')
        if it.get('uso') and it.get('uso') not in PARTES_VESTE: P.append(f'{n} tem uso desconhecido: {it["uso"]}')
        if it.get('tipo') == 'nucleo' and (it['dur'][0] != it['dur'][1] or it.get('uso')): P.append(f'{n} é núcleo e está gasto ou em uso')
        e = _item4b_erro(it) or _item_hab_erro(it)         # a etapa 4b: a gazua, a chave, o talhe da armadura; a fase 2: o escrito da técnica, a peça do legado
        if e: P.append(f'{n}: {e}')
        if it.get('tipo') == 'chave' and not _abre_ok(E, it.get('abre')): P.append(f'{n} abre o que não existe: "{it.get("abre")}" (uma porta das portas da masmorra, ou o guardado de uma sala)')
        if it.get('uso') == 'veste' and dono in E['gente'] and not serve(it, E['gente'][dono]): P.append(f'{n} está em uso e não serve no corpo de {E["gente"][dono]["nome"]} ({corpo_de(E["gente"][dono])})')
    for iid, it in L.items(): tenta(f'o item {iid}', lambda: item_(iid, it))
    def obra(oid, o):
        if o.get('quem') not in E['gente'] or E['gente'][o['quem']]['estado'] == 'morto': P.append(f'a obra {oid} é de alguém que não existe ou morreu')
        if o.get('lugar') not in E['lugares']: P.append(f'a obra {oid} está num lugar que não existe: {o.get("lugar")}')
        if not _num(o.get('pede')) or o['pede'] < 1 or not _num(o.get('blocos')) or not 0 <= o['blocos'] <= o['pede']: P.append(f'a obra {oid} tem os blocos fora da conta: {o.get("blocos")} de {o.get("pede")}')
        if o.get('tipo') not in M.OBRAS: P.append(f'a obra {oid} tem tipo desconhecido: {o.get("tipo")}')
        if o.get('nucleo') is not None:
            nu = L.get(o['nucleo'])
            if not isinstance(nu, dict) or nu.get('tipo') != 'nucleo': P.append(f'a obra {oid} pede um núcleo que não está no Livro de Itens: {o["nucleo"]}')
            elif nu.get('dono') != o.get('quem'): P.append(f'o núcleo da obra {oid} não está na mão de quem forja')
        if o.get('tipo') == 'ajustar' and o.get('item') not in L: P.append(f'o ajuste {oid} é de uma peça que não está no Livro de Itens')
        if o.get('molde') is not None and not _molde_obra_ok(o['molde']): P.append(f'a obra {oid} tem um molde que não é efeito do catálogo: {o["molde"]}')
        for b, q in (o.get('materia') or {}).items():
            if not _num(q) or q < 0: P.append(f'a obra {oid} tem matéria errada: {q} de {b}')
    for oid, o in O.items(): tenta(f'a obra {oid}', lambda: obra(oid, o))
    def lugar(lid, l):
        n = l.get('nome', lid)
        for b, q in l['estoque'].items():
            if not _num(q) or q < 0: P.append(f'{n} tem estoque errado de {b}: {q}')
        for campo, teto in (('bichos', 'teto'), ('coleta', 'coleta_teto')):
            for b, q in (l.get(campo) or {}).items():
                e = _conta_erro(campo, b, q)
                if e: P.append(f'{n}: {e}'); continue
                t = (l.get(teto) or {}).get(b)
                if _num(t) and q > t: P.append(f'{n} tem mais {b} do que cabe: {q:g} de {t:g}')
            for b, q in (l.get(teto) or {}).items():
                e = _conta_erro(teto, b, q)
                if e: P.append(f'{n}: {e}')
        for campo in ('pop', 'oficina', 'preparo', 'longe', 'perigo', 'vizinhos', 'produz', 'alvo_pecas', 'balcao', 'botica', 'runas', 'santuario', 'maldito', 'covil') + CAMPOS_4B:
            if campo in l:
                e = _lugar_erro(E, campo, None, l[campo])
                if e: P.append(f'{n}: "{campo}" errado ({json.dumps(l[campo], ensure_ascii=False)[:60]}): {e}')
        lugar4b(lid, l, n)
    def lugar4b(lid, l, n):                                 # A ETAPA 4b: as ligações da masmorra e das salas; nenhuma sala é vizinha do que não é sala; o dragão
        Ls = E['lugares']; t = l.get('tipo'); viz = [v for v in (l.get('vizinhos') or []) if v in Ls]
        if t != 'sala':
            for v in viz:
                if Ls[v].get('tipo') == 'sala': P.append(f'{n} tem uma sala por vizinha ({v}): só as salas da mesma masmorra se ligam (a mesa da caça nunca lista uma sala)')
        if t == 'masmorra':
            if l.get('molde') not in M.MOLDES: P.append(f'{n} é masmorra e não diz o molde')
            for k, b in (l.get('bocas') or {}).items():      # (variedade)
                if (Ls.get(b.get('sala')) or {}).get('masmorra') != lid or (Ls.get(b.get('de')) or {}).get('tipo') == 'sala': P.append(f'{n}: a boca "{k}" não liga uma sala dela a um lugar de fora')      # (variedade)
            if any(l.get(k) for k in ('bichos', 'teto', 'coleta', 'coleta_teto')): P.append(f'{n} é masmorra e tem bichos ou coleta: quem mora está nas salas (a caça a listaria como ermo)')
            minhas = {k for k, x in Ls.items() if isinstance(x, dict) and x.get('tipo') == 'sala' and x.get('masmorra') == lid}; vistas = []
            for nv in l.get('niveis') or []:
                for s in nv.get('salas') or []:
                    x = Ls.get(s); vistas.append(s)
                    if not isinstance(x, dict) or x.get('tipo') != 'sala' or x.get('masmorra') != lid or x.get('nivel') != nv.get('n'): P.append(f'{n}: a sala {s} do nível {nv.get("n")} não existe, não é dela ou está noutro nível')
            for s in sorted(minhas - set(vistas)): P.append(f'{n}: a sala {s} é dela e não está em nível nenhum')
            for s in sorted({s for s in vistas if vistas.count(s) > 1}): P.append(f'{n}: a sala {s} está em dois níveis')
            nv1 = ((l.get('niveis') or [{}])[0] or {}).get('salas') or []
            if l.get('entrada') not in nv1: P.append(f'{n}: a entrada ({l.get("entrada")}) não é uma sala do nível 1')
            for k in (l.get('portas') or {}):
                a, _, b = k.partition('|'); xa, xb = Ls.get(a), Ls.get(b)
                if not (isinstance(xa, dict) and isinstance(xb, dict) and a in minhas and b in minhas): P.append(f'{n}: a porta {k} não é de duas salas dela'); continue
                liga = (b in (xa.get('vizinhos') or []) and a in (xb.get('vizinhos') or [])) or any(isinstance(x, dict) and x.get('para') == o for s, o in ((xa, b), (xb, a)) for x in (s.get('segredos') or []))
                if not liga: P.append(f'{n}: a porta {k} não é de uma passagem (nem de um segredo) que existe')
        if t == 'sala':
            m = Ls.get(l.get('masmorra'))
            if not isinstance(m, dict) or m.get('tipo') != 'masmorra': P.append(f'{n} é sala de uma masmorra que não existe ({l.get("masmorra")})')
            elif not any(isinstance(nv, dict) and nv.get('n') == l.get('nivel') and lid in (nv.get('salas') or []) for nv in m.get('niveis') or []): P.append(f'{n} não está no nível que diz ({l.get("nivel")})')
            for v in viz:
                x = Ls[v]
                if x.get('tipo') != 'sala' or x.get('masmorra') != l.get('masmorra'): P.append(f'{n} tem por vizinha {v}, que não é sala da mesma masmorra (a entrada liga ao lado de fora pela masmorra)')
                elif lid not in (x.get('vizinhos') or []): P.append(f'{n} passa a {v}, e {v} não passa a ela (a passagem vale para os dois lados)')
            for x in l.get('segredos') or []:
                o = Ls.get(x.get('para')) if isinstance(x, dict) else None
                if not isinstance(o, dict) or o.get('tipo') != 'sala' or o.get('masmorra') != l.get('masmorra'): P.append(f'{n} tem um segredo para o que não é sala da mesma masmorra ({x})')
            portas = [x['onde'][6:] for x in l.get('armadilhas') or [] if isinstance(x, dict) and isinstance(x.get('onde'), str) and x['onde'].startswith('porta:')]
            for o in portas:
                if o not in (l.get('vizinhos') or []) and not any(isinstance(x, dict) and x.get('para') == o for x in l.get('segredos') or []): P.append(f'{n} tem uma armadilha na porta para {o}, que não é passagem dela')
            if l.get('guardado') is None and any(isinstance(x, dict) and x.get('onde') == 'guardado' for x in l.get('armadilhas') or []): P.append(f'{n} tem uma armadilha no guardado e não guarda nada')
            for b, q in (l.get('do_morto') or {}).items():
                if _num(q) and q > (l.get('estoque') or {}).get(b, 0): P.append(f'{n}: o que ficou junto do corpo ({q:g} de {b}) passa do que o estoque tem ({(l.get("estoque") or {}).get(b, 0):g})')
        elif l.get('do_morto'): P.append(f'{n} não é sala de masmorra e diz o que ficou junto de um corpo (do_morto): fora da sala, a carga e a prata do morto são o estoque do lugar')
        if isinstance(l.get('povos'), dict) and all(_num(v) for v in l['povos'].values()) and sum(l['povos'].values()) > 1 + 1e-9: P.append(f'{n}: as frações da gente (povos) somam mais que 1')
        dr = l.get('dragao')
        if isinstance(dr, dict) and _td() and dr.get('tipo') in _td().TIPOS and dr.get('idade') in _td().IDADES:
            esp = especie(_td().chave(dr['tipo'], dr['idade']))
            if isinstance(esp, dict) and _int(dr.get('pv')):
                mx = int(T.pv_max(esp['atributos']['Vigor'], esp['nivel']) * TB.TAMANHOS[esp['tamanho']]['pv'])
                if dr['pv'] > mx: P.append(f'{n}: o dragão {dr["nome"]} tem PV {dr["pv"]}, acima do máximo dele ({mx})')
    for lid, l in E['lugares'].items(): tenta(f'o lugar {lid}', lambda: lugar(lid, l))
    nomes = [x['dragao']['nome'] for x in E['lugares'].values() if isinstance(x, dict) and isinstance(x.get('dragao'), dict) and isinstance(x['dragao'].get('nome'), str)]
    for nm in sorted({x for x in nomes if nomes.count(x) > 1}): P.append(f'o dragão {nm} mora em dois lugares')
    tenta('a região', lambda: _valida_regiao(E, P))
    return P


def _valida_regiao(E, P):
    """OS INVARIANTES DA ETAPA FINAL: a estrada, a viagem, os campos novos da pessoa e o mundo.json (projeto/ETAPA_FINAL.md). O mundo sem região não tem nada disto."""
    Ls = E['lugares']; G = E['gente']; W = E.get('mundo') or {}
    pares = {}
    for lid, l in Ls.items():
        if not isinstance(l, dict): continue
        n = l.get('nome', lid)
        for v in l.get('vizinhos') or []:
            if isinstance(Ls.get(v), dict) and Ls[v].get('tipo') == 'estrada': P.append(f'{n} tem uma estrada por vizinha ({v}): a estrada liga pela ponta dela, não pelos vizinhos (a caça nunca a lista)')
        if l.get('tipo') != 'estrada': continue
        pt = l.get('ponta')
        if not (isinstance(pt, list) and len(pt) == 2 and pt[0] != pt[1] and all(isinstance(Ls.get(x), dict) and Ls[x].get('tipo') in M.POVOADOS for x in pt)):
            P.append(f'{n} é estrada e a ponta dela não são dois lugares de povo ({", ".join(M.POVOADOS)})'); continue
        k = '|'.join(sorted(pt))
        if k in pares: P.append(f'{n} e {Ls[pares[k]]["nome"]} ligam os mesmos dois lugares'); 
        pares[k] = lid
        if any(l.get(c) for c in ('vizinhos', 'bichos', 'teto', 'coleta', 'coleta_teto')): P.append(f'{n} é estrada e tem vizinhos, bichos ou coleta (a caça a listaria como ermo)')
        if not (_int(l.get('longe')) and M.ESTRADA_LONGE[0] <= l['longe'] <= M.ESTRADA_LONGE[1]): P.append(f'{n} tem os blocos fora da faixa ({M.ESTRADA_LONGE[0]} a {M.ESTRADA_LONGE[1]})')
        if not (_int(l.get('bando', 0)) and l.get('bando', 0) >= 0): P.append(f'{n} tem o bando torto')
        if l.get('passa') is not None and l['passa'] not in Ls: P.append(f'{n} passa por um lugar que não existe: {l["passa"]}')
    casas = W.get('casas') or {}; guildas = W.get('guildas') or {}
    for pid, p in G.items():
        if not isinstance(p, dict): continue
        n = p.get('nome', pid)
        for k in PESSOA_REGIAO:
            if p.get(k) is not None and k != 'herdeiro':
                e = _regiao_erro(E, pid, p, k, p[k])
                if e: P.append(f'{n}: {e}')
        for o, t in (p.get('lacos') or {}).items():
            if o not in G or t not in M.LACOS: P.append(f'{n} tem um laço torto: {o} ({t})')
        h = p.get('herdeiro')
        if h is not None and (h not in G or h == pid or not p.get('jogador')): P.append(f'{n} tem um herdeiro que não serve: {h}')
        v = (p.get('marca') or {}).get('viagem')
        if v is None: continue
        if isinstance((p.get('marca') or {}).get('caca'), dict) or isinstance((p.get('marca') or {}).get('masmorra'), dict): P.append(f'{n} tem viagem e saída (ou descida) abertas ao mesmo tempo')
        e = _viagem_erro(E, v, pid)
        if e: P.append(f'{n} tem a viagem (marca.viagem) torta: {e}')
        elif v.get('de') is not None:
            d = G.get(v['de']); dv = (d.get('marca') or {}).get('viagem') if isinstance(d, dict) else None
            if p['estado'] == 'morto' or not isinstance(dv, dict) or dv.get('de') is not None or pid not in (dv.get('com') or []) or d.get('estado') != 'vivo':
                P.append(f'{n} foi junto numa viagem que não existe mais (marca.viagem)')
        elif p['estado'] == 'morto': P.append(f'{n} morreu com a viagem aberta: `viagem.py larga "por quê" quem={pid}` fecha (as contas da estrada)')
    for cid, c in casas.items():
        if isinstance(c, dict) and c.get('sede') is not None and c['sede'] not in Ls: P.append(f'a casa {c.get("nome", cid)} tem sede num lugar que não existe')
    for gid, g in guildas.items():
        if isinstance(g, dict) and g.get('lider') is not None and g['lider'] not in G: P.append(f'a guilda {g.get("nome", gid)} tem um líder que não existe')
    for fid, f in (W.get('frentes') or {}).items():
        e = _mundo_forma(E, 'frentes', fid, f)
        if e: P.append(f'a frente {fid}: {e}')
    for mid, m in (W.get('missoes') or {}).items():
        e = _mundo_forma(E, 'missoes', mid, m)
        if e: P.append(f'a missão {mid}: {e}')
        elif m.get('quem') is not None and m['quem'] not in G: P.append(f'a missão {mid} foi tomada por quem não existe: {m["quem"]}')
    for rid, r in (W.get('fora') or {}).items():            # (variedade) as terras de fora
        if (e := _mundo_forma(E, 'fora', rid, r)): P.append(f'a terra de fora {rid}: {e}')      # (variedade)
    abertos = 0
    for xid, x in (W.get('caixa') or {}).items():
        e = _mundo_forma(E, 'caixa', xid, x)
        if e: P.append(f'o pedido {xid} da caixa: {e}')
        elif x.get('fim') is None: abertos += 1
    if abertos > M.CAIXA_MAX: P.append(f'a caixa tem {abertos} pedidos abertos (cabem {M.CAIXA_MAX})')
    for nid, x in (W.get('noticias') or {}).items():
        e = _mundo_forma(E, 'noticias', nid, x)
        if e: P.append(f'a notícia {nid}: {e}')
    for sec in ('feitos', 'medidas'):                       # (a parte 2, fase 3) os feitos primeiros ganhos e as medidas
        for k, x in (W.get(sec) or {}).items():
            e = _mundo_forma(E, sec, k, x)
            if e: P.append(f'{"o feito" if sec == "feitos" else "a medida"} {k}: {e}')


if __name__ == '__main__':
    import signal; hasattr(signal, 'SIGPIPE') and signal.signal(signal.SIGPIPE, signal.SIG_DFL)      # a saída cortada (`| head`) acaba o comando calada, sem erro de programa: tudo já foi gravado antes de falar
    a = sys.argv[1:]
    if a[:1] == ['valida']:
        P = valida(carrega()); print('\n'.join(P) if P else 'o estado está inteiro.'); sys.exit(1 if P else 0)
    elif a[:1] == ['eventos']:
        arq = os.path.join(pasta(), 'eventos.jsonl'); n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 15
        for l in (open(arq, encoding='utf-8').read().splitlines()[-n:] if os.path.exists(arq) else []):
            ev = json.loads(l); print(f"#{ev['id']} Dia {ev['dia']}, {M.BLOCOS[ev['bloco']]} · {ev['tipo']}" + (f" · {ev['texto']}" if ev['texto'] else '') + f" · {tantos(len(ev['efeitos']), 'efeito')}")
    elif a[:1] == ['pessoa'] and len(a) > 1:
        E = carrega(); p = E['gente'].get(a[1]) or sys.exit(f'não há a pessoa "{a[1]}"')
        import pessoas, corpo
        from itens import rotulo
        if p['estado'] != 'vivo':                           # do morto só se diz que morreu (e onde): não tem ficha de luta, nem fome, nem forças, nem peça
            print(f"{p['nome']}, nível {p['nivel']}: {morte_diz(E, p)}. Quem morreu não fica com nada: o que era de {p['nome']} caiu ali."); sys.exit()
        casa = em_cena(E, a[1]); p = E['gente'][a[1]]         # quem não é o personagem aparece como VOLTA À CENA agora (o descanso em casa); este comando só olha: nada é gravado
        print(pessoas.linha(pessoas.ficha(lutador(E, a[1]))))
        feridas = ', '.join(f"{f['parte']}{' (grave)' if f['grave'] else ''}, do Dia {f['dia']}" for f in p['feridas']) or 'nenhuma'
        print(f"  corpo: {corpo.diz(p)} · feridas: {feridas} · prata: {p['moedas']} · {em(E, onde(E, a[1]))}")
        if casa: print(f"  ({p['nome']} descansou em casa desde a última vez em cena: é assim que volta a agir)")
        if p.get('carga'): print('  carga: ' + ', '.join(f'{q:g} de {b}' for b, q in bens_ditos(p['carga'])))      # (variedade)
        usos = dict(arma='na mão', arma2='de reserva', escudo='no braço', veste='no corpo', foco='na mão, para lançar', pescoco='no pescoço')      # as mesmas palavras do ato.uso_diz
        for i, it in E['itens']['itens'].items():
            if it.get('dono') == a[1]: print(f"  {i} {rotulo(it, str(it['dur'][0]) + '/' + str(it['dur'][1]))}" + (f" · em uso, {'na cabeça' if it['uso'] == 'veste' and list(it.get('cobre') or []) == ['cabeça'] else usos.get(it['uso'], it['uso'])}" if it.get('uso') else ' · na guarda'))
    elif a[:1] == ['lugar'] and len(a) > 1:
        E = carrega(); l = E['lugares'].get(a[1]) or sys.exit(f'não há o lugar "{a[1]}" (os que há: {", ".join(E["lugares"])})')
        from itens import FEM, rotulo
        bem = nome_bem
        mil = lambda x: f'{int(x):,}'.replace(',', '.') if float(x).is_integer() else f'{x:g}'.replace('.', ',')
        conta = lambda d, teto=None, nome=str: ' · '.join(f"{nome(k)} {mil(v)}" + (f"/{mil(teto[k])}" if teto and k in teto else '') for k, v in d.items()) or 'nada'
        print(f"{l['nome']} [{a[1]}] · {l.get('tipo', 'lugar')}" + (f" · {l['habitat']}" if l.get('habitat') else '') + (f" · perigo {l['perigo']}" if l.get('perigo') else '') + (f" · a {tantos(l['longe'], 'bloco')} dos vizinhos" if l.get('longe') else '')
              + (f" · {mil(l['pop'])} de povo" if l.get('pop') else '') + (' · há cama' if l.get('cama') else '') + (f" · oficina {l['oficina']}" if l.get('oficina') is not None else ''))
        if l.get('sobre'): print(f"  {l['sobre']}")
        if l.get('vizinhos'): print('  vizinhos: ' + ', '.join(f"{E['lugares'][v]['nome']} [{v}]" if v in E['lugares'] else v for v in l['vizinhos']))
        if isinstance(l.get('preparo'), dict) and l['preparo']: print('  preparo da forja: ' + ' · '.join(f"{k} até o {T.CATS[v]}" for k, v in l['preparo'].items() if _int(v) and 0 <= v < len(T.CATS)))
        print('  estoque: ' + conta({k: v for k, v in l['estoque'].items() if v}, nome=bem))
        if isinstance(l.get('produz'), dict) and l['produz']: print('  produz por dia (antes de o preço e a estação mexerem): ' + conta(l['produz'], nome=bem))
        if isinstance(l.get('bichos'), dict) or isinstance(l.get('teto'), dict): print('  SÓ O MESTRE, os bichos (há/cabem): ' + conta(l.get('bichos') or {}, l.get('teto') or {}))
        if isinstance(l.get('coleta'), dict) or isinstance(l.get('coleta_teto'), dict): print('  SÓ O MESTRE, a matéria para tirar (há/cabe): ' + conta(l.get('coleta') or {}, l.get('coleta_teto') or {}, nome=bem))
        if isinstance(l.get('alvo_pecas'), dict) and l['alvo_pecas']: print('  a loja abriu com, na prateleira: ' + ' · '.join(f"{tantos(v, 'peça ' + FEM[int(k)], 'peças ' + (FEM[int(k)][:-1] + 'ns' if FEM[int(k)].endswith('m') else FEM[int(k)] + 's'))}" for k, v in sorted(l['alvo_pecas'].items()) if k.isdigit() and int(k) < len(FEM)) + ' (acima disso, paga menos)')
        outros = {k: v for k, v in l.items() if k not in ('nome', 'em', 'tipo', 'habitat', 'perigo', 'longe', 'pop', 'cama', 'oficina', 'sobre', 'vizinhos', 'preparo', 'estoque', 'produz', 'bichos', 'teto', 'coleta', 'coleta_teto', 'alvo_pecas', 'balcao')}
        if outros: print('  e mais: ' + ' · '.join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in outros.items()))
        for i, it in E['itens']['itens'].items():
            if it.get('onde') == a[1]: print(f"  {i} {rotulo(it)}" + ((' · NO CHÃO, junto de um corpo (quem fica com ela é decisão de cena)' if de_morto(it) else ' · NO CHÃO, de quem achar') if it.get('solto') else ' · na prateleira'))
    elif a[:1] == ['mestre'] and len(a) in (2, 3):
        E = carrega()
        try: ef = json.loads(a[1])
        except ValueError as x: sys.exit(f'os efeitos vêm em JSON: uma lista de efeitos, cada um uma lista ({x}). Veja os verbos: python3 estado.py')
        if not isinstance(ef, list) or not ef or not all(isinstance(x, list) for x in ef): sys.exit('os efeitos são uma lista de listas: \'[["pessoa","eu","moedas","soma",5]]\'')
        if len(a) < 3 or not a[2].strip(): sys.exit('diga o que houve, entre aspas: o evento do Mestre vai para o registro e para o RETOMAR com esse texto (`python3 estado.py mestre \'[["pessoa","eu","moedas","soma",5]]\' "achou cinco moedas"`)')
        antes = mao_antes(E, ef)
        ev = aplica(E, 'mestre', ef, quem=[x[1] for x in ef if x[:1] == ['pessoa'] and len(x) > 1 and x[1] in E['gente']][:1], texto=a[2])
        if not ev: print('nada mudou: os efeitos já eram verdade. Nenhum evento foi registrado.'); sys.exit()
        m = mao_diz(E, ef, antes)      # (o conserto 2) a mão do Mestre em prata, nível, vida ou item sai no RETOMAR com a marca DO MESTRE e a quantia
        if m: ev['mao'] = m; print('DO MESTRE (vai ao RETOMAR, à vista do jogador): ' + ' · '.join(m))
        grava(E); print(f"evento #{ev['id']} (mestre): {ev['texto']} · {tantos(len(ev['efeitos']), 'efeito')}"); P = valida(E)
        if P: print('ATENÇÃO, o estado ficou com problema:\n  ' + '\n  '.join(P))
    elif a[:1] == ['entrada'] and len(a) == 2:
        E = carrega(); ev = entrada(E, a[1])
        if not ev: print(f'a entrada da fase {a[1]} já estava no save: nada mudou.'); sys.exit()
        grava(E); print(f"evento #{ev['id']} (entrada): {ev['texto']}" + (f"\n{ev['talento']}" if ev.get('talento') else '')); P = valida(E)
        if P: print('ATENÇÃO, o estado ficou com problema:\n  ' + '\n  '.join(P))
    else: print(__doc__)
