# Fibonacci
n = int(input("Ingresa la cantidad de términos de la serie de Fibonacci: "))


a, b = 0, 1

print("Serie de Fibonacci:")


for i in range(n):
    print(a)
    a, b = b, a + b  