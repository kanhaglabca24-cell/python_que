#7. Read three angles of triangles and determine their types(Right triangle, Obtuse triange, Acute triagle).
a = int(input("Enter first angle: "))
b = int(input("enter second angle:"))
c = int(input("enter third angle: "))
if a>b and b<c and a>c:
    print("the triangle right:")
else:
    print("the traingle outside:")