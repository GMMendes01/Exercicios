def merge_iterative(array, l, m, r):
    n1 = m - l + 1
    n2 = r - m
    L = array[l : l + n1]
    R = array[m + 1 : m + 1 + n2]

    i = 0
    j = 0
    k = l

    while i < n1 and j < n2:
        if L[i] <= R[j]:
            array[k] = L[i]
            i += 1
        else:
            array[k] = R[j]
            j += 1
        k += 1

    while i < n1:
        array[k] = L[i]
        i += 1
        k += 1

    while j < n2:
        array[k] = R[j]
        j += 1
        k += 1

def merge_sort_iterativo(array):
    n = len(array)
    curr_size = 1

    while curr_size < n:
        left_start = 0
        while left_start < n - 1:
            mid = min(left_start + curr_size - 1, n - 1)
            right_end = min(left_start + 2 * curr_size - 1, n - 1)
            
            merge_iterative(array, left_start, mid, right_end)
            left_start += 2 * curr_size

        curr_size = 2 * curr_size
        
    return array

lista_iterativa = [15, 25, 6, 8, 12, 4, 30, 2]
print(f"Lista original (Merge Sort Iterativo): {lista_iterativa}")
lista_ordenada = merge_sort_iterativo(lista_iterativa.copy())
print(f"Lista ordenada: {lista_ordenada}")