def solutions(n, C):
    if n == 1:
        return [[C]]
    return [[x] + rest for x in range(C + 1) for rest in solutions(n - 1, C - x)]

n = int(input("Enter n: "))
C = int(input("Enter C (≤10): "))
result = solutions(n, C)
for s in result:
    print(tuple(s))
print("Total:", len(result))