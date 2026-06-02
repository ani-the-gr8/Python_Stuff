# for x in range(1, 5):
#     print("*")
#     for y in range(x):
#         print("*", end= " ")
#     print()


rows = 5
# Outer loop handles the number of rows
for i in range(1, rows + 1):
    # Inner loop handles the columns
    for j in range(i):
        print("^", end=" ")
    print()  # Move to the next line