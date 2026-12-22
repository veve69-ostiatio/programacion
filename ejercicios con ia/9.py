num = int(input("Introduce un numero: "))
acumulador = 0
mayor = 0
suma = 0 
suma_impar = 0
while num >= 0:
    if num > 50:
        mayor +=1
    if num % 2 != 0:
        suma_impar += num
    acumulador += 1
    num = int(input("Introduce un numero: "))
    

print("Se han añadido", acumulador, "de los cuales", mayor, "son mayores que 50 y la suma de los impares da", suma_impar)    