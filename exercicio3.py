def insertion_sort_decimais(array):
    for i in range(1, len(array)):
        key = array[i]
        j = i - 1
        while j >= 0 and key < array[j]:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = key
    return array

lista_decimais = [3.14, 1.618, 2.71, 0.577, 4.0]
print(f"\nLista original: {lista_decimais}")
lista_ordenada = insertion_sort_decimais(lista_decimais.copy())
print(f"Lista ordenada (Insertion Sort): {lista_ordenada}")