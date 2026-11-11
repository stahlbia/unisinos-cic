# -*- coding: utf-8 -*-
"""Calcula First, Follow e a tabela LL(1) de uma gramatica, e simula o
reconhecimento de uma entrada com pilha e tabela.

Codigo do material de conteudo. Executar:  python3 firstfollow.py

Como escrever a gramatica:
  cada nao terminal aponta para a lista de suas producoes;
  cada producao e a lista dos simbolos do corpo;
  ['vazio'] representa a producao vazia (epsilon).
"""

VAZIO = "vazio"          # a producao vazia (epsilon); a lista [] tambem serviria,
                         # mas o marcador aparece escrito na saida e na tabela
FIM = "$"                # o marcador de fim de entrada


def nao_terminais(G):
    return list(G.keys())


def terminais(G):
    """Todo simbolo que aparece em algum corpo e nao e nao terminal."""
    achados = []
    for producoes in G.values():
        for corpo in producoes:
            for simbolo in corpo:
                if simbolo not in G and simbolo != VAZIO and simbolo not in achados:
                    achados.append(simbolo)
    return achados


def first_de_cadeia(cadeia, FIRST, G):
    """First de um corpo inteiro: percorre da esquerda ate achar um
    simbolo que nao derive vazio."""
    saida = set()                       # terminais que podem comecar a cadeia
    todos_anulam = True                 # ainda nao achamos simbolo que nao anula
    for simbolo in cadeia:
        if simbolo == VAZIO:            # corpo vazio: so o proprio vazio
            continue
        conjunto = FIRST[simbolo] if simbolo in FIRST else {simbolo}  # terminal: ele mesmo
        saida |= (conjunto - {VAZIO})   # o que pode comecar aqui
        if VAZIO not in conjunto:       # este simbolo nao deriva vazio:
            todos_anulam = False        # o exame para por aqui
            break
    if todos_anulam:                    # todos derivam vazio:
        saida.add(VAZIO)                # a cadeia inteira deriva vazio
    return saida


def calcula_first(G):
    FIRST = {nt: set() for nt in G}     # comeca com todos os conjuntos vazios
    for t in terminais(G):              # regra 1: terminal comeca consigo
        FIRST[t] = {t}
    mudou = True
    while mudou:                        # repete ate nada mudar
        mudou = False
        for nt, producoes in G.items():
            for corpo in producoes:
                antes = len(FIRST[nt])  # tamanho antes, para saber se mudou
                if corpo == [VAZIO]:    # regra 2: producao vazia
                    FIRST[nt].add(VAZIO)
                else:                   # regra 3: copia o First do comeco do corpo
                    FIRST[nt] |= first_de_cadeia(corpo, FIRST, G)
                if len(FIRST[nt]) != antes:
                    mudou = True        # entrou algo novo: mais uma passada
    return FIRST


def calcula_follow(G, inicial, FIRST):
    FOLLOW = {nt: set() for nt in G}    # comeca com todos os conjuntos vazios
    FOLLOW[inicial].add(FIM)            # regra 1: o inicial recebe $
    mudou = True
    while mudou:                        # repete ate nada mudar
        mudou = False
        for nt, producoes in G.items():
            for corpo in producoes:
                for i, simbolo in enumerate(corpo):
                    if simbolo not in G:
                        continue        # Follow so existe para nao terminal
                    resto = corpo[i + 1:]        # o que vem depois do simbolo
                    antes = len(FOLLOW[simbolo])
                    if resto:           # regra 2: o que comeca depois dele
                        depois = first_de_cadeia(resto, FIRST, G)
                        FOLLOW[simbolo] |= (depois - {VAZIO})
                        if VAZIO in depois:      # regra 3: o resto anula
                            FOLLOW[simbolo] |= FOLLOW[nt]
                    else:               # regra 3: esta no fim do corpo
                        FOLLOW[simbolo] |= FOLLOW[nt]
                    if len(FOLLOW[simbolo]) != antes:
                        mudou = True    # entrou algo novo: mais uma passada
    return FOLLOW


def monta_tabela(G, FIRST, FOLLOW):
    """Preenche M[nao terminal, terminal] e acusa os conflitos."""
    M, conflitos = {}, []               # tabela e lista de celulas em disputa
    for nt, producoes in G.items():
        for corpo in producoes:
            comeco = first_de_cadeia(corpo, FIRST, G)   # First do corpo inteiro
            for t in comeco - {VAZIO}:           # regra 1 da montagem
                if (nt, t) in M:                 # celula ja ocupada: conflito
                    conflitos.append((nt, t))
                M[(nt, t)] = corpo
            if VAZIO in comeco:                  # regra 2: usa o Follow
                for t in FOLLOW[nt]:
                    if (nt, t) in M:
                        conflitos.append((nt, t))
                    M[(nt, t)] = corpo
    return M, conflitos


