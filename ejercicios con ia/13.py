num = int(input("Introduce un numero: "))
menos_car = 0-1
impar = 0
mayor = 0
total = 0
while num != -1:
    total += 1
    if num % 2 != 0:
        impar += num
    if num > 50:
        mayor += 1
    num = int(input("Introduce un numero: "))
if total > 0:
    print("La suma de los impares es en total: ", impar, "y se han registrado", mayor, "numeros mayores que 50")
else:
    print("Introduce un numero natural")