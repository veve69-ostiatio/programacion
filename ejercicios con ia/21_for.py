num = int(input("Introduce un numero: "))
es_primo = True

for d in range (2, num):
    if num % d == 0:
        es_primo= False

if num > 1 and es_primo:
    print("El numero si es primo")
else:
    print("No es primo")