def simula(G, M, inicial, entrada):
    """Reconhece a entrada com pilha e tabela, imprimindo cada passo."""
    pilha = [FIM, inicial]                       # base $, topo = simbolo inicial
    fita = list(entrada) + [FIM]                 # a entrada termina com $
    print("%-3s %-16s %-18s %s" % ("#", "PILHA", "ENTRADA", "ACAO"))
    passo = 0
    while True:
        passo += 1
        topo = pilha[-1]                         # o topo da pilha escolhe a linha
        atual = fita[0]                          # o token da vez escolhe a coluna
        vpilha = "".join(reversed(pilha))        # pilha impressa do topo para a base
        vfita = " ".join(fita)                   # entrada que ainda falta ler
        if topo == FIM and atual == FIM:         # os dois chegaram ao $ juntos
            print("%-3d %-16s %-18s %s" % (passo, vpilha, vfita, "ACEITA"))
            return True
        if topo not in G:                        # topo e terminal: casa
            if topo == atual:                    # iguais: retira os dois
                print("%-3d %-16s %-18s casa '%s'" % (passo, vpilha, vfita, topo))
                pilha.pop()
                fita.pop(0)
            else:                                # diferentes: erro sintatico
                print("%-3d %-16s %-18s ERRO: esperava '%s'"
                      % (passo, vpilha, vfita, topo))
                return False
        else:                                    # topo e nao terminal
            corpo = M.get((topo, atual))         # consulta M[topo, token]
            if corpo is None:                    # celula vazia: erro sintatico
                print("%-3d %-16s %-18s ERRO: M[%s,%s] vazia"
                      % (passo, vpilha, vfita, topo, atual))
                return False
            print("%-3d %-16s %-18s %s -> %s"
                  % (passo, vpilha, vfita, topo, " ".join(corpo)))
            pilha.pop()                          # tira o nao terminal do topo
            if corpo != [VAZIO]:                 # empilha de tras para frente
                for simbolo in reversed(corpo):
                    pilha.append(simbolo)


def relatorio(G, inicial, entradas):
    FIRST = calcula_first(G)
    FOLLOW = calcula_follow(G, inicial, FIRST)
    M, conflitos = monta_tabela(G, FIRST, FOLLOW)
    ordem = nao_terminais(G)
    # larguras das colunas calculadas a partir da gramatica, para alinhar
    lnt = max(len(nt) for nt in ordem)
    cols = terminais(G) + [FIM]
    lcel = max([len(" ".join(c)) for c in M.values()] + [len(c) for c in cols]) + 2
    print("== FIRST ==")
    for nt in ordem:
        print("  First(%s)%s = { %s }" % (nt, " " * (lnt - len(nt)), ", ".join(sorted(FIRST[nt]))))
    print("== FOLLOW ==")
    for nt in ordem:
        print("  Follow(%s)%s = { %s }" % (nt, " " * (lnt - len(nt)), ", ".join(sorted(FOLLOW[nt]))))
    print("== TABELA M ==")
    print(" " * (lnt + 1) + "".join(c.ljust(lcel) for c in cols))
    for nt in ordem:
        linha = nt.ljust(lnt + 1)
        for c in cols:
            corpo = M.get((nt, c))
            linha += (" ".join(corpo) if corpo else "-").ljust(lcel)
        print(linha)
    print("celulas preenchidas: %d de %d" % (len(M), len(ordem) * len(cols)))
    print("conflitos:", conflitos if conflitos else "nenhum (a gramatica e LL(1))")
    for e in entradas:
        print("\n== SIMULACAO: %s ==" % " ".join(e))
        simula(G, M, inicial, e)
    return FIRST, FOLLOW, M, conflitos


if __name__ == "__main__":
    print("#" * 62)
    print("# GRAMATICA DE TRABALHO: SOMA E PARENTESES")
    print("#" * 62)
    # gramatica de trabalho: soma e parenteses (El e o nome de E')
    G1 = {
        "E":  [["T", "El"]],
        "El": [["+", "T", "El"], [VAZIO]],
        "T":  [["(", "E", ")"], ["id"]],
    }
    relatorio(G1, "E", [["id", "+", "id"], ["id", "+", "+", "id"], ["(", "id", ")"]])

    print("\n" + "#" * 62)
    print("# VERSAO COMPLETA, COM O PRODUTO (extensao)")
    print("#" * 62)
    G1c = {
        "E":  [["T", "El"]],
        "El": [["+", "T", "El"], [VAZIO]],
        "T":  [["F", "Tl"]],
        "Tl": [["*", "F", "Tl"], [VAZIO]],
        "F":  [["(", "E", ")"], ["id"]],
    }
    relatorio(G1c, "E", [["id", "+", "id", "*", "id"]])

    print("\n" + "#" * 62)
    print("# CAMINHO DO IMPORT")
    print("#" * 62)
    G2 = {
        "Caminho":  [["nome", "Caminhol"]],
        "Caminhol": [[".", "nome", "Caminhol"], [VAZIO]],
    }
    relatorio(G2, "Caminho", [["nome", ".", "nome", ".", "nome"],
                              ["nome", ".", ".", "nome"]])

    print("\n" + "#" * 62)
    print("# COMANDOS COM else OPCIONAL (mostra conflito)")
    print("#" * 62)
    G3 = {
        "Cmd":   [["if", "Cond", "then", "Cmd", "Resto"], ["outro"]],
        "Resto": [["else", "Cmd"], [VAZIO]],
        "Cond":  [["id"]],
    }
    relatorio(G3, "Cmd", [])
