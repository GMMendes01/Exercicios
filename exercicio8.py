def insertion_sort_tres_listas(listas_array):
    for i in range(1, len(listas_array)):
        key_lista = listas_array[i]
        key_valor = key_lista[1]
        j = i - 1
        
        while j >= 0 and key_valor < listas_array[j][1]:
            listas_array[j + 1] = listas_array[j]
            j -= 1
        
        listas_array[j + 1] = key_lista
        
    return listas_array

listas_para_ordenar = [
    [10, 4.5, 'A'], 
    [20, 1.2, 'B'], 
    [30, 8.9, 'C']
]
print(f"\nLista de Listas original:")
for item in listas_para_ordenar:
    print(f"  {item}")

listas_ordenadas = insertion_sort_tres_listas(listas_para_ordenar.copy())

print(f"Lista de Listas ordenada pelo SEGUNDO elemento:")
for item in listas_ordenadas:
    print(f"  {item}")