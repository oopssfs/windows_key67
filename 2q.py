class RELATION:
    def __init__(self, matrix):
        self.m = matrix
        self.n = len(matrix)

    def is_reflexive(self):
        return all(self.m[i][i] == 1 for i in range(self.n))

    def is_symmetric(self):
        return all(self.m[i][j] == self.m[j][i]
                   for i in range(self.n) for j in range(self.n))

    def is_antisymmetric(self):
        return all(not (self.m[i][j] == 1 and self.m[j][i] == 1)
                   for i in range(self.n) for j in range(self.n) if i != j)

    def is_transitive(self):
        n = self.n
        return all(not (self.m[i][j] and self.m[j][k] and not self.m[i][k])
                   for i in range(n) for j in range(n) for k in range(n))

    def classify(self):
        r, s, a, t = self.is_reflexive(), self.is_symmetric(), self.is_antisymmetric(), self.is_transitive()
        print(f"Reflexive: {r}, Symmetric: {s}, Anti-symmetric: {a}, Transitive: {t}")
        if r and s and t:   print("Equivalence Relation")
        elif r and a and t: print("Partial Order Relation")
        else:               print("Neither")

n = int(input("Enter n: "))
print("Enter matrix row by row:")
matrix = [list(map(int, input().split())) for _ in range(n)]
RELATION(matrix).classify()
