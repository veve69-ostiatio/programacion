limite = int(input("Introduce el limite: "))
k = int(input("Introduce el divisor/multiplo k: "))
contador = 0
suma_multiplo = 0

for i in range(1, limite + 1):
    if i % k == 0:
        contador += 1
        suma_multiplo += i

print("Tenia", contador, "multiplos", "la suma es", suma_multiplo)