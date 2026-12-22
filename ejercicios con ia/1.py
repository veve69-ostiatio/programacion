num = float(input("Dame una nota: "))
if num < 0 or num > 10:
    print("Nota no valida")

elif num < 5:
    print("Insuficiente")

elif 5 <= num and num  <= 6:
    print("Suficiente")

elif 6 < num and num <= 7:
    print("Bien")

elif 7 < num and num <= 9:
    print("Notable")
else:
    print("Sobresaliente")