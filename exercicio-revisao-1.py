def contagem(texto, carctere):
    contador = 0
    for f in texto:
        if f == carctere:
            contador += 1
    return

texto = input("Digite um string: ")
caractere = input("Digite o carctere que deseja contar: ")

print(f"O carctere {caractere} aparece {contagem(texto,caractere)} vezes na string.")