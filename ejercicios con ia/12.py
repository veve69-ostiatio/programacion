num = int(input("Introduce un numero: "))
par = 0
menor = num
while num > 0:
    if num % 2 == 0:
        par += 1
    if menor > num:
        menor = num
    num = int(input("Introduce un numero: "))

if menor > 0:
    print("Se han introducido", par, "pares", "el menor de todos ha sido", menor)
else:
    print("Que sea un numero mayor a 0 por favor")