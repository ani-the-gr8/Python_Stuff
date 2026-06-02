n = float(input("Enter the number: "))
multiply_to_n = int(input("Enter the limit of the multiplication table: "))

for x in range(1, multiply_to_n):
    print(f"{n} * {x}: {n * x}")