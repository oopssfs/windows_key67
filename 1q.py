class SET:
    def __init__(self):
        self.data = set()

    def input_set(self, prompt):
        self.data = set(map(int, input(prompt + ": ").split()))

    def show(self):
        print(self.data)

    def is_member(self, x):
        return x in self.data

    def powerset(self):
        ps = [set()]
        for e in self.data:
            ps += [s | {e} for s in ps]
        return ps

    def subset(self, B):
        return self.data <= B.data

    def union(self, B):
        return self.data | B.data

    def intersection(self, B):
        return self.data & B.data

    def complement(self, U):
        return U.data - self.data

    def difference(self, B):
        return self.data - B.data

    def sym_difference(self, B):
        return self.data ^ B.data

    def cartesian(self, B):
        return {(a, b) for a in self.data for b in B.data}


A, B, U = SET(), SET(), SET()

while True:
    print("""
1.Input A       2.Input B        3.Input U
4.Membership    5.Powerset       6.Subset
7.Union         8.Intersection   9.Complement
10.Difference   11.Sym Diff      12.Cartesian    0.Exit""")

    c = input("Choice: ")

    if   c == '0': break
    elif c == '1': A.input_set("Enter Set A")
    elif c == '2': B.input_set("Enter Set B")
    elif c == '3': U.input_set("Enter Universal Set")
    elif c == '4':
        x = int(input("Element: "))
        print(x, "in A:", A.is_member(x))
    elif c == '5':
        for s in A.powerset():
            print(s)
    elif c == '6':
        print("A⊆B:", A.subset(B), "| B⊆A:", B.subset(A))
    elif c == '7':  print("Union:", A.union(B))
    elif c == '8':  print("Intersection:", A.intersection(B))
    elif c == '9':  print("Complement:", A.complement(U))
    elif c == '10': print("A-B:", A.difference(B))
    elif c == '11': print("A△B:", A.sym_difference(B))
    elif c == '12': print("A×B:", A.cartesian(B))
    else: print("Invalid")