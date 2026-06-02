age = int(input("Enter your age: "))

if age >0 and age < 13:
    print("Child")
elif age >= 13 and age <= 17:
    print("Teen")
elif age >= 18 and age <= 59:
    print("Adult")
elif age >= 60:
    print("senior")
else:
    print("Out of the world")