"""Gestiona envíos y pesos en consola."""
MENU = (
    "\n1. Registrar envíos"
    "\n2. Calcular peso medio por envío"
    "\n3. Buscar envío"
    "\n4. Despachar lote"
    "\n0. Salir"
)

envios = 0
opcion = ""

while opcion != "0":
    print(MENU)
    opcion = input("Selecciona una opcion: ")

    match opcion:
        case "1":
            try:
                nuevas = int(input("Introduzca el numero de envios que quiera hacer: "))
            except ValueError as error:
                print("Introduce un valor numerico")
                continue
            else:
                if nuevas <= 0:
                    print("Ha de ser un valor numerico natural del 0 al 3")
                    continue
                envios += nuevas
            finally:
                print("Guardando el paquete...")
        
        case "2":
            try:
                peso_total = float(input("Introduzca el peso total: "))
                num_envios = int(input("Introduzca el numero de envio: "))
            except ValueError as error:
                print("Introduce un valor numerico")
                continue
            except ZeroDivisionError as cero:
                print("No puedes introducir un valor igual o menor a 0")
                continue
            else:
                peso_medio = peso_total / num_envios
                print("El peso medio es de:", peso_medio,"kg")
            finally:
                print("Cerrando calculadora de peso medio...")
        
        case "3":
            try:
                cod_envio = int(input("Introduce el codigo de envio: "))
            except ValueError as error:
                print("Introduce un valor numerico")
                continue
            
            candidato = 1
            encontrado = False
            
            while candidato <= envios and not encontrado:
                if candidato == cod_envio:
                    encontrado = True
                
                else:
                    candidato += 1
            else:
                print("Cerrando...")
            if encontrado:
                print("Se ha encontrado su pedido. Transfiriendo...")
            else:
                print("No se encontro su pedido...")
        
        case "4":
            pass

        case "0":
            print("Saliendo...")

        case _: 
            print("Opcion no valida")