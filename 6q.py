n = int(input("Enter number of vertices: "))
adj = [list(map(int, input().split())) for _ in range(n)]

is_complete = all(
    adj[i][j] == (0 if i == j else 1)
    for i in range(n) for j in range(n)
)
print("Complete Graph" if is_complete else "NOT a Complete Graph")