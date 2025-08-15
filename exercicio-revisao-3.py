def positivo():
    lista = [1,-2,3,4,5,6,7]
    for n in lista:
        if n < 0:
            return print(False)
    return print(True)

positivo()