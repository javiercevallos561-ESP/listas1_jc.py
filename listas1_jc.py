numeros = []

while True:
    entrada = input("Dime un numero ('fin' para terminar): ")
    if entrada.lower() == "fin":
        break
    try:
        numeros.append(int(entrada))
    except ValueError:
        print("Eso no es un numero, prueba otra vez.")

print("Lista original:", numeros)
print("De menor a mayor:", sorted(numeros))
print("De mayor a menor:", sorted(numeros, reverse=True))