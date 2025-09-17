def selection_sort_alfabetico(array):
    n = len(array)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if array[j] < array[min_idx]:
                min_idx = j
        array[i], array[min_idx] = array[min_idx], array[i]
    return array

lista_strings = ["uva", "banana", "abacaxi", "laranja", "kiwi"]
print(f"\nLista original: {lista_strings}")
lista_ordenada = selection_sort_alfabetico(lista_strings.copy())
print(f"Lista ordenada (Selection Sort): {lista_ordenada}")