filas = int(input("Introduce un numero: "))
columas = int(input("Introduce un numero: "))

mayor = 0
for f in range(1, filas + 1):
    for c in range(1, columas + 1):
        producto = f * c
        if mayor < producto:
            mayor = producto


print("el numero mas alto es", mayor)