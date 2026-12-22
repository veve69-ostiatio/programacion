MULTIPLO = 7
INTENTOS = 0

num = int(input("Introduce un numero multiplo de 7: "))
encontrado = False
while INTENTOS < 5 and not encontrado:
    INTENTOS += 1
    if num % 7 == 0:
        encontrado = True
    else:
        num = int(input("Introduce un numero multiplo de 7: "))

if encontrado:
    print("Se encontro el multiplo")

else:
    print("Se consumieron los intentos")
