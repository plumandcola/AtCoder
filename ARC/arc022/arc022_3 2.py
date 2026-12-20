#40点解法
import sys
sys.setrecursionlimit(10000000)

def dfs(v: int):
    for u in g[v]:
        if d[u] == float("inf"):
            d[u] = d[v] + 1
            dfs(u)


N = int(input())

g = [[] for _ in range(N)]
for _ in range(N-1):
    A, B = map(int, input().split())
    g[A-1].append(B-1)
    g[B-1].append(A-1)

d_max = 0
for i in range(N):
    d = [float("inf")] * N
    d[i] = 0
    dfs(i) #dfs(再帰)
    
    for j in range(N):
        if d[j] > d_max:
            d_max = d[j]
            ans = (i+1, j+1)

print(*ans)