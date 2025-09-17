def selection_sort_duplo(array):
    n = len(array)
    for i in range(n // 2):
        min_idx = i
        max_idx = i
        
        for j in range(i + 1, n - i):
            if array[j] < array[min_idx]:
                min_idx = j
            elif array[j] > array[max_idx]:
                max_idx = j

        if min_idx != i:
            array[i], array[min_idx] = array[min_idx], array[i]
        
        last_unsorted_idx = n - 1 - i
        
        if max_idx == i:
            max_idx = min_idx

        if max_idx != last_unsorted_idx:
            array[last_unsorted_idx], array[max_idx] = array[max_idx], array[last_unsorted_idx]
            
    return array

lista_selecao_dupla = [5, 3, 8, 1, 9, 2, 7, 4]
print(f"Lista original (Seleção Dupla): {lista_selecao_dupla}")
lista_ordenada = selection_sort_duplo(lista_selecao_dupla.copy())
print(f"Lista ordenada: {lista_ordenada}")