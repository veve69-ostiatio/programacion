num = int(input("Introduce un numero: "))
total_divisor = 0
for divisor in range(1, num + 1):
    if num % divisor == 0:
        total_divisor += 1
        print(divisor)
print("Total de divisiones", total_divisor)
