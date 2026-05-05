from itertools import product, permutations

digits = list(map(int, input("Enter digits (space separated): ").split()))
r = int(input("Enter length: "))

print("\nWith repetition:")
for p in sorted(set(product(digits, repeat=r))):
    print(p)

print("\nWithout repetition:")
for p in sorted(set(permutations(digits, r))):
    print(p)