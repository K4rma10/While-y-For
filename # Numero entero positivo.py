# Numero entero positivo 
numero = int(input("Ingresa un número entero positivo: "))


contador = 1


if numero > 0:

    while contador <= numero:
        print(contador)
        contador += 1  # Aumentamos el contador en 1 en cada vuelta
else:
    print("Por favor, ingresa un número positivo.")
