def encontrar_segundo_maior(array):
    if len(array) < 2:
        return None

    maior = array[0]
    segundo_maior = None

    for item in array:
        if item > maior:
            segundo_maior = maior
            maior = item
        elif item != maior:
            if segundo_maior is None or item > segundo_maior:
                segundo_maior = item

    return segundo_maior

lista_segundo_maior = [12, 35, 1, 10, 34, 1]
print(f"\nLista de busca: {lista_segundo_maior}")
segundo_maior_elemento = encontrar_segundo_maior(lista_segundo_maior)
print(f"O segundo maior elemento é: {segundo_maior_elemento}")