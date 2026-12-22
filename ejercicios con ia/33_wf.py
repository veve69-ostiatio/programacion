"""Menú de consola para gestionar un número de turno actual."""

MENU = (
    "\n1. Avanzar turno\n"
    "2. Buscar ticket\n"
    "3. Consultar estadisticas\n"
    "0. Salir"
)

turno = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Elige una opción: ")

    match opcion:
        case "1":
            incremento = int(input("¿En cuánto quieres avanzar el turno? "))
            if incremento <= 0:
                print("Incremento no válido: debe ser mayor que 0.")
                continue
            turno += incremento
            print("Turno actual:", turno)

        case "2":
            ticket = int(input("¿Cuál es su ticket? "))
            encontrado = False
            candidato = 1

            while candidato <= turno and not encontrado:
                if candidato == ticket:
                    encontrado = True
                else:
                    candidato += 1

            if encontrado:
                print("El ticket", ticket, "está dentro de los turnos atendidos.")
            else:
                print("El ticket", ticket, "no se ha encontrado.")

        case "3":
            # Pendiente de implementar
            pass

        case "0":
            print("Saliendo del programa....")

        case _:
            print("Opción no válida.")
