melhor = [1, 2, 3, 4, 5] 
medio = [3, 5, 1, 4, 2] 
pior = [5, 4, 3, 2, 1] 
 
# Buble Sort 
def bublesort(lista): 
    comparacoes = 0 
    alteracoes = 0 
    for iter in range(1, len(lista)): 
        for i in range(len(lista) - iter): 
            bolha = [i, i+1] 
            if lista[bolha[0]] > lista[bolha[1]]: 
                alteracoes += 1 
                lista[bolha[0]], lista[bolha[1]] = lista[bolha[1]], lista[bolha[0]] 
            comparacoes += 1 
    return (lista, alteracoes, comparacoes) 
 
# Encontra o menor valor -> Selection Sort 
def encontra_menor(lista, inte): 
    menor = lista[0]  # armazena o menor valor 
    indice_menor = 0  # indice do menor valor 
    for i in range(1, len(lista)): 
        if lista[i] < menor: 
            menor = lista[i] 
            indice_menor = i 
        inte += 1 
    return indice_menor, inte 
 
# Ordena a lista -> Selection Sort 
def ordena_por_selecao(lista): 
    nova_lista = [] 
    iteracoes = 0 
    for i in range(len(lista)): 
        indice_menor = encontra_menor(lista, iteracoes) 
        nova_lista.append(lista.pop(indice_menor[0])) 
        iteracoes = indice_menor[1] 
    return nova_lista, iteracoes 
 
print('Bubble Sort') 
 
res_melhor_buble = bublesort(melhor) 
res_medio_buble = bublesort(medio) 
res_pior_buble = bublesort(pior) 
 
print(f'Melhor Caso -> Lista resultante: {res_melhor_buble[0]}, Quantidade de trocas {res_melhor_buble[1]}, Iteracoes: {res_melhor_buble[2]}') 

print(f'Caso Médio -> Lista resultante: {res_medio_buble[0]}, Quantidade de trocas {res_medio_buble[1]}, Iteracoes: {res_medio_buble[2]}') 
 
print(f'Pior Caso -> Lista resultante: {res_pior_buble[0]}, Quantidade de trocas {res_pior_buble[1]}, Iteracoes: {res_pior_buble[2]}') 
 
print('Selection Sort') 
 
res_melhor_selection = ordena_por_selecao(melhor) 
res_medio_selection = ordena_por_selecao(medio) 
res_pior_selection = ordena_por_selecao(pior) 
 
print(f'Melhor Caso -> Lista resultante: {res_melhor_selection[0]}, Iteracoes: {res_melhor_selection[1]}') 
 
print(f'Caso Médio -> Lista resultante: {res_medio_selection[0]}, Iteracoes: {res_medio_selection[1]}') 
 
print(f'Pior Caso -> Lista resultante: {res_pior_selection[0]}, Iteracoes: {res_pior_selection[1]}') 