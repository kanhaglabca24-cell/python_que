#6. Read three integers and print their maximum. 
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
c = int(input("Enter third integer: "))
if a >= b and a >= c:
    print("Max is:", a)
elif b >= a and b >= c:
    print("Max is:", b)
else:
    print("Max is:", c)
