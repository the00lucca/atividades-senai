def filtrar_pares(numeros):
    pares = []

    for numero in numeros:
        if numero % 2 == 0:
            pares.append(numero)

    return pares


lista = [1, 4, 7, 10, 13, 16]

resultado = filtrar_pares(lista)

print("Números pares:", resultado)