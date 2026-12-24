
"""Gestiona el registro, consulta y cierre de turnos de una sala."""

MENU = (
    "\n1. Registrar turnos"
    "\n2. Calcular tiempo medio por turno"
    "\n3. Buscar turno"
    "\n4. Cerrar sala"
    "\n0. Salir"
)


class TurnoInvalidoError(ValueError):
    """Se produce cuando el número de turnos introducido es menor o igual que cero."""


def leer_entero(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Introduce un valor numérico entero.")


def leer_flotante(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Introduce un valor numérico.")


def registrar_turnos(turnos_actuales: int, sala_abierta: bool) -> int:
    if not sala_abierta:
        print("La sala está cerrada. No se pueden registrar más turnos.")
        return turnos_actuales

    try:
        nuevas = leer_entero("Introduce cuántos turnos registrar: ")

        if nuevas <= 0:
            raise TurnoInvalidoError(
                f"Valor no válido ({nuevas}): debe ser mayor que 0."
            )

    except TurnoInvalidoError as error:
        print("Error de turno:", error)
        return turnos_actuales

    turnos_actuales += nuevas
    print(f"Turnos registrados. Total acumulado: {turnos_actuales}")

    return turnos_actuales


def calcular_media() -> None:
    minutos_totales = leer_flotante("Introduce los minutos totales: ")
    num_turnos = leer_entero("Introduce el número de turnos: ")

    if minutos_totales < 0:
        print("Los minutos totales no pueden ser negativos.")
        return

    if num_turnos <= 0:
        print("El número de turnos debe ser mayor que 0.")
        return

    media = minutos_totales / num_turnos
    print(f"La media de los minutos es: {media:.2f}")


def buscar_turno(turnos_actuales: int) -> None:
    cod_turno = leer_entero("Introduce el código del turno: ")

    if 1 <= cod_turno <= turnos_actuales:
        print("Su código de turno se ha encontrado.")
    else:
        print("No se encontró su turno.")


def main() -> None:
    turnos = 0
    sala_abierta = True

    while True:
        print(MENU)
        opcion = input("Selecciona una opción: ").strip()

        match opcion:
            case "1":
                turnos = registrar_turnos(turnos, sala_abierta)

            case "2":
                calcular_media()

            case "3":
                buscar_turno(turnos)

            case "4":
                sala_abierta = False
                print("Sala cerrada. No se admitirán nuevos turnos.")

            case "0":
                print("Saliendo...")
                break

            case _:
                print("Opción inválida.")


if __name__ == "__main__":
    main()
