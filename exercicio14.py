def mesclar_listas_ordenadas(list1, list2):
    merged_list = []
    i = j = 0

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged_list.append(list1[i])
            i += 1
        else:
            merged_list.append(list2[j])
            j += 1

    merged_list.extend(list1[i:])
    merged_list.extend(list2[j:])
    
    return merged_list

lista_a = [1, 3, 5, 7]
lista_b = [2, 4, 6, 8]
print(f"\nLista A: {lista_a}")
print(f"Lista B: {lista_b}")
lista_mesclada = mesclar_listas_ordenadas(lista_a, lista_b)
print(f"Lista mesclada e ordenada: {lista_mesclada}")