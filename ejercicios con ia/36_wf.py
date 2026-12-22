"""menú de consola para gestionar unidades en almacé"""

MENU = (
    "\n1. Registrar pedido\n"
    "2. Buscar pedido\n"
    "3. Archivar pedidos\n"
    "0. Salir"
)

actual = 0
encontrado = False
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Selecione una opcion: ")

    match opcion:
        case "1":
            nuevo = int(input("Nuevo pedido: "))
            if nuevo <= 0:
                print("Ha de ser un numero natural, vuelva a intentarlo")
                continue
            actual += nuevo
            print("Su pedido es el", actual)
        case "2":
            pedido = int(input("Indique su pedido: "))
            encontrado = False
            candidato = 1
            while candidato <= actual and not encontrado:
                if candidato == pedido:
                    encontrado = True
                else:
                    candidato += 1
            else:
                print("Búsqueda finalizada.")
            if encontrado:
                print("Tiene guardado su pedido", encontrado)
            else: 
                print("No se encontro su pedido")
        case "3":
            pass

        case "0":
            print("Saliendo del programa....")

        case _:
            print("Opcion no valida")