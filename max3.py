x=int(input("Enter a value :"))
y=int(input("Enter b value :"))
z=int(input("Enter c value :"))

max=x if x>y and x>z else y if y>x and y>z else z
print("Maximum number is :",max)