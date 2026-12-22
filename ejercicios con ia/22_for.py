filas = int(input("Introduce el numero de filas: "))
columnas = int(input("Introduce el numero de columnas: "))

for f in range(filas):
    linea = ""
    for c in range(columnas):
        linea += "*"
    print(linea)