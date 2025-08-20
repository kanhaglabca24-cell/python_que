a = int(input())
b = int(input())
c = int(input())

print(f"{min(a, b, c)} is minimum")

for x in (a, b, c):
    if x % 10 == 4:
        print(f"Last digit of {x} is 4")