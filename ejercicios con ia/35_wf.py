"""menú de consola para gestionar unidades en almacé"""

MENU = (
    "\n1. Reservar asientos\n"
    "2. Buscar asiento\n"
    "3. Cancelar reserva\n"
    "0. Salir"
)

reservado = 0 
opcion = ""


while opcion != "0":
    print(MENU)
    opcion =input("Introduce una opcion: ")

    match opcion:
        case "1":
            plazas = int(input("Cuantos asientos quiere? "))
            if plazas <= 0:
                print("Tiene que se un numero natural")
                continue
            reservado += plazas


        case "2":
            asiento = int(input("Que asientos quiere? "))
            encontrado = False
            actual = 1
            while actual <= reservado and not encontrado:
                
                if asiento == actual:
                    encontrado = True
                else:    
                    actual += 1
                    
            if encontrado:
                print("Asiento reservado")

            else:
                print("Asiento no reservado")

        case "3":
            pass

        case "0":
            print("Saliendo del programa")

        case _:
            print("Numero no valido")