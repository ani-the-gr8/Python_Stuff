num = float(input("Enter the number: "))
sum_to_n = int(input("Enter the number to make the table to: "))

for x in range(1 , sum_to_n):
    print(f"{num} + {x}: {num + x}")