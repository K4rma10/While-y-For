# Factorial 
numero = int(input("Ingresa un número entero no negativo: "))

if numero < 0:
    print("Por favor, ingresa un número no negativo.")
else:
    factorial = 1
    contador = 1

  
    while contador <= numero:
        factorial *= contador  # Multiplicamos el acumulador por el contador
        contador += 1

    print(f"El factorial de {numero} es {factorial}.")
