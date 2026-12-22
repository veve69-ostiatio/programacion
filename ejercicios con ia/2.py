CENTINELA = 0
contador = 0
acumulador = 0

# 1. Primera lectura (antes del bucle)
dato = int(input("Introduce un número (0 para terminar): "))

# 2. Mientras no sea el centinela
while dato != CENTINELA:
    contador += 1
    acumulador += dato
    # 3. Siguiente lectura (al final del cuerpo)
    dato = int(input("Introduce un número (0 para terminar): "))
