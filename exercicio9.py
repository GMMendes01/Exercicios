import time
import random

def bubble_sort(array):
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

def quick_sort_base(array, low, high):
    if low < high:
        pi = partition_base(array, low, high)
        quick_sort_base(array, low, pi - 1)
        quick_sort_base(array, pi + 1, high)

def partition_base(array, low, high):
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
        if array[j] <= pivot:
            i = i + 1
            array[i], array[j] = array[j], array[i]
    array[i + 1], array[high] = array[high], array[i + 1]
    return i + 1

LIST_SIZE = 1000
lista_aleatoria = [random.randint(1, 10000) for _ in range(LIST_SIZE)]

lista_bubble = lista_aleatoria.copy()
start_time = time.time()
bubble_sort(lista_bubble)
end_time = time.time()
tempo_bubble = (end_time - start_time) * 1000

lista_quick = lista_aleatoria.copy()
start_time = time.time()
quick_sort_base(lista_quick, 0, len(lista_quick) - 1)
end_time = time.time()
tempo_quick = (end_time - start_time) * 1000

print(f"\nLista de {LIST_SIZE} elementos aleatórios")
print(f"Tempo de execução (Bubble Sort): {tempo_bubble:.4f} ms")
print(f"Tempo de execução (Quick Sort): {tempo_quick:.4f} ms")