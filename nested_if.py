age=int(input("Enter your age :"))

if age>=18:
    id=input("Have id?")

    if id=="yes":
        print("Entry allowed")

    else:
        print("Id required")

else:
    print("Not eligible for vote")