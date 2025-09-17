def bubble_sort_crescente(array):
    n = len(array)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
        if not swapped:
            break
    return array

lista_inteiros = [12, 23, 4, 90, 9, 30]
print(f"Lista original: {lista_inteiros}")
lista_ordenada = bubble_sort_crescente(lista_inteiros.copy())
print(f"Lista ordenada (Bubble Sort): {lista_ordenada}")