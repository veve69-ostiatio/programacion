num = int(input("Introduce un numero: "))
suma_multiplos = 0
total_validos = 0

while num >= 0:
    if num % 3 == 0:
        suma_multiplos += num
    total_validos += 1
    num = int(input("Introduce un numero: "))

if total_validos > 0:
    print("Se han introducido", total_validos, "numeros validos y la suma de los multiplos de 3 es", suma_multiplos)
else:
    print("No se introdujo ningun numero valido.")
