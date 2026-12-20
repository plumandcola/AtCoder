N, M = map(int, input().split())

g = [[] for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    g[a-1].append(b-1)
    g[b-1].append(a-1)

dp = [[0] * N for _ in range(1 << N)]
"""dp[b][i] := 頂点1から出発し、ビット列bで表される集合に含まれる全ての頂点を巡って頂点iに到着するまでの場合の和"""
dp[1][0] = 1

#集合のサイズを1つずつ大きくしていく
for b in range(1, 1 << N):
    for i in range(N):
        if ((b >> i) & 1) == 0: continue

        for j in g[i]:
            if ((b >> j) & 1) == 1: continue

            dp[b | (1 << j)][j] += dp[b][i]

print(sum(dp[-1]))