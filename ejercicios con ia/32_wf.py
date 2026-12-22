"""Menú de consola con control de flujo, indicador y búsqueda con else."""

MENU = (
    "\n1. Registrar código positivo\n"
    "2. Buscar código objetivo\n"
    "3. Opción pendiente\n"
    "0. Salir"
)

codigo_registrado = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Elige una opción: ")

    match opcion:
        case "1":
            numero = int(input("Introduce un código numérico mayor que 0: "))
            if numero <= 0:
                print("Código no válido: debe ser mayor que 0.")
                continue
            codigo_registrado = numero
            print("Código registrado correctamente.")

        case "2":
            objetivo = int(input("Introduce el código a buscar: "))
            encontrado = False

            # Recorre desde 1 hasta el código registrado sin usar break
            for candidato in range(1, codigo_registrado + 1):
                if candidato == codigo_registrado and codigo_registrado == objetivo:
                    encontrado = True
                    break
            else:
                # Se ejecuta si el bucle termina sin haber pasado por el break
                encontrado = codigo_registrado == objetivo

            if encontrado:
                print("El código objetivo coincide con el código registrado.")
            else:
                print("El código objetivo no coincide con el código registrado.")

        case "3":
            # Bloque pendiente de implementar en futuras entregas
            pass

        case "0":
            print("Saliendo del programa...")

        case _:
            print("Opción no válida.")

