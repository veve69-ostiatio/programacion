"""Gestiona facturas y cobros en consola."""

MENU = (
    "\n1. Registrar factura"
    "\n2. Calcular cobro medio"
    "\n3. Buscar factura"
    "\n4. Conciliar lote"
    "\n0. Salir"
)

facturas = 0
opcion = ""
class ImporteInvalidoError(ValueError):
    """Se produce cuando el importe o cantidad introducida es menor o igual que cero."""
    
while opcion != "0":
    print(MENU)
    opcion = input("Selecciona una opcion: ")

    match opcion:
        case "1":
            try:
                nueva = int(input("Introduce la nueva factura: "))
                if nueva <= 0:
                    raise ImporteInvalidoError(f"Valor no válido ({nueva}): debe ser mayor que 0.")
            except ImporteInvalidoError as error:
                print("Error de importe:", error)
                continue
            except ValueError:
                print("Introduce un número entero válido.")
                continue
            else:
                facturas += nueva
            finally:
                print("La factura es:", facturas)
        
        case "2":
            try:
                total_cobro = float(input("Introduce el importe: "))
                num_facturas = int(input("Introduce el numero de la factura: "))
            except ValueError as error:
                print("Solo se admiten numeros naturales a partir de 0")
                continue
            except ZeroDivisionError as cero:
                print("No se admiten ceros como numero de factura")
                continue
            else:
                media = total_cobro / num_facturas
                assert total_cobro >= 0, "el cobro a de ser mayor a 0"
                print("La media del cobro es de", media)
            finally:
                print("Cerrando calculadora")

        case "3":
            try:
                num_factura = int(input("Selecciona una factura: "))
            except ValueError as error:
                print("Introduce un numero natural a partir de 0")
                continue
            encontrado = False
            candidato = 1
            
            while candidato <= facturas and not encontrado:
                if candidato == num_factura:
                    encontrado = True
                else:
                    candidato += 1
            else:
                print("Finalizando busqueda...")
            if encontrado:
                print("Se encontro la factura.")
            else:
                print("No se encontro la factura")
                
        case "4":
            pass

        case "0":
            print("Saliendo del programa...")
        
        case _:
            print("Opcion no valida.")

