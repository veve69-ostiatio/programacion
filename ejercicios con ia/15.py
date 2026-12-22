num = int(input("Introduce un numero: "))
mayor = 0
multiplo = 0
total = 0
while num != -999:
    if mayor < num:
        mayor += num
    if num % 5 == 0:
        multiplo += 1
    total += 1
    num = int(input("Introduce un numero: "))

if total > 0:
    if multiplo == 1:
        print("El numero mas alto es", mayor, "y los multiplos de 5 es", multiplo)
    elif multiplo > 1:
        print("El numero mas alto es", mayor, "y los multiplos de 5 son", multiplo)
    else:
        print("El numero mas alto es", mayor, "y no hay multiplos de 5")

else:
    print("No vale este numero")