nums = int(input("Introducta la contraseña: "))

while nums < 1000 or pin > 9999:
    print("PIN no válido. Debe tener exactamente 4 cifras.")
    pin = int(input("Introduce un PIN de 4 cifras: "))

print("PIN válido guardado correctamente.")
