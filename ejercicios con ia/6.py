num = int(input("Introduce un numero: "))
suma = 0
contador = 0
while num != 0:
    suma += num
    contador += 1
    num = int(input("Introduce un numero: "))
print("La suma total es", suma, "y se han introducido", contador, "números.")