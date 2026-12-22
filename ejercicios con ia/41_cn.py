"""Control de reservas de vehículos y tarifas."""
MENU = (
    "\n1. Registrar reservas"
    "\n2. Calcular precio medio por día"
    "\n3. Buscar reserva"
    "\n4. Finalizar alquiler"
    "\n0. Salir"
)

reservas = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Selecciona una opcion: ")

    match opcion:
        case "1":
            try:
                nuevas = int(input("Coche reservado: "))
            except ValueError as error:
                print("Introduce correctamente el numero de su vehiculo: ")
                continue
            else:
                if nuevas <= 0:
                    print("Debe ser un numero mayor que 0")
                    continue
                reservas += nuevas
            finally:
                print("Total de coches: ", reservas)
        case "2":
            try:
                importe_total = float(input("Importe de costo: "))
                dias = int(input("Para cuantos dias: "))
            except ValueError as error:
                print("Solo en valor numerico")
                continue
            except ZeroDivisionError as cero:
                print("No se admite el 0")
                continue
            else:
                precio_dia = importe_total / dias
                print("El total supondria: ", precio_dia)
            finally:
                print("Fin de calculo")
        
        case "3":
            try:
                num_reserva = int(input("Indique su numero de reserva: "))
            except ValueError as error:
                print("Es un valor numerico")
                continue
            encontrado = False
            candidato = 1

            while candidato <= reservas and not encontrado:
                if candidato == num_reserva:
                    encontrado = True
                else:
                    candidato += 1
            else:
                print("Finalizando reserva...")
            if encontrado:
                print("Tiene una reserva")
            else:
                print("No hay ninguna reserva")
        
        case "4":
            pass


        case "0":
            print("Saliendo del programa...")

        case _:
            print("Opcion invalida")