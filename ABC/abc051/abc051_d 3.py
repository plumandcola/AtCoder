import heapq

N, M = map(int, input().split())

g = [[] for _ in range(N)]
for i in range(M):
    a, b, c = map(int, input().split())
    g[a-1].append((b-1, c, i))
    g[b-1].append((a-1, c, i))

#ダイクストラ法
ans = [True] * M
for n in range(N):
    d = [float("inf")] * N
    d[n] = 0
    q = [(0, n, -1)] #(距離の合計, 頂点の番号, 辺の番号)
    while q:
        C, v, i = heapq.heappop(q)
        if d[v] < C: continue

        if i != -1: ans[i] = False

        for u, c, i in g[v]:
            C_new = C + c
            if d[u] > C_new:
                heapq.heappush(q, (C_new, u, i))
                d[u] = C_new

print(sum(ans))