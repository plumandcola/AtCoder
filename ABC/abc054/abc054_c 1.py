def dfs(v: int, visited: list[bool]) -> int:
    if sum(visited) == N:
        return 1
    
    ans = 0
    for u in g[v]:
        if visited[u] == False:
            visited[u] = True
            ans += dfs(u, visited)
            visited[u] = False
    
    return ans


N, M = map(int, input().split())

g = [[] for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    g[a-1].append(b-1)
    g[b-1].append(a-1)

visited = [False] * N
visited[0] = True
print(dfs(0, visited))