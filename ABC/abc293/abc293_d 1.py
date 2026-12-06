from collections import deque

N, M = map(int, input().split())

g = [[] for _ in range(N)]
for _ in range(M):
    A, B, C, D = input().split()
    A = int(A) - 1
    C = int(C) - 1
    g[A].append(C)
    g[C].append(A)

visited = [False] * N
num = 0 #グループ数
for i in range(N):
    if visited[i]: continue

    num += 1
    visited[i] = True
    q = deque([i]) #bfs
    while q:
        v = q.popleft()
        for u in g[v]:
            if visited[u] == False:
                visited[u] = True
                q.append(u)

X = M - (N - num)
Y = num - X
print(X, Y)