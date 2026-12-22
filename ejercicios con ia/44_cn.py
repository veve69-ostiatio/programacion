"""Gestiona turnos y consultas en consola."""
MENU = (
    "\n1. Registrar turnos"
    "\n2. Calcular tiempo medio por turno"
    "\n3. Buscar turno"
    "\n4. Cerrar sala"
    "\n0. Salir"
)

turnos = 0
opcion = ""

class TurnoInvalidoError(ValueError):
    """Se produce cuando el importe o cantidad introducida es menor o igual que cero."""

while opcion != "0":
    print(MENU)
    opcion = input("Selecciona una opcion: ")

    match opcion:
        case "1":
            try:
                nuevas = int(input("Introduce tu turno: "))
                if nuevas <= 0:
                    raise TurnoInvalidoError(f"Valor no válido ({nuevas}): debe ser mayor que 0.")
            except TurnoInvalidoError as error:
                print("Error importe", error)
                continue
            except ValueError as error:
                print("Introduce un valor numerico", error)
                continue
            else:
                turnos += nuevas
            finally:
                print("Tu turno es", turnos)
            
        case "2":
            try: 
                minutos_totales = float(input("Introduce los minutos: "))
                num_turnos = int(input("Introduce el numero de turnos: "))
            except ValueError as error:
                print("Introduce un valor numerico", error)
                continue
            except ZeroDivisionError as cero:
                print("No introduzcas un valor igual o menor a 0", cero)
                continue
            else:
                media = minutos_totales / num_turnos
                
                assert minutos_totales >= 0, "Los minutos totales no pueden ser negativos."
                print("La media de los minutos es: ", media)
            finally:
                print("Saliendo de la calculadora")
        
        case "3":
            try:
                cod_turno = int(input("Introduce el codigo del turno: "))
            except ValueError as error:
                print("Introduce un valor numerico", error)
                continue

            encontrado = False
            candidato = 1

            while candidato <= turnos and not encontrado:
                if candidato == cod_turno:
                    encontrado = True
                else:
                    candidato += 1
            else:
                print("Mostrando resultado")
            if encontrado:
                print("Su codigo de turno se ha encontrado")
            else:
                print("No se encontro su turno")
        case "4":
            pass

        case "0":
            print("Saliendo...")

        case _:
            print("Opcion invalida")
