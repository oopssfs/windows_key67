print("Enter coefficients highest degree first (e.g. 4 2 9 for 4n²+2n+9):")
coeff = list(map(int, input().split()))
n = int(input("Enter value of n: "))

result = sum(c * n**(len(coeff)-1-i) for i, c in enumerate(coeff))
print("f(n) =", result)