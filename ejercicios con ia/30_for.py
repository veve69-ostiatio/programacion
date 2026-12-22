filas = int(input("Introduce un numero: "))
columas = int(input("Introduce un numero: "))
k = int(input("Introduce el divisor k: "))
total = 0
if k > 0:
    for f in range(1, filas + 1):
        for c in range(1, columas + 1):
            producto = f * c
            if producto % k == 0:
                total += 1


    print("En total hay", total, "multiplos de K") 
else:
    print("El divisor es 0")


