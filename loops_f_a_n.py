#Q1. print all factors/divisor of a  given +ve number.
n = int(input())
i = 1
while i <= n:
    if n % i == 0:
        print(i)
    i += 1