#0点解法
K = int(input())
N = int(input())

A = [0] * N
D = [0] * N
for i in range(N):
    A[i], D[i] = map(int, input().split())

dp = [[float("inf")] * (K+1) for _ in range(N+1)]
"""dp[i][j] := 建物iまでの増築が完了したときに、今までj回増築している場合の最小費用"""
dp[0][0] = 0

for i in range(N):
    for j in range(K+1):
        for k in range(K+1-j):
            s = 0 #建物iをk回増築するのに必要な価格の合計値
            for l in range(k):
                s += A[i] + D[i] * l
            dp[i+1][j+k] = min(dp[i+1][j+k], dp[i][j] + s)

print(dp[N][K])