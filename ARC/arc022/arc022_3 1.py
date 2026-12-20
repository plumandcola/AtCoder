#40点解法
from collections import deque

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
    q = deque([i]) #bfs
    while q:
        v = q.popleft()
        for u in g[v]:
            if d[u] == float("inf"):
                d[u] = d[v] + 1
                q.append(u)
    
    for j in range(N):
        if d[j] > d_max:
            d_max = d[j]
            ans = (i+1, j+1)

print(*ans)