N, M = map(int, input().split())

d = [[float("inf")] * N for _ in range(N)]
for i in range(N):
    d[i][i] = 0

a = [0] * M
b = [0] * M
c = [0] * M
for i in range(M):
    a[i], b[i], c[i] = map(int, input().split())
    a[i] -= 1
    b[i] -= 1
    d[a[i]][b[i]] = c[i]
    d[b[i]][a[i]] = c[i]

for k in range(N):
    for s in range(N):
        for t in range(N):
            d[s][t] = min(d[s][t], d[s][k] + d[k][t])

ans = [False] * M
for i in range(M):
    for s in range(N):
        for t in range(N):
            if d[s][a[i]] + c[i] + d[b[i]][t] == d[s][t]:
                ans[i] = True

print(M - sum(ans))