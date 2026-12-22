filas = int(input("Introduce un numero: "))
columas = int(input("Introduce un numero: "))

contador_pares = 0
for f in range(1, filas + 1):
    for c in range(1, columas + 1):
        producto = f * c
        if producto % 2 == 0: 
            contador_pares += 1

print(contador_pares)