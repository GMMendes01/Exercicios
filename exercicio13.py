def inverter_lista(array):
    left = 0
    right = len(array) - 1
    
    while left < right:
        array[left], array[right] = array[right], array[left]
        left += 1
        right -= 1
    return array

lista_para_inverter = [1, 2, 3, 4, 5]
print(f"Lista original: {lista_para_inverter}")
lista_invertida = inverter_lista(lista_para_inverter.copy())
print(f"Lista invertida: {lista_invertida}")