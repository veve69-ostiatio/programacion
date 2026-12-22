filas = int(input("Introduce un numero: "))
columas = int(input("Introduce un numero: "))


for f in range(1, filas + 1):
    suma_fila = 0
    for c in range(1, columas + 1):
        producto = f * c
        suma_fila += producto
print("Suma de la fila", f, ":", suma_fila)