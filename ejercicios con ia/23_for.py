n = int(input("Introduce un numero: "))

for f in range(1, n + 1):
    linea = ""
    for c in range(f):
        linea += "*"
    print(linea)
