age = int(input("Enter age: "))

if age >= 18:
    if age <= 100:
        print("Eligible for voting")
    else:
        print("Invalid age")
else:
    print("Not eligible for voting")