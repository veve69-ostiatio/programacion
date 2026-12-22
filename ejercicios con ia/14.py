num = int(input("Introduce un numero: "))
negativos = 0
suma = 0
total = 0

while num != 0:
    suma += num
    total += 1
    if num < 0:
        negativos += 1
        
    num = int(input("Introduce un numero: "))


if total > 0:
    promedio = suma / total
    print("La suma es de", suma, "hubieron ", negativos, "y su promedio es de", promedio)
else: 
    print("Se introdujo un 0")

