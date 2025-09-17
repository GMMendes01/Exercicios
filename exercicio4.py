def merge_sort_recursivo(array):
    if len(array) <= 1:
        return array

    mid = len(array) // 2
    left_half = array[:mid]
    right_half = array[mid:]

    left_half = merge_sort_recursivo(left_half)
    right_half = merge_sort_recursivo(right_half)

    return merge(left_half, right_half)

def merge(left, right):
    merged_array = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged_array.append(left[i])
            i += 1
        else:
            merged_array.append(right[j])
            j += 1

    merged_array.extend(left[i:])
    merged_array.extend(right[j:])
    
    return merged_array

lista_merge = [54, 26, 93, 17, 77, 31, 44, 55, 20]
print(f"Lista original (Merge Sort): {lista_merge}")
lista_ordenada = merge_sort_recursivo(lista_merge)
print(f"Lista ordenada (Merge Sort): {lista_ordenada}")