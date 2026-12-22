"""menú de consola para gestionar unidades en almacé"""

MENU = (
    "\n1. Registrar entregas\n"
    "2. Buscar entregas\n"
    "3. Confirmar entregas\n"
    "0. Salir"
)

entregas = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Seleciones una opcion: ")
    
    match opcion:
        case "1":
            nuevas = int(input("Introduzca su entrega: "))
            if nuevas <= 0:
                print("Solo numeros naturales de entre 0 a 3")
                continue
            entregas += nuevas
            print("Su codigo es: ", entregas)
        
        case "2":
            entrega = int(input("Indique el numero de seguimiento: "))
            
            
            candidato = 1
            encontrado = False
            turnos = 0

            while candidato <= entregas and not encontrado:
                if candidato == entrega:
                    encontrado = True
                else:
                    candidato += 1
                
            else:
                print("Finalizando busqueda")
            
            if encontrado:
                print("Se ha encontrado su codigo de seguimiento")
            else:
                print("No tenemos registro de su pedido ")

        case "3":
            pass


        case "0":
            print("Saliendo del programa...")

        case _:
            print("Opcion no valida")