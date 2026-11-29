import sys
sys.setrecursionlimit(10000000)

def dfs(v: int):
    for u in g[v]:
        if not visited[u]:
            visited[u] = True
            dfs(u)


N, M = map(int, input().split())

g = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u-1].append(v-1)

count = 0
for i in range(N):
    visited = [False] * N
    visited[i] = True
    dfs(i) #dfs(再帰)
    count += sum(visited) - 1 #自身を除く

print(count - M)