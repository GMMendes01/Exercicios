def remover_duplicados_manter_ordem(array):
    seen = set()
    result = []
    for item in array:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

lista_duplicados = [10, 20, 10, 30, 40, 20, 50, 40]
print(f"\nLista original: {lista_duplicados}")
lista_sem_duplicados = remover_duplicados_manter_ordem(lista_duplicados)
print(f"Lista sem duplicados (ordem mantida): {lista_sem_duplicados}")