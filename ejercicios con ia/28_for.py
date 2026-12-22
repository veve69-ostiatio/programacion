filas = int(input("Introduce un numero: "))
columas = int(input("Introduce un numero: "))
objetivo = int(input("Introduce un numero: "))

encontrado = False
for f in range(1, filas + 1):
    for c in range(1, columas + 1):
        producto = f * c
        if producto == objetivo:
            encontrado = True

if encontrado == True:
    print("El objetivo", objetivo, "se encontro en la cuadricula")
else:
    print("No encontrasta al objetivo")