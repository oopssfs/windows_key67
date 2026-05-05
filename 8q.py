n = int(input("Enter number of vertices: "))
adj = [list(map(int, input().split())) for _ in range(n)]

for i in range(n):
    print(f"Vertex {i}: Indegree={sum(adj[j][i] for j in range(n))}, Outdegree={sum(adj[i])}")