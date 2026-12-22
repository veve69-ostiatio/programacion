inicio = int(input("Introduce un numero: "))
fin = int(input("Introduce un numero: "))

for tabla in range(inicio, fin + 1):
    print(tabla)
    for i in range(1, 11):
        print(tabla, "x", i, "=", (tabla * i))