import time

# Pesquisa Linear - Percorre todos os elementos da lista até ecnontrar o correto
def pesquisa_linear(lista, alvo):
    # Criação de uma variavel apra armazenar a quantidade de passs necessários para encontrar o valor desejado
    passos = 0

    for i, item in enumerate(lista):
        # Incremneta a quantidade de passos percorridos
        passos += 1

        # Verifica se o valor encontrado é o desejado
        if item == alvo:
            return i, passos
    
    # Caso o elemento não esteja na lista retorna -1
    return -1, passos

# Pesquisa Binaria - Verifica o valor no indice mediano da Lista, eliminando metade dos valores até encontrar o valor desejado
def pesquisa_binaria(lista, alvo):
    # Criação de uma variavel apra armazenar a quantidade de passs necessários para encontrar o valor desejado
    passos = 0

    #Define os indices em que o elemento será buscado
    esquerda, direita = 0, len(lista) - 1

    while esquerda <= direita:
        # Incremneta a quantidade de passos percorridos
        passos += 1

        # Define qual elemento deve ser analisado
        meio = (esquerda + direita) // 2

        # Verifica se o valor encontrado é o desejado
        if lista[meio] == alvo:
            return meio, passos
        
        # Corta a meteade inferior da lista
        elif lista[meio] < alvo:
            esquerda = meio + 1
        
        # Corta a metade superior da Lista
        else:
            direita = meio - 1

    # Caso o elemento não esteja na lista retorna -1
    return -1, passos

# Função para comparação dos algoritmos de busca Binária e Busca Linear
def comparar_algoritmos(n=10000):
    # Cria uma lista de n elementos que será percorrida
    lista = list(range(n))

    # Define o ultimo elemnto da Lista como elemento a ser encontrado
    alvo = lista[len(lista)-1]
    
    # Pesquisa Linear
    inicio = time.time()
    idx_linear, passos_linear = pesquisa_linear(lista, alvo)
    tempo_linear = time.time() - inicio

    # Pesquisa Binária
    inicio = time.time()
    idx_binaria, passos_binaria = pesquisa_binaria(lista, alvo)
    tempo_binaria = time.time() - inicio

    # Resultados
    print("==== Resultados da Comparação ====")
    print(f"Alvo pesquisado: {alvo}")
    print(f"[Linear]  Índice: {idx_linear}, Passos: {passos_linear}, Tempo: {tempo_linear:.20f} s")
    print(f"[Binária] Índice: {idx_binaria}, Passos: {passos_binaria}, Tempo: {tempo_binaria:.20f} s")

comparar_algoritmos()
