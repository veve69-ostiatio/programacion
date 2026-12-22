num = int(input("Introduzca un numero: "))
suma_pares = 0
contador_pares = 0
while num >= 0:
    if num % 2 == 0:
        suma_pares += num
        contador_pares += 1
    num = int(input("Introduzca un numero: "))
print("La suma total es", suma_pares, "y se han introducido", contador_pares, "números pares.")