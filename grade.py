a = float(input("Enter percentage: "))
b = float(input("Enter total marks: "))
c = float(input("Enter obtained marks: "))
p = (c / b) * 100

if p >= 90:
    print("Grade A")
elif p >= 80:
    print("Grade B")
elif p >= 70:
    print("Grade C")
elif p >= 60:
    print("Grade D")
elif p >= 50:
    print("Grade E")
else:
    print("Grade G")
