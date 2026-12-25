n=int(input("Enter a number :"))

if n<18:
    raise ValueError("You are not eligible to vote")
else:
    print("You are eligible to vote")
