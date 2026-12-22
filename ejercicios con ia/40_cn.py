"""Control de inventario y cajas en consola."""

MENU = (
    "\n1. Añadir cajas"
    "\n2. Calcular peso medio por caja"
    "\n3. Buscar caja"
    "\n4. Inventariar lote"
    "\n0. Salir"
)

cajas = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Selecciona una opción: ")

    match opcion:
        case "1":
            try:
                nuevas = int(input("Cajas nuevas: "))
            except ValueError as error:
                print("Introduce un número entero válido.")
                continue
            else:
                if nuevas <= 0:
                    print("Debe ser un número mayor que 0.")
                    continue
                cajas += nuevas
            finally:
                print("Total de cajas:", cajas)

        case "2":
            try:
                peso_total = float(input("Peso total: "))
                num_cajas = int(input("Número de cajas: "))
            except (ValueError, ZeroDivisionError):
                print("Revisa los datos: deben ser numéricos y el número de cajas no puede ser 0.")
                continue
            else:
                peso_medio = peso_total / num_cajas
                print("Peso medio por caja:", peso_medio)
            finally:
                print("Fin del cálculo de peso medio.")

        case "3":
            try:
                caja = int(input("Número de caja a buscar: "))
            except ValueError:
                print("Introduce un número entero válido.")
                continue

            encontrado = False
            candidato = 1

            while candidato <= cajas and not encontrado:
                if candidato == caja:
                    encontrado = True
                else:
                    candidato += 1
            else:
                print("Búsqueda finalizada.")

            if encontrado:
                print("La caja está registrada.")
            else:
                print("La caja no está registrada.")

        case "4":
            pass

        case "0":
            print("Saliendo del programa...")

        case _:
            print("Opción no válida.")
