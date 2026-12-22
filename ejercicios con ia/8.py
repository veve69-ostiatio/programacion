num = int(input("Introduce un numero: "))
contador = 0
suma = 0
while 0 <= num <= 10:
    suma += num
    contador += 1
    num = int(input("Introduce un numero: "))

if contador > 0:
    media = suma / contador
    print("El", num, "no es un numero permitivo,", "has añadido", contador, "examenes", "y la media es de", media)
else:
    print("No se puede añadir esa cifra")

