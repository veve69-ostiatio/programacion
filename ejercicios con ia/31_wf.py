num = int(input("Introduce un numero mayor que 0: "))

while num <= 0:
    num = int(input("No es valido. Introduce un numero mayor que 0: "))

suma = 0
for i in range(1, num + 1):
    suma += i

print("La suma del 1 al", num, "es:", suma)
            


