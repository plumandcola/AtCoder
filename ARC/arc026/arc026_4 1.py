#20点解法
from collections import deque

N, M = map(int, input().split())
roads = [tuple(map(int, input().split())) for _ in range(M)]

ans = float("inf")
for b in range(1 << M):
    g = [[] for _ in range(N)]
    C_total = 0
    T_total = 0
    for i in range(M):
        if (b >> i) & 1:
            A, B, C, T = roads[i]
            g[A-1].append(B-1)
            g[B-1].append(A-1)
            C_total += C
            T_total += T
    
    visited = [False] * N
    q = deque([0]) #bfs
    while q:
        v = q.popleft()
        for u in g[v]:
            if visited[u] == False:
                visited[u] = True
                q.append(u)
    
    if sum(visited) == N:
        ans = min(ans, C_total / T_total)

print(ans)