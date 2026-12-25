try:
    num=int(input("Enter a number:"))
    print(100/num)

except ZeroDivisionError:
    print("Cannot divide b zero!")

except ValueError:
    print("Invalid input!")