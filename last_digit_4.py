a = int(input())
b = int(input())
c = int(input())

for x in (a, b, c):
    if x % 10 == 4:
        print(f"Last digit of {x} is 4")