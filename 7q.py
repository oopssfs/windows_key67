from math import gcd

def is_prime(n):
    return n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))

def mod_exp(base, exp, mod):
    return pow(base, exp, mod)   # Python built-in handles this

while True:
    print("\n1.GCD  2.Prime  3.ModExp  4.Representations  5.Exit")
    c = input("Choice: ")
    if   c == '1': print("GCD:", gcd(int(input("a: ")), int(input("b: "))))
    elif c == '2': n = int(input("n: ")); print("Prime" if is_prime(n) else "Not Prime")
    elif c == '3': print("Result:", mod_exp(int(input("base: ")), int(input("exp: ")), int(input("mod: "))))
    elif c == '4': n = int(input("n: ")); print(f"Bin:{bin(n)}  Oct:{oct(n)}  Hex:{hex(n)}")
    elif c == '5': break