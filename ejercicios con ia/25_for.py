num = int(input("Introduce un numero: "))
limite = 0
for limite in range(num, 0, -1):
    linea = ""
    for n in range(1, limite + 1):
        linea += str(n) + " "
    print(linea.strip())