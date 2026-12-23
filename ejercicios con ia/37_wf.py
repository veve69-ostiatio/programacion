"""menú de consola para gestionar unidades en almacé"""

MENU = (
    "\n1. Registrar incidencia\n"
    "2. Buscar incidencia\n"
    "3. Cerrar incidencia\n"
    "0. Salir"
)

incidencias = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Selecciones una opcion: ")

    match opcion:
        case "1":
            nueva = int(input("Nueva incidencia: "))
            if nueva <= 0:
                print("Ha de ser un numero natural")
                continue
            incidencias += nueva
            print("Incidencia registrada", incidencias)
        
        case "2":
            num_incidencias = int(input("Indique su numero de incidencia: "))
            encontrado = False
            candidato = 1

            while candidato <= incidencias and not encontrado:
                if candidato == num_incidencias:
                    encontrado = True
                else:
                    candidato += 1

                
            else: 
                print("Busqueda finalizada")
            
            if encontrado:
                print("Su incidencia ya esta registrada")
            else:
                print("No se tiene ninguna incidencia registrada. Vuelvalo a intentar")
            
        
        case "3":
            if incidencias == 0:
                print("No hay incidencias para cerrar.")
            else:
                incidencias -= 1
                print("Incidencia cerrada. Pendientes:", incidencias)

        case "0":
            print("Saliendo del programa...")
        
        case _:
            print("Opcion no valida")