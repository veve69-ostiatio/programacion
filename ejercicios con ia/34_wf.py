"""menú de consola para gestionar unidades en almacé"""

MENU = (
    "\n1. Añadir unidades\n"
    "2. Buscar lotes\n"
    "3. Generar informe de stock\n"
    "0. Salir"
)

stock = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion =input("Introduce una opcion: ")

    match opcion:
        case "1":
            cantidad = int(input("Selecione una cantidad: "))
            if cantidad <= 0:
                print("La cantidad de stock ha de ser mayor que 0")
                continue
            stock += cantidad
            print("Se ha añadido", stock, "stock")
        
        case "2":
            objetivo = int(input("Cual es el objetivo? "))
            encontrado = False
            actual = 1
            while actual <= stock and not encontrado:
                if actual == objetivo:
                    encontrado = True
                else:
                    actual += 1
                
            print("Se ha encontrado?", encontrado)
            
        case "3":
            pass

        case "0":
            print("Saliendo del programa...")
        
        case _:
            print("Opcion no valida")