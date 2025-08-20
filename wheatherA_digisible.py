 # Q5.Take an integer A as input. You have to tell whether A is divisible by both 5 and 11 or note.
A = int(input())

if A % 5 == 0 and A % 11 == 0:
    print("Divisible by both 5 and 11")
else:
    print("Not divisible by both 5 and 11")
