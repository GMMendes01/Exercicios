def quick_sort_contagem(array, low, high, comparison_count):
    if low < high:
        pi, comparisons_in_partition = partition(array, low, high)
        
        comparison_count[0] += comparisons_in_partition

        quick_sort_contagem(array, low, pi - 1, comparison_count)
        quick_sort_contagem(array, pi + 1, high, comparison_count)

    return comparison_count[0]

def partition(array, low, high):
    pivot = array[high]
    i = low - 1
    comparisons = 0
    
    for j in range(low, high):
        comparisons += 1
        if array[j] <= pivot:
            i = i + 1
            array[i], array[j] = array[j], array[i]

    array[i + 1], array[high] = array[high], array[i + 1]
    
    return i + 1, comparisons

lista_quick = [10, 80, 30, 90, 40, 50, 70]
n = len(lista_quick)
count = [0] 

print(f"\nLista original (Quick Sort): {lista_quick}")
total_comparisons = quick_sort_contagem(lista_quick, 0, n - 1, count)

print(f"Lista ordenada (Quick Sort): {lista_quick}")
print(f"Total de comparações realizadas: {total_comparisons}")