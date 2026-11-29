from collections import deque

N, M = map(int, input().split())

g = [[] for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u-1].append(v-1)

count = 0
for i in range(N):
    q = deque([i]) #bfs
    visited = [False] * N
    visited[i] = True
    while q:
        v = q.popleft()
        for u in g[v]:
            if not visited[u]:
                visited[u] = True
                q.append(u)
    count += sum(visited) - 1 #自身を除く

print(count - M)