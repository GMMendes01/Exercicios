def bubble_sort_decrescente_trocas(array):
    n = len(array)
    trocas = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if array[j] < array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
                trocas += 1
        if not swapped:
            break
    return array, trocas

lista_desc = [12, 23, 4, 90, 9, 30]
print(f"\nLista original: {lista_desc}")
lista_ordenada, total_trocas = bubble_sort_decrescente_trocas(lista_desc.copy())
print(f"Lista ordenada (Decrescente): {lista_ordenada}")
print(f"Total de trocas realizadas: {total_trocas}")