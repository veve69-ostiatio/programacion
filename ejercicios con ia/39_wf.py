"""menú de consola para gestionar unidades en almacé"""

MENU = (
    "\n1. Registrar entregas\n"
    "2. Buscar entregas\n"
    "3. Confirmar entregas\n"
    "0. Salir"
)

taquillas = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Selecciona una opcion: ")

    match opcion:
        case "1":
            nuevas = int(input("Introduzca su entrega: "))
            if nuevas <= 0:
                print("Solo se permiten numeros naturales del 0 al 3")
                continue
            taquillas += nuevas
            print("Ha registrado", taquillas, "como su nueva taquilla")
        case "2":
            taquilla = int(input("Indique su taquilla: "))
            candidato = 1
            encontrado = False

            while candidato <= taquillas and not encontrado:
                if candidato == taquilla:
                    encontrado = True
                
                else:
                    candidato += 1
            else:
                print("Fin de la busqueda")
        
            if encontrado:
                print("Accediendo a su taquilla...")
            else:
                print("No tenemos registro de su taquilla.... vuelva a intentarlo")
        
        case "3":
            pass

        case "0":
            print("Saliendo del programa...")
        
        case _:
            print("Opcion no valida")