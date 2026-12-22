num = int(input("Introduce un numero: "))
acumulador = 0
mayor = num
negativo = 0

while num != 0:    
    if mayor < num:
        mayor = num
    if num < 0:
        negativo += 1
    num = int(input("Introduce un numero: "))
if mayor != 0:
    print("El numero mayor introducido fue", mayor, "y se han añadido", negativo, "numeros negativos")
else:
    print("No se introdujeron numeros distintos de 0 y se han añadido", negativo, "numeros negativos")