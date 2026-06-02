side1= float(input("Enter the first side: "))
side2= float(input("Enter the second side: "))
side3= float(input("Enter the third side: "))

if side1 == side2 == side3:
    print("Equilateral Triangle")
elif side1 == side2 or side2 == side3 or side1 == side3:
    print ("Isoceles Triangle")
    print("Opposite angles should be equal too.")
else:
    print ("Scalene triangle")
    print("The angles should not be equal too")
